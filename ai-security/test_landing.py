import html.parser
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent


class PageParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.labels = []
        self.controls = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'label':
            self.labels.append(attrs.get('for'))
        if tag in ('input', 'select'):
            self.controls.append(attrs.get('id'))


class LandingTests(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / 'index.html').read_text(encoding='utf-8')
        self.parser = PageParser()
        self.parser.feed(self.html)

    def test_all_controls_have_labels(self):
        self.assertTrue(set(self.parser.controls).issubset(set(self.parser.labels)))

    def test_live_output_targets_exist(self):
        for name in ('heading', 'impact', 'controls', 'validation', 'risk', 'show'):
            self.assertIn(name, self.parser.ids)

    def test_eight_risk_entries_and_no_remote_scripts(self):
        self.assertEqual(len(re.findall(r'<option value="[0-7]">', self.html)), 8)
        self.assertNotRegex(self.html, r'<script[^>]+src=')

    def test_reference_links_exist(self):
        for name in ('PROBLEM_STATEMENTS.md', 'HOW_TO_USE.md', 'OVERVIEW.md'):
            self.assertTrue((ROOT / name).is_file())


if __name__ == '__main__':
    unittest.main()
