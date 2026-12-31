import unittest
from research_figures import totals


class Figures(unittest.TestCase):
    def test_counts_include_held_items_without_proposals(self):
        report = dict(coverage=[dict(status='live')], errors=[], events=[{}, {}],
                      pending={'held': {}, 'mapped': {'proposals': [{}, {}, {}]}})
        self.assertEqual(totals(report), (1, 2, 3, 2))

    def test_failed_or_partial_review_has_no_figures(self):
        for coverage, errors in [([], []), ([dict(status='live')], ['timeout']),
                                 ([dict(status='unavailable')], [])]:
            with self.assertRaises(ValueError):
                totals(dict(coverage=coverage, errors=errors))
