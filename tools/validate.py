"""Validate one or more country dataset repositories (requires jsonschema)."""

import argparse
import json
import re
from datetime import date
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('Duplicate JSON object key')
    return obj


def validator_for(repo):
    schema_path, = repo.glob('*.schema.json')
    collection = schema_path.name.removesuffix('.schema.json')
    schema = json.loads(schema_path.read_text(encoding='utf-8'), object_pairs_hook=unique)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return collection, validator


def check_party_history(data):
    parties = data['parties']
    for key, row in parties.items():
        start = row.get('registered_on', '')
        end = row.get('deregistered_on', data['retrieved_on'])
        if not start <= end <= data['retrieved_on']:
            raise ValueError(f'Inconsistent register dates for {key}')
        if 'registry_source' in row and row['registry_source'] not in data['sources']:
            raise ValueError(f'Unlisted registry source for {key}')
        boundary = start
        for name in row.get('former_names', []):
            if 'start_date' not in name:
                continue
            if not boundary <= name['start_date'] < name['end_date'] <= end:
                raise ValueError(f'Inconsistent former name dates for {key}')
            boundary = name['end_date']
        seen = set()
        current = key
        while 'merged_into' in parties[current]:
            seen.add(current)
            merger = parties[current]['merged_into']
            current = merger['party_id']
            if current not in parties or current in seen:
                raise ValueError(f'Invalid successor chain for {key}')
        if 'merged_into' not in row:
            continue
        merger = row['merged_into']
        if merger['source'] not in data['sources']:
            raise ValueError(f'Unlisted merger source for {key}')
        if 'effective_on' not in merger:
            if not any(f.get('field') == 'merged_into' for f in row.get('flags', [])):
                raise ValueError(f'Unexplained missing merger date for {key}')
            continue
        day = merger['effective_on']
        target = parties[merger['party_id']]
        if (not start <= day <= end or day < target.get('registered_on', '')
                or ('deregistered_on' in target and day >= target['deregistered_on'])):
            raise ValueError(f'Inconsistent merger date for {key}')


def load_snapshot(path, collection, validator):
    data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)
    if collection in ('people', 'candidacies'):
        if not validator.is_valid(data):
            raise ValueError(f'{path}: invalid snapshot')
    else:
        validator.validate(data)
    if data['country_code'] != path.stem:
        raise ValueError(f'{path}: wrong country_code')
    records = data[collection]
    if collection == 'terms':
        assemblies = data.get('assemblies', {})
        for key, record in assemblies.items():
            if record['source'] not in data['sources']:
                raise ValueError(f'{path}: unlisted source for {key}')
        records = {**records, **assemblies}
    for key, record in records.items():
        # Person UUIDs are global; only their candidacy references are country-specific.
        links = record['candidacy_ids'] if collection == 'people' else [key]
        if any(not link.startswith(path.stem + ':') for link in links):
            raise ValueError(f'{path}: wrong country prefix')
        label = collection if collection in ('people', 'candidacies') else key
        for flag in record.get('flags', []):
            if 'field' in flag and flag['field'] not in record:
                raise ValueError(f'{path}: flag refers to a missing field on {label}')
            if date.fromisoformat(flag['checked_on']) > date.today():
                raise ValueError(f'{path}: future flag check on {label}')
        if record.get('end_date') and date.fromisoformat(record['end_date']) < date.fromisoformat(record['start_date']):
            raise ValueError(f'{path}: end before start on {label}')
    if collection == 'parties':
        check_party_history(data)
    return data


def validate(repo):
    collection, validator = validator_for(repo)
    files = sorted((repo / 'data').glob('*.json'))
    if not files:
        raise ValueError(f'{repo}: no country snapshots')
    id_by_item = {}
    item_by_id = {}
    dates_by_id = {}
    for path in files:
        data = load_snapshot(path, collection, validator)
        if collection == 'people':
            for person_id, person in data['people'].items():
                dates = tuple(person.get(field) for field in (
                    'birth_date', 'birth_date_qualifier', 'death_date', 'death_date_qualifier'))
                if dates_by_id.setdefault(person_id, dates) != dates:
                    raise ValueError(f'{path}: inconsistent life dates for a shared person ID')
                for field in ('source', 'birth_date_source', 'death_date_source'):
                    url = person.get(field, '')
                    if not re.fullmatch(r'https://www\.wikidata\.org/wiki/Q[1-9][0-9]*', url):
                        continue
                    if id_by_item.setdefault(url, person_id) != person_id:
                        raise ValueError(f'{path}: Wikidata item has multiple person IDs')
                    if item_by_id.setdefault(person_id, url) != url:
                        raise ValueError(f'{path}: person ID has multiple Wikidata items')
        print(f'{path}: {len(data[collection])} {collection}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repositories', nargs='+', type=Path)
    for repository in parser.parse_args().repositories:
        validate(repository)
