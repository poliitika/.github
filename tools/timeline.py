"""Derive a country timeline from three validated institutional snapshots."""

import argparse
import json
from pathlib import Path
import re

from validate import load_snapshot, validator_for


DATES = {
    'elections': {'election_date': 'parliamentary_election'},
    'terms': {'start_date': 'parliament_calendar_start', 'end_date': 'parliament_calendar_end'},
    'governments': {'start_date': 'government_start', 'end_date': 'government_end'},
}


def timeline(country, snapshots):
    events = []
    sources = {}
    for collection, fields in DATES.items():
        data = snapshots[collection]
        if data['country_code'] != country:
            raise ValueError('Mismatched country')
        sources[collection] = {k: data[k] for k in ('retrieved_on', 'sources')}
        for key, row in data[collection].items():
            for field, kind in fields.items():
                day = row[field]
                if day is None:
                    continue
                event = {'date': day, 'type': kind, 'record_id': key, 'collection': collection,
                         'scheduled': day > data['retrieved_on']}
                flags = [f for f in row.get('flags', []) if f.get('field', field) == field]
                if collection == 'elections':
                    term_id = row['term_id']
                    term = snapshots['terms']['terms'].get(term_id)
                    if term is None or term.get('election_date', day) != day:
                        raise ValueError(f'Inconsistent parliamentary term for {key}')
                    event['term_id'] = term_id
                    flags.extend(f for f in row.get('flags', []) if f.get('field') == 'term_id')
                    flags.extend(f for f in term.get('flags', []) if f.get('field') == 'election_date')
                if flags:
                    event['flags'] = flags
                events.append(event)
    events.sort(key=lambda e: (e['date'], e['type'], e['record_id']))
    return {'country_code': country, 'inputs': sources, 'events': events}


def build(root, country):
    if not re.fullmatch('[a-z]{2}', country):
        raise ValueError('Expected a two-letter lowercase country code')
    snapshots = {}
    for name in ('elections', 'parliaments', 'governments'):
        repo = root / name
        collection, validator = validator_for(repo)
        snapshots[collection] = load_snapshot(repo / 'data' / f'{country}.json', collection, validator)
    return timeline(country, snapshots)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('country')
    args = parser.parse_args()
    print(json.dumps(build(Path(__file__).resolve().parents[2], args.country), ensure_ascii=False, indent=2))
