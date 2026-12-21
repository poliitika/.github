import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from validate import validate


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
