import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent


class ResearchConfigurationTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / 'research_sources.json').read_text())

    def test_two_review_days(self):
        self.assertGreaterEqual(len(set(self.data['review_days'])), 2)

    def test_sources_have_unique_https_urls(self):
        urls = [source['url'] for source in self.data['sources']]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertTrue(all(url.startswith('https://') for url in urls))

    def test_eight_problem_ids_in_catalog(self):
        catalog = (ROOT / 'PROBLEM_STATEMENTS.md').read_text()
        for number in range(1, 9):
            self.assertIn(f'PS-{number:02d}', catalog)

    def test_usage_and_overview_diagrams(self):
        for name in ('HOW_TO_USE.md', 'OVERVIEW.md'):
            self.assertIn('```mermaid', (ROOT / name).read_text())


if __name__ == '__main__':
    unittest.main()
