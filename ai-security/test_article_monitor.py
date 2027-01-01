import unittest
from article_monitor import canonical_url, fingerprint, review_articles, serialize_state

class MonitorTests(unittest.TestCase):
    def test_tracking_removed(self):
        self.assertEqual(canonical_url('HTTPS://Example.org/a/?utm_source=x&b=2#fragment'), 'https://example.org/a?b=2')
    def test_invalid_url(self):
        with self.assertRaises(ValueError): canonical_url('file:///tmp/test')
    def test_cosmetic_html_ignored(self):
        self.assertEqual(fingerprint('<p>New  finding</p>'), fingerprint('<div>New finding</div>'))
    def test_script_ignored(self):
        self.assertEqual(fingerprint('<p>One</p><script>random()</script>'), fingerprint('<p>One</p>'))
    def test_new_then_unchanged_then_changed(self):
        a = [{'url':'https://example.org/a','html':'<p>Alpha</p>'}]
        events, state = review_articles(a)
        self.assertEqual(events[0]['status'], 'new')
        events, state = review_articles(a, state)
        self.assertEqual(events[0]['status'], 'unchanged')
        events, _ = review_articles([{'url':a[0]['url'],'html':'<p>Beta</p>'}], state)
        self.assertEqual(events[0]['status'], 'changed')
    def test_failure_preserves_previous(self):
        previous = {'https://example.org/a':'abc'}
        events, state = review_articles([{'url':'https://example.org/a','error':'timeout'}], previous)
        self.assertEqual(events[0]['status'], 'fetch_error')
        self.assertEqual(state, previous)
    def test_deterministic_state(self):
        self.assertEqual(serialize_state({'b':'2','a':'1'}), '{\n  "a": "1",\n  "b": "2"\n}\n')

if __name__ == '__main__': unittest.main()
