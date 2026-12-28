import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest


class ProfileTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.shared = self.root / '.github'
        self.script = self.shared / 'tools/check_profile.py'
        self.script.parent.mkdir(parents=True)
        shutil.copy(Path(__file__).with_name(self.script.name), self.script)
        self.init_repo(self.shared)

    def init_repo(self, path):
        subprocess.run(['git', 'init', '-q', str(path)], check=True)
        (path / '.git/hooks/pre-commit').symlink_to(self.script)

    def git(self, path, *args, ok=True):
        result = subprocess.run(['git', '-C', path, '-c', 'user.name=Test',
                                 '-c', 'user.email=test@example.invalid', *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stderr

    def test_staged_dataset_warns_and_staged_profile_enforces(self):
        repo = self.root / 'parliaments'
        self.init_repo(repo)
        data = repo / 'data/ee.json'
        data.parent.mkdir()
        data.write_text(json.dumps({'terms': {'one': {}}}))
        profile = self.shared / 'profile/README.md'
        profile.parent.mkdir()
        base = 'https://github.com/poliitika/parliaments'
        profile.write_text(f'[Terms]({base}) [EE: 1]({base}/blob/main/data/ee.json)')
        self.git(self.shared, 'add', 'profile')
        self.git(self.shared, 'commit', '--no-verify', '-qm', 'Fixture')
        self.git(repo, 'add', 'data')
        data.write_text('{"terms": {}}')
        self.assertNotIn('Expected:', self.git(repo, 'commit', '-qm', 'One term'))
        self.git(repo, 'add', 'data')
        self.assertIn('Expected: [EE: 0]', self.git(repo, 'commit', '-qm', 'No terms'))
        profile.write_text(profile.read_text() + '\n')
        self.git(self.shared, 'add', 'profile')
        profile.write_text(profile.read_text().replace('EE: 1', 'EE: 0'))
        self.assertIn('Outdated: [EE: 1]', self.git(self.shared, 'commit', '-qm', 'Stale', ok=False))
        self.git(self.shared, 'add', 'profile')
        self.git(self.shared, 'commit', '-qm', 'Current')
        self.git(repo, 'rm', '-q', 'data/ee.json')
        self.assertIn('Outdated: [EE: 0]', self.git(repo, 'commit', '-qm', 'Remove country'))

    def test_changed_people_require_reciprocal_candidacies(self):
        profile = self.shared / 'profile/README.md'
        profile.parent.mkdir()
        profile.write_text('[People](https://github.com/poliitika/people)')
        self.git(self.shared, 'add', 'profile')
        self.git(self.shared, 'commit', '--no-verify', '-qm', 'Fixture')
        people = self.root / 'people'
        results = self.root / 'candidacies'
        for path in (people, results):
            self.init_repo(path)
            (path / 'data').mkdir()
        (results / 'data/ee.json').write_text('{"candidacies":{"result":{"person_id":"candidate"}}}')
        self.git(results, 'add', 'data')
        self.git(results, 'commit', '-qm', 'Result')
        data = people / 'data/ee.json'
        legacy = {'source': 'https://example.org/profile', 'candidacy_ids': []}
        rows = {'legacy': legacy}

        def stage_people():
            data.write_text(json.dumps({'people': rows}))
            self.git(people, 'add', 'data')

        stage_people()
        self.assertIn('without a candidacy', self.git(people, 'commit', '-qm', 'New', ok=False))
        self.git(people, 'commit', '--no-verify', '-qm', 'Legacy fixture')
        rows['candidate'] = {'candidacy_ids': ['result']}
        stage_people()
        self.git(people, 'commit', '-qm', 'Linked person')
        legacy['name'] = 'Changed'
        stage_people()
        data.write_text('{"people": {}}')
        self.assertIn('without a candidacy', self.git(people, 'commit', '-qm', 'Edit', ok=False))
        legacy['candidacy_ids'] = ['result']
        stage_people()
        self.assertIn('reciprocal', self.git(people, 'commit', '-qm', 'Wrong link', ok=False))
