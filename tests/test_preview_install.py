"""Test real install, execution, refusal and removal in private temp paths."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_store import specification


class PreviewInstallTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.prefix = self.root / 'asei-preview'
        self.script = Path(__file__).resolve().parents[1] / 'tools/manage_preview.py'
        self.state = self.root / 'state'
        self.state.mkdir(mode=0o700)
        self.db = self.state / 'state.sqlite'

    def manage(self, command, *args):
        return subprocess.run([sys.executable, '-I', '-B', str(self.script), command,
                               '--prefix', str(self.prefix), *args],
                              capture_output=True, text=True, timeout=15)

    def install(self):
        result = self.manage('install', '--source-revision', 'synthetic-test')
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def sdm(self, *args):
        # A project module that would fail on import must not influence SDM.
        poison = self.root / 'poison'
        poison.mkdir(exist_ok=True)
        (poison / 'asei.py').write_text('raise RuntimeError("project import")')
        result = subprocess.run([str(self.prefix / 'sdm'), '--database', str(self.db), *args],
                                cwd=poison, env={**os.environ, 'PYTHONPATH': str(poison)},
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_install_use_dry_run_remove_and_reinstall(self):
        self.install()
        self.sdm('init')
        spec = self.state / 'job.json'
        spec.write_text(json.dumps(specification()))
        job = self.sdm('submit', str(spec))['job_id']
        self.assertFalse(self.sdm('status', job)['dispatch_enabled'])
        before = self.db.read_bytes()
        plan = self.manage('uninstall')
        self.assertEqual(plan.returncode, 0, plan.stderr)
        self.assertFalse(json.loads(plan.stdout)['apply'])
        self.assertTrue((self.prefix / 'sdm').exists())
        removed = self.manage('uninstall', '--apply')
        self.assertEqual(removed.returncode, 0, removed.stderr)
        self.assertFalse(self.prefix.exists())
        self.assertEqual(self.db.read_bytes(), before)
        self.install()
        self.assertEqual(self.sdm('report', job)['job']['state'], 'CREATED')

    def test_existing_prefix_is_not_overwritten(self):
        self.prefix.mkdir(mode=0o700)
        marker = self.prefix / 'unrelated'
        marker.write_text('keep')
        self.assertNotEqual(self.manage('install', '--source-revision', 'test').returncode, 0)
        self.assertEqual(marker.read_text(), 'keep')

    def test_unexpected_file_prevents_removal(self):
        self.install()
        marker = self.prefix / 'extra.sqlite'
        marker.write_text('keep')
        self.assertNotEqual(self.manage('uninstall', '--apply').returncode, 0)
        self.assertEqual(marker.read_text(), 'keep')
        self.assertTrue((self.prefix / 'sdm').exists())

    def test_modified_launcher_prevents_removal(self):
        self.install()
        launcher = self.prefix / 'sdm'
        launcher.write_text('changed')
        self.assertNotEqual(self.manage('uninstall', '--apply').returncode, 0)
        self.assertEqual(launcher.read_text(), 'changed')

    def test_symlink_prefix_is_refused(self):
        target = self.root / 'target'
        target.mkdir(mode=0o700)
        self.prefix.symlink_to(target, target_is_directory=True)
        self.assertNotEqual(self.manage('install', '--source-revision', 'test').returncode, 0)
        self.assertEqual(list(target.iterdir()), [])

    def test_replaced_link_does_not_remove_external_file(self):
        self.install()
        external = self.root / 'external'
        external.write_text('keep')
        launcher = self.prefix / 'sdm'
        launcher.unlink()
        launcher.symlink_to(external)
        self.assertNotEqual(self.manage('uninstall', '--apply').returncode, 0)
        self.assertEqual(external.read_text(), 'keep')


if __name__ == '__main__':
    unittest.main()
