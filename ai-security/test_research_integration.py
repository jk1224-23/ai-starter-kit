import json
import tempfile
import unittest
from pathlib import Path
from research_integration import run_review, review_to_files
from workflow_status import read_status

class IntegrationTests(unittest.TestCase):
    def test_new_unchanged_changed_and_review_gate(self):
        a = [{'url':'https://example.org/article?utm_source=x','html':'<article>One</article>'}]
        events, state = run_review(a, checked_at='2026-12-31T00:00:00Z')
        self.assertEqual((events[0]['status'],events[0]['review_status']),('new','needs-human-review'))
        self.assertEqual(events[0]['publication_status'],'not-published')
        events2, _ = run_review(a, state)
        self.assertEqual(events2[0]['status'],'unchanged')
        a[0]['html']='<article>Two</article>'
        events3, _ = run_review(a,state)
        self.assertEqual(events3[0]['status'],'changed')
    def test_error_preserves_prior_and_status_is_readable(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            article=[{'url':'https://example.org/a','html':'Original'}]
            review_to_files(article,p/'state.json',p/'review.json',p/'status.json')
            old=json.loads((p/'state.json').read_text())
            review_to_files([{'url':'https://example.org/a','error':'timeout'}],p/'state.json',p/'review.json',p/'status.json')
            self.assertEqual(old,json.loads((p/'state.json').read_text()))
            self.assertEqual(read_status(p/'status.json')['tasks']['article_research_review']['status'],'failed')
            self.assertEqual(json.loads((p/'review.json').read_text())[0]['publication_status'],'not-published')
    def test_duplicate_tracking_urls_coalesce_in_state(self):
        articles=[{'url':'https://example.org/a?utm_medium=email','html':'A'}, {'url':'https://example.org/a','html':'A'}]
        _, state=run_review(articles)
        self.assertEqual(len(state),1)

if __name__=='__main__':unittest.main()
