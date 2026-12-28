#!/usr/bin/env -S python3 -I
"""Check the public organization profile, optionally as a Git pre-commit hook."""

import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
# Only reviewed public repositories may appear in the catalog.
PUBLIC = ('elections', 'parliaments', 'governments', 'parties', 'referendums',
          'candidacies', 'people')
PROFILE = 'profile/README.md'
BASE = 'https://github.com/poliitika/'


def git(repo, *args):
    env = os.environ.copy()
    if repo != Path.cwd():
        # Git exports the committing repository's index even to sibling commands.
        for key in subprocess.check_output(['git', 'rev-parse', '--local-env-vars'], text=True).split():
            env.pop(key, None)
    return subprocess.check_output(['git', '-C', repo, *args], env=env, text=True)


def check_people(repo):
    changes = git(repo, 'diff', '--cached', '--name-status', '--no-renames', '--diff-filter=AM', '--', 'data')
    for change in changes.splitlines():
        status, path = change.split('\t', 1)
        if not re.fullmatch(r'data/[a-z]{2}\.json', path):
            return 'Unexpected file in people/data'
        old = {} if status == 'A' else json.loads(git(repo, 'show', 'HEAD:' + path))['people']
        staged = json.loads(git(repo, 'show', ':' + path))['people']
        results = None
        for key, person in staged.items():
            if old.get(key) == person:
                continue
            if not person.get('candidacy_ids'):
                return f'{path}: new or changed person without a candidacy'
            if results is None:
                results = json.loads(git(ROOT / 'candidacies', 'show', 'HEAD:' + path))['candidacies']
            if any(results.get(cid, {}).get('person_id') != key for cid in person['candidacy_ids']):
                return f'{path}: missing reciprocal link in committed candidacies'


def check(repo, profile, staged):
    name = repo.name
    collection = 'terms' if name == 'parliaments' else name
    paths = (git(repo, 'ls-files', '--', 'data') if staged else
             git(repo, 'ls-tree', '-r', '--name-only', 'HEAD', 'data'))
    expected = set()
    for path in paths.splitlines():
        if not re.fullmatch(r'data/[a-z]{2}\.json', path):
            continue
        data = json.loads(git(repo, 'show', (':' if staged else 'HEAD:') + path))
        count = len(data[collection])
        code = Path(path).stem.upper()
        expected.add(f'[{code}: {count:,}]({BASE}{name}/blob/main/{path})')
    actual = set(re.findall(r'\[[^\]\n]*\]\(' + re.escape(BASE + name) + r'/blob/main/data/[^)]+\)', profile))
    if f']({BASE}{name})' not in profile:
        yield f'Missing dataset link: {name}'
    for link in sorted(expected - actual):
        yield f'Expected: {link}'
    for link in sorted(actual - expected):
        yield f'Outdated: {link}'


def main():
    hook = Path(sys.argv[0]).name == 'pre-commit'
    current = Path.cwd()
    shared = ROOT / '.github'
    if hook:
        if current.parent != ROOT or current.name not in (*PUBLIC, '.github'):
            print('Not in the public catalog. Review the profile only after public release.', file=sys.stderr)
            return 0
        changed = git(current, 'diff', '--cached', '--name-only', '--no-renames').splitlines()
        if any(p in ('README.md', 'LICENSE') or p.endswith('.schema.json') or
               p.startswith(('docs/', 'tools/')) for p in changed):
            print('Review .github/profile/README.md if scope, usage, privacy or licensing changed.', file=sys.stderr)
        if current == shared and PROFILE not in changed:
            return 0
        if current.name == 'people':
            issue = check_people(current)
            if issue:
                print(issue, file=sys.stderr)
                return 1
    if hook and current != shared:
        profile = git(shared, 'show', 'HEAD:' + PROFILE)
        repos = [current]
    else:
        profile = git(shared, 'show', ':' + PROFILE) if hook else (shared / PROFILE).read_text(encoding='utf-8')
        repos = [ROOT / name for name in PUBLIC]
    issues = []
    for repo in repos:
        if not (repo / '.git').exists():
            print(f'Profile check skipped: no sibling checkout for {repo.name}', file=sys.stderr)
            continue
        issues.extend(check(repo, profile, hook and current == repo))
    if issues:
        print('Update .github/profile/README.md:', *issues, sep='\n', file=sys.stderr)
    # Dataset commits come first; enforce consistency on the profile commit.
    return int(bool(issues) and (not hook or current == shared))


if __name__ == '__main__':
    sys.exit(main())
