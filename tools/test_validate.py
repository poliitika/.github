import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from validate import check_party_history, validate


class ValidationTest(unittest.TestCase):
    def test_person_ids_are_global_but_candidacies_are_local(self):
        with TemporaryDirectory() as directory:
            repo = Path(directory)
            (repo / 'people.schema.json').write_text('{}')
            (repo / 'data').mkdir()
            path = repo / 'data' / 'lv.json'
            person = {'candidacy_ids': ['lv:candidacy:example']}
            data = {'country_code': 'lv', 'people': {'global-id': person}}
            path.write_text(json.dumps(data))
            validate(repo)
            person['candidacy_ids'].append('ee:candidacy:example')
            path.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'wrong country prefix'):
                validate(repo)

    def test_wikidata_person_ids_across_countries(self):
        with TemporaryDirectory() as directory:
            repo = Path(directory)
            (repo / 'people.schema.json').write_text('{}')
            (repo / 'data').mkdir()
            url = 'https://www.wikidata.org/wiki/Q999999999999'
            person = {'candidacy_ids': [], 'birth_date_source': url}
            (repo / 'data/ee.json').write_text(json.dumps({'country_code': 'ee', 'people': {'a': person}}))
            path = repo / 'data/fi.json'
            for key, source, error in [('a', url, None), ('b', url, 'multiple person IDs'),
                                       ('a', url + '1', 'multiple Wikidata items')]:
                row = {'candidacy_ids': [], 'source': source}
                path.write_text(json.dumps({'country_code': 'fi', 'people': {key: row}}))
                if error:
                    with self.assertRaisesRegex(ValueError, error):
                        validate(repo)
                else:
                    validate(repo)

    def test_shared_life_dates(self):
        with TemporaryDirectory() as directory:
            repo = Path(directory)
            (repo / 'people.schema.json').write_text('{}')
            (repo / 'data').mkdir()
            person = {'candidacy_ids': [], 'birth_date': '1850', 'birth_date_qualifier': 'probable',
                      'death_date': '1930-04', 'birth_date_source': 'https://example.org/a'}

            def write(code, row):
                (repo / f'data/{code}.json').write_text(json.dumps(
                    {'country_code': code, 'people': {'shared': row}}))

            write('ee', person)
            write('lv', dict(person, birth_date_source='https://example.org/b'))
            validate(repo)
            for change in ({'birth_date': '1851'}, {'birth_date_qualifier': 'approximate'},
                           {'death_date': '1930'}, {'death_date_qualifier': 'probable'}):
                write('lv', {**person, **change})
                with self.assertRaisesRegex(ValueError, 'inconsistent life dates'):
                    validate(repo)

    def test_former_name_periods(self):
        first = {'name': 'A', 'start_date': '2000-01-01', 'end_date': '2005-01-01'}
        second = {'name': 'B', 'start_date': '2005-01-01', 'end_date': '2010-01-01'}
        party = {'registered_on': '2000-01-01', 'former_names': [first, second]}
        data = {'parties': {'lv:reg:A': party}, 'retrieved_on': '2021-01-01'}
        check_party_history(data)
        for start in ('2004-01-01', '2010-01-01'):
            second['start_date'] = start
            with self.assertRaisesRegex(ValueError, 'former name dates'):
                check_party_history(data)

    def test_party_history(self):
        source = 'https://example.org/card'
        link = {'party_id': 'lv:reg:B', 'kind': 'absorption', 'source': source, 'effective_on': '2020-02-01'}
        old = {'registered_on': '2000-01-01', 'deregistered_on': '2020-02-02', 'merged_into': link}
        successor = {'registered_on': '2010-01-01'}
        data = {'parties': {'lv:reg:A': old, 'lv:reg:B': successor}, 'retrieved_on': '2021-01-01', 'sources': [source]}
        check_party_history(data)
        for change in [dict(party_id='lv:reg:A'), dict(party_id='lv:reg:C'), dict(source='https://example.org/other'),
                       dict(effective_on='2009-01-01'), dict(effective_on='2020-02-03')]:
            old['merged_into'] = {**link, **change}
            with self.subTest(change=change), self.assertRaises(ValueError):
                check_party_history(data)
        old['merged_into'] = link
        del link['effective_on']
        with self.assertRaisesRegex(ValueError, 'missing merger date'):
            check_party_history(data)
        old['flags'] = [{'field': 'merged_into'}]
        check_party_history(data)
        successor['merged_into'] = dict(link, party_id='lv:reg:A')
        with self.assertRaisesRegex(ValueError, 'successor chain'):
            check_party_history(data)

    def test_country_and_date_consistency(self):
        with TemporaryDirectory() as directory:
            repo = Path(directory)
            (repo / 'terms.schema.json').write_text('{}')
            (repo / 'data').mkdir()
            path = repo / 'data' / 'lv.json'
            data = {'country_code': 'lv', 'terms': {'lv:parliament:1': {'start_date': '2020-01-01'}}}
            path.write_text(json.dumps(data))
            validate(repo)
            for invalid in [dict(data, country_code='ee'),
                            dict(data, terms={'ee:parliament:1': {}}),
                            dict(data, terms={'lv:parliament:1': {'start_date': '2020-01-01', 'end_date': '2019-01-01'}})]:
                path.write_text(json.dumps(invalid))
                with self.assertRaises(ValueError):
                    validate(repo)
            record = data['terms']['lv:parliament:1']
            flag = {'checked_on': '2020-01-02', 'comment': 'Two dates reported.',
                    'field': 'start_date', 'source': 'https://example.org/dates'}
            record['flags'] = [flag]
            path.write_text(json.dumps(data))
            validate(repo)
            for invalid in [dict(flag, field='election_date'), dict(flag, checked_on='9999-12-31')]:
                record['flags'] = [invalid]
                path.write_text(json.dumps(data))
                with self.assertRaises(ValueError):
                    validate(repo)
            path.write_text('{"country_code":"ee", "country_code":"lv", "terms":{}}')
            with self.assertRaisesRegex(ValueError, 'Duplicate'):
                validate(repo)

    def test_assembly_source_and_country(self):
        with TemporaryDirectory() as directory:
            repo = Path(directory)
            (repo / 'terms.schema.json').write_text('{}')
            (repo / 'data').mkdir()
            path = repo / 'data' / 'lv.json'
            row = {'source': 'https://example.org', 'start_date': '2020-01-01', 'end_date': '2020-12-01'}
            data = {'country_code': 'lv', 'terms': {}, 'sources': [row['source']]}
            data['assemblies'] = {'lv:assembly:example': row}
            path.write_text(json.dumps(data))
            validate(repo)
            data['assemblies'] = {'ee:assembly:example': row}
            path.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'wrong country prefix'):
                validate(repo)
            data['assemblies'] = {'lv:assembly:example': {**row, 'source': 'https://other.example'}}
            path.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, 'unlisted source'):
                validate(repo)
