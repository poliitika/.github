import json
import unittest
from pathlib import Path

from timeline import build, timeline


ROOT = Path(__file__).resolve().parents[2]


class TimelineTest(unittest.TestCase):
    def setUp(self):
        meta = {'country_code': 'lv', 'retrieved_on': '2025-01-01', 'sources': ['https://example.org']}
        self.election = {'election_date': '2024-01-01', 'term_id': 'lv:parliament:1'}
        self.term = {'election_date': '2024-01-01', 'start_date': '2024-01-10', 'end_date': '2025-02-01'}
        self.data = {
            'terms': dict(meta, terms={'lv:parliament:1': self.term}),
            'elections': dict(meta, elections={'lv:election:parliament:2024': self.election}),
            'governments': dict(meta, governments={
                'lv:government:1': {'start_date': '2024-01-01', 'end_date': '2024-02-01'},
                'lv:government:2': {'start_date': '2024-02-01', 'end_date': None}}),
        }

    def test_two_elections_in_one_year(self):
        key = 'lv:election:european-parliament:2024'
        self.data['elections']['elections'][key] = {'election_date': '2024-06-08'}
        events = [e for e in timeline('lv', self.data)['events'] if e['collection'] == 'elections']
        self.assertEqual([e['type'] for e in events], ['parliamentary_election', 'european_parliament_election'])
        self.assertEqual(events[1]['record_id'], key)
        self.assertNotIn('term_id', events[1])

    def test_european_poll_without_a_national_parliament_snapshot(self):
        data = {'elections': self.data['elections']}
        polls = data['elections']['elections']
        with self.assertRaisesRegex(ValueError, 'Missing parliamentary'):
            timeline('lv', data)
        polls.clear()
        polls['lv:election:european-parliament:2024'] = {'election_date': '2024-06-08'}
        result = timeline('lv', data)
        self.assertEqual(list(result['inputs']), ['elections'])
        event, = result['events']
        self.assertEqual(event['type'], 'european_parliament_election')
        polls['lv:election:assembly:1920'] = {'assembly_id': 'lv:assembly:example'}
        with self.assertRaisesRegex(ValueError, 'Missing parliamentary'):
            timeline('lv', data)

    def test_runoff_uses_original_election_without_a_second_term(self):
        runoff = {'election_date': '2024-01-08'}
        self.election['mixed_member'] = {'runoff': runoff}
        first, second = [e for e in timeline('lv', self.data)['events'] if e['collection'] == 'elections']
        self.assertEqual((second['date'], second['type']), ('2024-01-08', 'parliamentary_runoff'))
        self.assertEqual(second['record_id'], first['record_id'])
        self.assertNotIn('term_id', second)
        runoff['election_date'] = first['date']
        with self.assertRaisesRegex(ValueError, 'runoff date'):
            timeline('lv', self.data)

    def test_rerun_follows_original_rounds_without_another_term(self):
        rerun = {'election_date': '2024-02-01', 'runoff_date': '2024-02-15', 'districts': {'3': 'runoff'}}
        later = {'election_date': '2024-03-01', 'districts': {'3': 'first_round'}}
        self.election['mixed_member'] = {'runoff': {'election_date': '2024-01-08'}, 'rerun': rerun, 'later_reruns': [later]}
        events = [e for e in timeline('lv', self.data)['events'] if e['collection'] == 'elections']
        self.assertEqual([e['type'] for e in events[2:]],
                         ['parliamentary_rerun', 'parliamentary_rerun_runoff', 'parliamentary_rerun'])
        self.assertEqual(events[-1]['date'], later['election_date'])
        self.assertEqual(len({e['record_id'] for e in events}), 1)
        self.assertEqual(sum('term_id' in e for e in events), 1)
        for field in ('election_date', 'runoff_date'):
            original = rerun[field]
            rerun[field] = '2024-01-08'
            with self.assertRaisesRegex(ValueError, 'rerun'):
                timeline('lv', self.data)
            rerun[field] = original
        later['election_date'] = rerun['runoff_date']
        with self.assertRaisesRegex(ValueError, 'rerun date'):
            timeline('lv', self.data)

    def test_municipal_poll_does_not_start_a_parliamentary_term(self):
        key = 'lv:election:municipal:2024'
        self.data['elections']['elections'][key] = {'election_date': '2024-06-08', 'municipalities': 42}
        event, = [e for e in timeline('lv', self.data)['events'] if e['record_id'] == key]
        self.assertEqual((event['date'], event['type']), ('2024-06-08', 'municipal_election'))
        self.assertNotIn('term_id', event)

    def test_later_seat_is_not_another_election(self):
        key = 'lv:election:european-parliament:2024'
        seat = {'party_id': 'lv:reg:A', 'sources': ['https://example.org'], 'effective_on': '2024-12-01'}
        row = {'election_date': '2024-06-08', 'additional_seat': seat, 'results': {'parties': {'lv:reg:A': {}}}}
        self.data['elections']['elections'][key] = row
        events = [e for e in timeline('lv', self.data)['events'] if e['record_id'] == key]
        self.assertEqual([e['type'] for e in events], ['european_parliament_election', 'additional_seat'])
        self.assertEqual(events[1]['party_id'], 'lv:reg:A')
        self.assertEqual(events[1]['sources'], seat['sources'])
        for change in [dict(effective_on='2024-06-08'), dict(party_id='lv:reg:B'), dict(sources=['https://other.org'])]:
            row['additional_seat'] = {**seat, **change}
            with self.assertRaisesRegex(ValueError, 'additional seat'):
                timeline('lv', self.data)
        del seat['party_id']
        row['results']['other_lists'] = [{'name': 'List A'}]
        row['additional_seat'] = dict(seat, other_list_name='List A')
        event, = [e for e in timeline('lv', self.data)['events'] if e['type'] == 'additional_seat']
        self.assertEqual(event['other_list_name'], 'List A')
        self.assertNotIn('party_id', event)
        for change in [{}, dict(other_list_name='List B'), dict(other_list_name='List A', party_id='lv:reg:A')]:
            row['additional_seat'] = {**seat, **change}
            with self.assertRaisesRegex(ValueError, 'additional seat'):
                timeline('lv', self.data)

    def test_referendum_is_one_event_per_poll(self):
        baseline = timeline('lv', self.data)
        self.assertNotIn('referendums', baseline['inputs'])
        key = 'lv:referendum:2024-06-08'
        row = {'referendum_date': '2024-06-08', 'questions': {'main': {}, 'additional': {}},
               'sources': ['https://example.org'], 'flags': [{'field': 'questions'}]}
        self.data['referendums'] = {'country_code': 'lv', 'retrieved_on': '2025-01-01',
                                    'sources': row['sources'], 'referendums': {key: row}}
        result = timeline('lv', self.data)
        self.assertEqual([e for e in result['events'] if e['type'] != 'referendum'], baseline['events'])
        event, = [e for e in result['events'] if e['type'] == 'referendum']
        self.assertEqual((event['record_id'], event['date']), (key, row['referendum_date']))
        self.assertEqual(event['question_ids'], ['additional', 'main'])
        self.assertEqual(event['sources'], row['sources'])
        self.assertEqual(event['flags'], row['flags'])
        row['referendum_end_date'] = '2024-06-10'
        row['flags'].append({'field': 'referendum_end_date'})
        event, = [e for e in timeline('lv', self.data)['events'] if e['type'] == 'referendum']
        self.assertEqual((event['date'], event['referendum_end_date']), ('2024-06-08', '2024-06-10'))
        self.assertCountEqual(event['flags'], row['flags'])
        self.data['referendums']['referendums'][key] = {**row, 'referendum_end_date': '2024-06-08'}
        with self.assertRaisesRegex(ValueError, 'polling period'):
            timeline('lv', self.data)
        for field, value in [('referendum_date', '2024-06-09'), ('sources', ['https://other.org'])]:
            self.data['referendums']['referendums'][key] = {**row, field: value}
            with self.assertRaisesRegex(ValueError, 'referendum'):
                timeline('lv', self.data)

    def test_term_boundaries_without_government_data(self):
        del self.data['governments']
        self.term['date_basis'] = 'first_sitting'
        self.term['flags'] = [{'field': 'date_basis'}]
        result = timeline('lv', self.data)
        self.assertNotIn('governments', result['inputs'])
        election, start, end = result['events']
        self.assertEqual(election['term_id'], start['record_id'])
        self.assertEqual([start['type'], end['type']], ['parliament_term_start', 'parliament_term_end'])
        for event in (start, end):
            self.assertEqual(event['date_basis'], 'first_sitting')
            self.assertEqual(event['flags'], self.term['flags'])
        self.term.update(date_basis='result_confirmation', end_date=None)
        events = timeline('lv', self.data)['events']
        self.assertEqual(len(events), 2)
        self.assertEqual(events[1]['date_basis'], 'result_confirmation')

    def test_assembly_dates_use_the_parliamentary_snapshot(self):
        key = 'lv:assembly:example'
        row = {'name': 'Example', 'start_date': '2020-04-04', 'end_date': '2020-08-08',
               'date_basis': 'sitting_dates', 'source': 'https://example.org'}
        self.data['terms']['assemblies'] = {key: row}
        result = timeline('lv', self.data)
        first, last = [event for event in result['events'] if event['collection'] == 'assemblies']
        self.assertEqual((first['type'], first['date']), ('assembly_start', row['start_date']))
        self.assertEqual((last['type'], last['date']), ('assembly_end', row['end_date']))
        for event in (first, last):
            self.assertEqual(event['record_id'], key)
            self.assertEqual(event['name'], row['name'])
            self.assertEqual(event['date_basis'], row['date_basis'])
            self.assertEqual(event['sources'], [row['source']])
        self.assertEqual(result['inputs']['assemblies'], result['inputs']['terms'])

    def test_assembly_election_links_to_an_assembly(self):
        key = 'lv:election:assembly:2024'
        assembly_id = 'lv:assembly:example'
        opening = '2024-05-01'
        assembly = {'name': 'Example', 'start_date': opening, 'end_date': '2024-08-08',
                    'date_basis': 'sitting_dates', 'source': 'https://example.org'}
        self.data['terms']['assemblies'] = {assembly_id: assembly}
        baseline = timeline('lv', self.data)
        row = {'election_date': '2024-04-04', 'election_end_date': '2024-04-06', 'assembly_id': assembly_id,
               'flags': [{'field': 'assembly_id'}]}
        elections = self.data['elections']['elections']
        elections[key] = row
        result = timeline('lv', self.data)
        event, = [e for e in result['events'] if e['record_id'] == key]
        self.assertEqual(event, {'type': 'assembly_election', 'collection': 'elections', 'record_id': key,
                                 'date': '2024-04-04', 'election_end_date': '2024-04-06', 'assembly_id': assembly_id,
                                 'scheduled': False, 'flags': row['flags']})
        self.assertEqual([e for e in result['events'] if e['record_id'] != key], baseline['events'])

        self.data['terms']['assemblies']['ee:assembly:example'] = assembly
        for change in ({'assembly_id': 'lv:assembly:missing'}, {'assembly_id': 'ee:assembly:example'},
                       {'election_end_date': opening}, {'election_end_date': '2024-05-02'}):
            elections[key] = {**row, **change}
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, 'Inconsistent assembly'):
                timeline('lv', self.data)
        elections[key] = {'election_date': opening, 'assembly_id': assembly_id}
        with self.assertRaisesRegex(ValueError, 'Inconsistent assembly'):
            timeline('lv', self.data)

    def test_multiple_polling_days(self):
        self.election['election_end_date'] = '2024-01-03'
        event, = [e for e in timeline('lv', self.data)['events'] if e['type'] == 'parliamentary_election']
        self.assertEqual((event['date'], event['election_end_date']), ('2024-01-01', '2024-01-03'))
        self.election['election_end_date'] = '2024-01-01'
        with self.assertRaisesRegex(ValueError, 'polling period'):
            timeline('lv', self.data)

    def test_calendar_and_handover(self):
        self.term['flags'] = [{'field': 'start_date'}]
        self.election['flags'] = [{'field': 'districts'}]
        events = timeline('lv', self.data)['events']
        self.assertEqual(len(events), 6)
        self.assertEqual([e['type'] for e in events if e['date'] == '2024-02-01'],
                         ['government_end', 'government_start'])
        self.assertEqual([e['type'] for e in events if 'flags' in e], ['parliament_calendar_start'])
        self.assertEqual([e['type'] for e in events if e['scheduled']], ['parliament_calendar_end'])

    def test_coalition_change_is_not_a_new_government(self):
        cabinet = self.data['governments']['governments']['lv:government:1']
        a, b = {'name': 'A'}, {'name': 'B'}
        cabinet['coalitions'] = [
            {'start_date': '2024-01-01', 'partners': [a, b], 'sources': ['https://example.org']},
            {'start_date': '2024-01-15', 'partners': [a], 'sources': ['https://example.org']},
        ]
        cabinet['flags'] = [{'field': 'start_date'}, {'field': 'coalitions'}]
        events = [e for e in timeline('lv', self.data)['events'] if e['record_id'] == 'lv:government:1']
        self.assertEqual([e['type'] for e in events], ['government_start', 'coalition_change', 'government_end'])
        self.assertEqual(events[0]['partners'], [a, b])
        self.assertEqual(events[1]['partners'], [a])
        self.assertEqual(events[1]['flags'], [{'field': 'coalitions'}])
        self.assertNotIn('flags', events[2])
        for i, day in [(0, '2024-01-02'), (1, '2024-01-01'), (1, '2024-02-01')]:
            period = cabinet['coalitions'][i]
            original = period['start_date']
            period['start_date'] = day
            with self.assertRaises(ValueError):
                timeline('lv', self.data)
            period['start_date'] = original

    def test_exile_cabinet_overlaps_domestic_cabinet(self):
        baseline = timeline('lv', self.data)['events']
        key = 'lv:government:3'
        self.data['governments']['governments'][key] = {
            'start_date': '2024-01-12', 'end_date': '2024-01-27', 'in_exile': True,
            'coalitions': [
                {'start_date': '2024-01-12', 'partners': [{'name': 'A'}], 'sources': ['https://example.org']},
                {'start_date': '2024-01-15', 'partners': [{'name': 'B'}], 'sources': ['https://example.org']},
            ],
        }
        events = timeline('lv', self.data)['events']
        self.assertEqual([e for e in events if 'in_exile' not in e], baseline)
        self.assertEqual([(e['date'], e['type'], e['record_id']) for e in events if e.get('in_exile') is True], [
            ('2024-01-12', 'government_start', key),
            ('2024-01-15', 'coalition_change', key),
            ('2024-01-27', 'government_end', key),
        ])

    def test_party_name_changes_use_only_verified_end_dates(self):
        source = 'https://example.org/card'
        old = {'name': 'A', 'start_date': '2000-01-01', 'end_date': '2002-03-04'}
        party = {'name': 'C', 'registry_source': source, 'former_names': [old, {'name': 'B'}]}
        self.data['parties'] = {'country_code': 'lv', 'retrieved_on': '2025-01-01', 'sources': [source],
                                'parties': {'lv:reg:A': party}}
        events = [e for e in timeline('lv', self.data)['events'] if e['collection'] == 'parties']
        self.assertEqual([(e['date'], e['type'], e['previous_name']) for e in events],
                         [('2002-03-04', 'party_name_change', 'A')])

    def test_party_merger_and_deletion_are_distinct(self):
        source = 'https://example.org/card'
        link = {'party_id': 'lv:reg:B', 'kind': 'absorption', 'source': source, 'effective_on': '2024-01-02'}
        predecessor = {'registered_on': '2000-01-01', 'deregistered_on': '2024-01-04',
                       'registry_source': source, 'merged_into': link, 'flags': [{'field': 'merged_into'}]}
        self.data['parties'] = {'country_code': 'lv', 'retrieved_on': '2025-01-01', 'sources': [source],
                                'parties': {'lv:reg:A': predecessor, 'lv:reg:B': {'name': 'B'}}}
        events = [e for e in timeline('lv', self.data)['events'] if e['collection'] == 'parties']
        self.assertEqual([e['type'] for e in events], ['party_registration', 'party_merger', 'party_deregistration'])
        self.assertEqual(events[1]['successor_id'], 'lv:reg:B')
        self.assertEqual(events[1]['date'], '2024-01-02')
        self.assertEqual(events[1]['flags'], predecessor['flags'])
        self.assertEqual(events[2]['date'], '2024-01-04')
        self.assertNotIn('flags', events[2])
        del link['effective_on']
        self.assertFalse(any(e['type'] == 'party_merger' for e in timeline('lv', self.data)['events']))

    def test_reject_inconsistent_inputs(self):
        with self.assertRaises(ValueError):
            timeline('ee', self.data)
        with self.assertRaises(ValueError):
            build(ROOT, '../ee')
        for field, value in [('term_id', 'lv:parliament:2'), ('election_date', '2024-01-02')]:
            self.data['elections']['elections']['lv:election:parliament:2024'] = {**self.election, field: value}
            with self.subTest(field=field), self.assertRaises(ValueError):
                timeline('lv', self.data)

    @unittest.skipUnless(all((ROOT / repo / 'data/ee.json').is_file()
                             for repo in ('elections', 'governments', 'parliaments')), 'Missing sibling snapshots')
    def test_estonian_snapshots(self):
        events = build(ROOT, 'ee')['events']
        self.assertEqual([e['date'] for e in events], sorted(e['date'] for e in events))
        election = [e for e in events if e['date'] == '2023-03-05' and e['type'] == 'parliamentary_election']
        self.assertEqual([e['term_id'] for e in election], ['ee:parliament:15'])
        historical = [e for e in events if e['type'] == 'parliamentary_election' and e['date'] < '1940-01-01']
        self.assertEqual([e['term_id'] for e in historical], [f'ee:parliament:{n}' for n in range(1, 6)])
        self.assertEqual([e['election_end_date'] for e in historical],
                         ['1920-11-29', '1923-05-07', '1926-05-17', '1929-05-13', '1932-05-23'])

    @unittest.skipUnless(all((ROOT / repo / 'data/ee.json').is_file()
                             for repo in ('elections', 'parliaments')), 'Missing sibling snapshots')
    def test_estonian_assembly_election(self):
        key = 'ee:election:assembly:1919'
        snapshot = json.loads((ROOT / 'elections/data/ee.json').read_text(encoding='utf-8'))
        if key not in snapshot['elections']:
            self.skipTest('The elections snapshot predates the 1919 aggregate')
        events = build(ROOT, 'ee')['events']
        poll, = [e for e in events if e['record_id'] == key]
        self.assertEqual(poll, {'date': '1919-04-05', 'election_end_date': '1919-04-07',
                                'type': 'assembly_election', 'collection': 'elections', 'record_id': key,
                                'assembly_id': 'ee:assembly:asutav-kogu', 'scheduled': False})
        opening, = [e for e in events if e['type'] == 'assembly_start' and e['record_id'] == poll['assembly_id']]
        self.assertEqual(opening['date'], '1919-04-23')
