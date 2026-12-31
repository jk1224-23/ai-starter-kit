import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("review_research", ROOT / "review_research.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ReviewPipelineTests(unittest.TestCase):
    def setUp(self):
        self.config = {"sources": [{"name": "Example", "url": "https://example.org/security"}]}
        self.time = "2026-12-31T18:00:00+00:00"
        self.url = self.config["sources"][0]["url"]

    def test_first_review_and_repeat(self):
        events, state = module.review_sources(self.config, {}, lambda url: b"first", self.time)
        self.assertEqual(events[0]["status"], "new")
        self.assertEqual(events[0]["review_status"], "needs-human-review")
        repeated, state2 = module.review_sources(self.config, state, lambda url: b"first", self.time)
        self.assertEqual(repeated[0]["status"], "unchanged")
        self.assertEqual(repeated[0]["review_status"], "none")
        self.assertEqual(state, state2)

    def test_changed_source_requires_review(self):
        _, state = module.review_sources(self.config, {}, lambda url: b"first", self.time)
        events, _ = module.review_sources(self.config, state, lambda url: b"second", self.time)
        self.assertEqual(events[0]["status"], "changed")
        self.assertEqual(events[0]["review_status"], "needs-human-review")

    def test_fetch_error_does_not_erase_previous_fingerprint(self):
        _, state = module.review_sources(self.config, {}, lambda url: b"first", self.time)

        def fail(url):
            raise TimeoutError("offline")

        events, updated = module.review_sources(self.config, state, fail, self.time)
        self.assertEqual(events[0]["status"], "fetch-error")
        self.assertEqual(events[0]["review_status"], "none")
        self.assertEqual(updated, state)


if __name__ == "__main__":
    unittest.main()
