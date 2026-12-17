"""Bounded local execution of trusted commands; not an agent sandbox."""

import math
import os
import selectors
import subprocess
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from threading import Event


MAX_OUTPUT_BYTES = 1024 * 1024  # Per stream, independent of child output volume.
TERM_GRACE = 0.3
KILL_GRACE = 1.0
DRAIN_GRACE = 0.3


@dataclass(frozen=True)
class ProcessResult:
    outcome: str
    pid: int | None
    returncode: int | None
    started_at: str | None
    ended_at: str
    stdout: bytes
    stderr: bytes
    stdout_discarded: int
    stderr_discarded: int
    output_complete: bool
    start_error: str | None = None
    stop_reason: str | None = None


class CancellationBeforeStart(Exception):
    """The local caller requested cancellation before Popen was invoked."""


def _utc_now():
    return datetime.now(timezone.utc).isoformat()


def run_command(argv, cwd, environment, timeout, output_limit=65536, cancel_event=None):
    """Run one trusted native command and observe its direct child.

    All arguments and paths must come from trusted manager configuration.
    No shell, inherited environment, credentials, agent execution or storage
    integration is provided here. Output is raw bytes in memory, not a safe
    log. A separate OS boundary must contain descendants before real use.
    cancel_event is a local, cooperative request, not durable job cancellation.
    The caller must not clear the event while the command is in flight.
    """
    if os.geteuid() == 0:
        raise PermissionError("Local executor must not run as root")
    if (not isinstance(argv, (list, tuple)) or not argv
            or not all(isinstance(arg, str) and '\0' not in arg for arg in argv)
            or not os.path.isabs(argv[0])):
        raise ValueError("An absolute executable and argument vector are required")
    if not os.path.isabs(cwd):
        raise ValueError("Working directory must be absolute")
    if (not isinstance(timeout, (int, float)) or isinstance(timeout, bool)
            or not math.isfinite(timeout) or not 0 < timeout <= 3600):
        raise ValueError("Timeout must be finite and between 0 and 3600 seconds")
    if type(output_limit) is not int or not 0 <= output_limit <= MAX_OUTPUT_BYTES:
        raise ValueError("Invalid output limit")
    env = dict(environment)  # Do not implicitly inherit the manager environment.
    if not all(isinstance(k, str) and k and '=' not in k and '\0' not in k
               and isinstance(v, str) and '\0' not in v for k, v in env.items()):
        raise ValueError("Invalid environment entry")

    if cancel_event is not None and not isinstance(cancel_event, Event):
        raise ValueError("Cancellation requires a threading.Event")
    if cancel_event is not None and cancel_event.is_set():
        # Do not start a child when cancellation is already known. There is
        # still a race between this check and launch; the loop handles it.
        raise CancellationBeforeStart("Cancellation requested before launch")

    try:
        process = subprocess.Popen(tuple(argv), cwd=cwd, env=env, shell=False,
                                   stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, start_new_session=True)
    except OSError as error:
        # Avoid echoing arbitrary paths or argument contents into diagnostics.
        return ProcessResult("START_FAILED", None, None, None, _utc_now(),
                             b"", b"", 0, 0, False, type(error).__name__)

    started_at = _utc_now()
    deadline = time.monotonic() + timeout
    buffers = {"stdout": bytearray(), "stderr": bytearray()}
    discarded = {"stdout": 0, "stderr": 0}
    stop_reason = None
    terminate_at = None
    kill_at = None
    drain_until = None
    output_complete = True

    try:
        with selectors.DefaultSelector() as selector:
            selector.register(process.stdout, selectors.EVENT_READ, "stdout")
            selector.register(process.stderr, selectors.EVENT_READ, "stderr")
            while True:
                now = time.monotonic()
                returncode = process.poll()
                if returncode is not None:
                    if not selector.get_map():
                        break
                    # A descendant can inherit the pipes even after the direct
                    # child exits. Never wait indefinitely for that descendant.
                    if drain_until is None:
                        drain_until = now + DRAIN_GRACE
                    elif now >= drain_until:
                        output_complete = False
                        break
                elif stop_reason is None and (
                    (cancel_event is not None and cancel_event.is_set()) or now >= deadline
                ):
                    # If both conditions are observed together, cancellation
                    # takes precedence. Once recorded, the reason is retained.
                    if cancel_event is not None and cancel_event.is_set():
                        stop_reason = "CANCEL_REQUESTED"
                    else:
                        stop_reason = "TIMEOUT"
                    process.terminate()
                    terminate_at = now + TERM_GRACE
                elif terminate_at is not None and now >= terminate_at:
                    process.kill()
                    terminate_at = None
                    kill_at = now + KILL_GRACE
                elif kill_at is not None and now >= kill_at:
                    output_complete = False
                    break  # No observed exit: caller must treat it as uncertain.

                # Drain both pipes even after the retention limit is reached.
                # Otherwise a verbose child can block on a full pipe forever.
                if selector.get_map():
                    for key, _ in selector.select(0.02):
                        chunk = os.read(key.fd, 65536)
                        if not chunk:
                            selector.unregister(key.fileobj)
                            continue
                        name = key.data
                        remaining = output_limit - len(buffers[name])
                        buffers[name].extend(chunk[:remaining])
                        discarded[name] += max(0, len(chunk) - remaining)
                else:
                    time.sleep(0.02)
    except BaseException:
        # Best-effort direct-child cleanup only. Never imply that a process
        # group, cgroup or the complete descendant tree has been stopped.
        if process.poll() is None:
            process.kill()
            try:
                process.wait(timeout=KILL_GRACE)
            except subprocess.TimeoutExpired:
                pass
        raise
    finally:
        process.stdout.close()
        process.stderr.close()

    returncode = process.poll()
    if returncode is None:
        outcome = "RECOVERY_REQUIRED"
    elif stop_reason == "TIMEOUT":
        outcome = "TIMED_OUT"
    else:
        outcome = "EXITED"
    return ProcessResult(outcome, process.pid, returncode, started_at, _utc_now(),
                         bytes(buffers["stdout"]), bytes(buffers["stderr"]),
                         discarded["stdout"], discarded["stderr"], output_complete,
                         stop_reason=stop_reason)
