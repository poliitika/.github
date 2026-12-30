"""Derive a country timeline from validated institutional snapshots."""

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
    collections = dict(DATES)
    if 'terms' not in snapshots:
        if any('term_id' in row or 'assembly_id' in row for row in snapshots['elections']['elections'].values()):
            raise ValueError('Missing parliamentary snapshot for linked elections')
        del collections['terms']
    if 'governments' not in snapshots:
        del collections['governments']
    if 'parties' in snapshots:
        collections['parties'] = {'registered_on': 'party_registration', 'deregistered_on': 'party_deregistration'}
    if 'referendums' in snapshots:
        collections['referendums'] = {'referendum_date': 'referendum'}
    if 'assemblies' in snapshots.get('terms', {}):
        collections['assemblies'] = {'start_date': 'assembly_start', 'end_date': 'assembly_end'}
    for collection, fields in collections.items():
        data = snapshots['terms' if collection == 'assemblies' else collection]
        if data['country_code'] != country:
            raise ValueError('Mismatched country')
        sources[collection] = {k: data[k] for k in ('retrieved_on', 'sources')}
        for key, row in data[collection].items():
            dates = [(row.get(field), kind, field, None) for field, kind in fields.items()]
            if collection == 'elections' and key.startswith(country + ':election:municipal:'):
                dates = [(row['election_date'], 'municipal_election', 'election_date', None)]
            elif collection == 'elections' and key.startswith(country + ':election:assembly:'):
                dates = [(row['election_date'], 'assembly_election', 'election_date', None)]
            elif collection == 'elections' and key.startswith(country + ':election:european-parliament:'):
                dates = [(row['election_date'], 'european_parliament_election', 'election_date', None)]
                if 'additional_seat' in row:
                    seat = row['additional_seat']
                    results = row.get('results', {})
                    if 'party_id' in seat:
                        matched = 'other_list_name' not in seat and seat['party_id'] in results.get('parties', {})
                    else:
                        matched = sum(g['name'] == seat.get('other_list_name') for g in results.get('other_lists', [])) == 1
                    if (not matched or seat['effective_on'] <= row.get('election_end_date', row['election_date'])
                            or not set(seat['sources']).issubset(data['sources'])):
                        raise ValueError(f'Inconsistent additional seat for {key}')
                    dates.append((seat['effective_on'], 'additional_seat', 'additional_seat', seat))
            elif collection == 'elections' and 'mixed_member' in row:
                tiers = row['mixed_member']
                previous = row.get('election_end_date', row['election_date'])
                rounds = [('runoff', tiers.get('runoff', {}).get('election_date'))]
                if 'rerun' in tiers:
                    for rerun in [tiers['rerun'], *tiers.get('later_reruns', [])]:
                        rounds.append(('rerun', rerun['election_date']))
                        rounds.append(('rerun_runoff', rerun.get('runoff_date')))
                for kind, day in rounds:
                    if day is not None:
                        if day <= previous:
                            raise ValueError(f'Inconsistent {kind} date for {key}')
                        dates.append((day, 'parliamentary_' + kind, 'mixed_member', None))
                        previous = day
            if collection == 'parties':
                if 'merged_into' in row:
                    dates.append((row['merged_into'].get('effective_on'), 'party_merger', 'merged_into', None))
                for name in row.get('former_names', []):
                    dates.append((name.get('end_date'), 'party_name_change', 'former_names', name))
            if collection == 'governments' and row.get('coalitions'):
                periods = row['coalitions']
                starts = [period['start_date'] for period in periods]
                if (starts[0] != row['start_date'] or starts != sorted(set(starts))
                        or (row['end_date'] and starts[-1] >= row['end_date'])):
                    raise ValueError(f'Inconsistent coalition dates for {key}')
                dates = [(row['end_date'], 'government_end', 'end_date', None)]
                for i, period in enumerate(periods):
                    kind = 'coalition_change' if i else 'government_start'
                    dates.append((period['start_date'], kind, 'coalitions', period))
            for day, kind, field, period in dates:
                if day is None:
                    continue
                event = {'date': day, 'type': kind, 'record_id': key, 'collection': collection,
                         'scheduled': day > data['retrieved_on']}
                if collection == 'governments' and row.get('in_exile') is True:
                    event['in_exile'] = True
                flags = [f for f in row.get('flags', []) if f.get('field', field) == field]
                last_field = {'election_date': 'election_end_date',
                              'referendum_date': 'referendum_end_date'}.get(field)
                if last_field in row:
                    last_day = row[last_field]
                    if last_day <= day:
                        raise ValueError(f'Inconsistent polling period for {key}')
                    event[last_field] = last_day
                    flags.extend(f for f in row.get('flags', []) if f.get('field') == last_field)
                if collection == 'terms' and 'date_basis' in row:
                    event['date_basis'] = row['date_basis']
                    if row['date_basis'] != 'session_calendar':
                        event['type'] = 'parliament_term_start' if field == 'start_date' else 'parliament_term_end'
                    flags.extend(f for f in row.get('flags', []) if f.get('field') == 'date_basis')
                if collection == 'assemblies':
                    event.update(name=row['name'], date_basis=row['date_basis'], sources=[row['source']])
                if kind == 'referendum':
                    if key != f'{country}:referendum:{day}' or not set(row['sources']).issubset(data['sources']):
                        raise ValueError(f'Inconsistent referendum for {key}')
                    event['question_ids'] = sorted(row['questions'])
                    event['sources'] = row['sources']
                    flags.extend(f for f in row.get('flags', []) if f.get('field') in ('questions', 'sources'))
                elif kind == 'party_merger':
                    merger = row['merged_into']
                    event['successor_id'] = merger['party_id']
                    event['kind'] = merger['kind']
                    event['sources'] = [merger['source']]
                elif collection == 'parties':
                    event['sources'] = [row['registry_source']]
                    flags.extend(f for f in row.get('flags', []) if f.get('field') == 'registry_source')
                if kind == 'party_name_change':
                    event['previous_name'] = period['name']
                elif kind == 'additional_seat':
                    field_name = 'party_id' if 'party_id' in period else 'other_list_name'
                    event[field_name] = period[field_name]
                    event['sources'] = period['sources']
                elif period:
                    event['partners'] = period['partners']
                    event['sources'] = period['sources']
                    if kind == 'government_start':
                        flags.extend(f for f in row.get('flags', []) if f.get('field') == 'start_date')
                if kind == 'parliamentary_election':
                    term_id = row['term_id']
                    term = snapshots['terms']['terms'].get(term_id)
                    if term is None or term.get('election_date', day) != day:
                        raise ValueError(f'Inconsistent parliamentary term for {key}')
                    event['term_id'] = term_id
                    flags.extend(f for f in row.get('flags', []) if f.get('field') == 'term_id')
                    flags.extend(f for f in term.get('flags', []) if f.get('field') == 'election_date')
                elif kind == 'assembly_election':
                    assembly_id = row['assembly_id']
                    assembly = snapshots['terms'].get('assemblies', {}).get(assembly_id)
                    if (not assembly_id.startswith(country + ':assembly:') or assembly is None
                            or event.get('election_end_date', day) >= assembly['start_date']):
                        raise ValueError(f'Inconsistent assembly for {key}')
                    event['assembly_id'] = assembly_id
                    flags.extend(f for f in row.get('flags', []) if f.get('field') == 'assembly_id')
                if flags:
                    event['flags'] = flags
                events.append(event)
    events.sort(key=lambda e: (e['date'], e['type'], e['record_id']))
    return {'country_code': country, 'inputs': sources, 'events': events}


def build(root, country):
    if not re.fullmatch('[a-z]{2}', country):
        raise ValueError('Expected a two-letter lowercase country code')
    snapshots = {}
    optional = ('parliaments', 'governments', 'parties', 'referendums')
    for name in ('elections', *optional):
        repo = root / name
        path = repo / 'data' / f'{country}.json'
        if name in optional and not path.is_file():
            continue
        collection, validator = validator_for(repo)
        snapshots[collection] = load_snapshot(path, collection, validator)
    return timeline(country, snapshots)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('country')
    args = parser.parse_args()
    print(json.dumps(build(Path(__file__).resolve().parents[2], args.country), ensure_ascii=False, indent=2))
