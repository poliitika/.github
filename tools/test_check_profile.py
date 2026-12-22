import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest


class ProfileTest(unittest.TestCase):
    def test_staged_dataset_warns_and_staged_profile_enforces(self):
        with TemporaryDirectory() as tmp:
            shared = Path(tmp) / '.github'
            repo = Path(tmp) / 'parliaments'
            script = shared / 'tools/check_profile.py'
            script.parent.mkdir(parents=True)
            shutil.copy(Path(__file__).with_name(script.name), script)
            for path in (shared, repo):
                subprocess.run(['git', 'init', '-q', str(path)], check=True)
                (path / '.git/hooks/pre-commit').symlink_to(script)

            def git(path, *args, ok=True):
                result = subprocess.run(['git', '-C', path, '-c', 'user.name=Test',
                                         '-c', 'user.email=test@example.invalid', *args],
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode == 0, ok, result.stderr)
                return result.stderr

            data = repo / 'data/ee.json'
            data.parent.mkdir()
            data.write_text(json.dumps({'terms': {'one': {}}}))
            profile = shared / 'profile/README.md'
            profile.parent.mkdir()
            base = 'https://github.com/poliitika/parliaments'
            profile.write_text(f'[Terms]({base}) [EE: 1]({base}/blob/main/data/ee.json)')
            git(shared, 'add', 'profile')
            git(shared, 'commit', '--no-verify', '-qm', 'Fixture')
            git(repo, 'add', 'data')
            data.write_text('{"terms": {}}')
            self.assertNotIn('Expected:', git(repo, 'commit', '-qm', 'One term'))
            git(repo, 'add', 'data')
            self.assertIn('Expected: [EE: 0]', git(repo, 'commit', '-qm', 'No terms'))
            profile.write_text(profile.read_text() + '\n')
            git(shared, 'add', 'profile')
            profile.write_text(profile.read_text().replace('EE: 1', 'EE: 0'))
            self.assertIn('Outdated: [EE: 1]', git(shared, 'commit', '-qm', 'Stale', ok=False))
            git(shared, 'add', 'profile')
            git(shared, 'commit', '-qm', 'Current')
            git(repo, 'rm', '-q', 'data/ee.json')
            self.assertIn('Outdated: [EE: 0]', git(repo, 'commit', '-qm', 'Remove country'))
