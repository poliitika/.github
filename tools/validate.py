"""Validate one or more country dataset repositories (requires jsonschema)."""

import argparse
import json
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


def load_snapshot(path, collection, validator):
    data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)
    if collection in ('people', 'candidacies'):
        if not validator.is_valid(data):
            raise ValueError(f'{path}: invalid snapshot')
    else:
        validator.validate(data)
    if data['country_code'] != path.stem:
        raise ValueError(f'{path}: wrong country_code')
    for key, record in data[collection].items():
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
    return data


def validate(repo):
    collection, validator = validator_for(repo)
    files = sorted((repo / 'data').glob('*.json'))
    if not files:
        raise ValueError(f'{repo}: no country snapshots')
    for path in files:
        data = load_snapshot(path, collection, validator)
        print(f'{path}: {len(data[collection])} {collection}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repositories', nargs='+', type=Path)
    for repository in parser.parse_args().repositories:
        validate(repository)
