#!/usr/bin/env python3
"""Install or remove the management-only preview, without pip or root."""

import argparse
import hashlib
import json
import os
import shlex
import shutil
import stat
import sys
import venv
import zipfile
from pathlib import Path


MANIFEST = 'manifest.json'
MODULES = ('store', 'reporting', 'cli', 'authorization', 'attempts',
           'execution', 'observations')


def private_directory(path):
    info = path.lstat()
    if (not stat.S_ISDIR(info.st_mode) or info.st_uid != os.geteuid()
            or info.st_mode & 0o077):
        raise ValueError('Expected an owner-only directory')


def checked_prefix(value):
    """Only operate in an explicitly selected, private local hierarchy."""
    path = Path(value)
    if (not path.is_absolute() or path != path.resolve()
            or path.name != 'asei-preview'):
        raise ValueError('Use a canonical absolute path ending in asei-preview')
    private_directory(path.parent)
    return path


def _raise_walk_error(error):
    raise error


def _file_digest(path):
    digest = hashlib.sha256()
    with path.open('rb') as source:
        for chunk in iter(lambda: source.read(65536), b''):
            digest.update(chunk)
    return digest.hexdigest()


def inventory(prefix):
    """Record owned entries without following symlinks into shared runtimes."""
    entries = []
    for directory, dirs, files in os.walk(prefix, followlinks=False, onerror=_raise_walk_error):
        for name in sorted(dirs + files):
            path = Path(directory) / name
            relative = path.relative_to(prefix).as_posix()
            info = path.lstat()
            if info.st_uid != os.geteuid():
                raise ValueError('Unexpected entry owner')
            if relative == MANIFEST:
                if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1
                        or info.st_mode & 0o077):
                    raise ValueError('Unsafe manifest')
                continue
            entry = {'path': relative, 'mode': stat.S_IMODE(info.st_mode),
                     'uid': info.st_uid, 'gid': info.st_gid}
            if stat.S_ISLNK(info.st_mode):
                entry.update(kind='link', target=os.readlink(path))
            elif stat.S_ISDIR(info.st_mode):
                entry.update(kind='directory')
            elif stat.S_ISREG(info.st_mode) and info.st_nlink == 1:
                entry.update(kind='file', sha256=_file_digest(path))
            else:
                raise ValueError('Unexpected file type or hard link')
            entries.append(entry)
    return sorted(entries, key=lambda entry: entry['path'])


def install(prefix, revision):
    """Create a fresh private venv and immutable-by-convention CLI archive."""
    # Never adopt an existing installation or silently replace its files.
    prefix.mkdir(mode=0o700)
    source = Path(__file__).resolve().parents[1] / 'src/asei/sdm'
    # No package download, pip bootstrap or project PYTHONPATH is needed.
    venv.EnvBuilder(with_pip=False, symlinks=True).create(prefix / 'runtime')
    archive = prefix / 'sdm.pyz'
    with zipfile.ZipFile(archive, 'x', compression=zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr('__main__.py', 'from asei.sdm.cli import main\nraise SystemExit(main())\n')
        bundle.writestr('asei/__init__.py', '')
        bundle.writestr('asei/sdm/__init__.py', '')
        for module in MODULES:
            bundle.write(source / (module + '.py'), 'asei/sdm/' + module + '.py')
    shutil.copyfile(source.parents[2] / 'LICENSE', prefix / 'LICENSE')
    launcher = prefix / 'sdm'
    interpreter = shlex.quote(str(prefix / 'runtime/bin/python'))
    # -I ignores PYTHONPATH and user site packages; -B avoids new bytecode
    # files that would invalidate the ownership inventory on uninstall.
    launcher.write_text('#!/bin/sh\nexec ' + interpreter + ' -I -B '
                        + shlex.quote(str(archive)) + ' "$@"\n', encoding='utf-8')
    launcher.chmod(0o700)
    manifest = {'format': 1, 'source_revision_label': revision,
                'python': sys.version.split()[0], 'base_executable': sys.executable,
                'prefix': str(prefix), 'dispatch_enabled': False,
                'entries': inventory(prefix)}
    # Publish only a complete inventory. A failed install leaves its private
    # directory for inspection and never claims ownership of unknown files.
    temporary = prefix / '.manifest.tmp'
    temporary.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    temporary.rename(prefix / MANIFEST)
    return {'launcher': str(launcher), 'manifest': str(prefix / MANIFEST),
            'dispatch_enabled': False}


def uninstall(prefix, apply):
    """Review or remove only exact recorded entries, retaining external state."""
    private_directory(prefix)
    actual = inventory(prefix)
    manifest = json.loads((prefix / MANIFEST).read_text(encoding='utf-8'))
    if (manifest.get('format') != 1 or manifest.get('prefix') != str(prefix)
            or manifest.get('dispatch_enabled') is not False
            or manifest.get('entries') != actual):
        raise ValueError('Installation differs from manifest; review manually')
    # Use the actual scanned paths, not arbitrary paths from the manifest.
    # Unknown files (including databases inside the prefix) prevent removal.
    result = {'apply': apply, 'remove': [entry['path'] for entry in actual]
              + [MANIFEST, '.'], 'external_state_retained': True}
    if apply:
        # Deepest entries first; unlink symlinks rather than their targets.
        for entry in sorted(actual, key=lambda item: item['path'].count('/'), reverse=True):
            path = prefix / entry['path']
            if entry['kind'] == 'directory':
                path.rmdir()
            else:
                path.unlink()
        (prefix / MANIFEST).unlink()
        prefix.rmdir()
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    create = commands.add_parser('install')
    create.add_argument('--prefix', required=True)
    create.add_argument('--source-revision', required=True,
                        help='Operator-supplied source revision label, not independently verified')
    remove = commands.add_parser('uninstall')
    remove.add_argument('--prefix', required=True)
    remove.add_argument('--apply', action='store_true', help='Actually remove; default is dry run')
    args = parser.parse_args(argv)
    if os.geteuid() == 0 or sys.version_info < (3, 10) or not sys.platform.startswith('linux'):
        print('Requires non-root Linux and Python 3.10+', file=sys.stderr)
        return 1
    old_umask = os.umask(0o077)
    try:
        prefix = checked_prefix(args.prefix)
        if args.command == 'install':
            result = install(prefix, args.source_revision)
        else:
            result = uninstall(prefix, args.apply)
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, ValueError, RuntimeError, TypeError, AttributeError) as error:
        print('Preview lifecycle refused or failed: ' + type(error).__name__, file=sys.stderr)
        return 1
    finally:
        os.umask(old_umask)


if __name__ == '__main__':
    raise SystemExit(main())
