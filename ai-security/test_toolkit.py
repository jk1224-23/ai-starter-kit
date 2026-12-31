import csv
import json
import unittest
from base64 import b64decode
from html.parser import HTMLParser
from build import ROOT
from standards import MAP


class Downloads(HTMLParser):
    def __init__(self):
        super().__init__()
        self.files = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'a' and 'download' in a:
            self.files[a['download']] = b64decode(a['href'].split(',',1)[1],validate=True)


class Toolkit(unittest.TestCase):
    def test_downloads(self):
        parser = Downloads()
        parser.feed((ROOT/'index.html').read_text())
        self.assertEqual(set(parser.files),{'STANDARDS.md','architecture-review.md','control-register.csv'})
        for name,body in parser.files.items():
            self.assertEqual(body,(ROOT/name).read_bytes())

    def test_scope(self):
        risks = json.loads((ROOT/'catalog.json').read_text())
        self.assertEqual(set(MAP),{p['id'] for p in risks})
        with (ROOT/'control-register.csv').open(newline='') as f:
            rows=list(csv.DictReader(f))
        self.assertCountEqual([r['Scenario'] for r in rows],
                              [v['id'] for p in risks for v in p['validation_scenarios']])
        for r in rows:
            self.assertEqual(r['Result'],'Not assessed')
            self.assertEqual(r['NIST SP 800-53 Rev 5'],MAP[r['Problem']][0])

    def test_decision_integrity(self):
        ledger=json.loads((ROOT/'decisions.json').read_text())
        catalog=(ROOT/'catalog.json').read_text()
        for row in ledger:
            self.assertRegex(row['fingerprint'],r'^[a-f0-9]{64}$')
            if row['decision']=='EVOLVE':
                self.assertIn(row['change'],catalog)
                self.assertIn(row['url'],catalog)
