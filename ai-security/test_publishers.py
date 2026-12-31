import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError

from collect import collect
from review_research import fetch_page, ROOT


class PublisherTests(unittest.TestCase):
    url = 'https://example.org/report'

    @patch('review_research.sleep')
    @patch('urllib.request.urlopen')
    def test_retry_once(self, request, sleep):
        ok = MagicMock()
        ok.__enter__.return_value.read.return_value = b'recovered'
        request.side_effect = [HTTPError(self.url, 503, 'offline', {}, None), ok]
        self.assertEqual(fetch_page(self.url), b'recovered')
        self.assertEqual(request.call_count, 2)
        sleep.assert_called_once_with(2)

    @patch('urllib.request.urlopen')
    def test_respect_denial_and_retry_after(self, request):
        for code, headers in [(403, {}), (503, {'Retry-After':'60'})]:
            request.reset_mock()
            request.side_effect = HTTPError(self.url, code, 'offline', headers, None)
            with self.assertRaises(HTTPError):
                fetch_page(self.url)
            self.assertEqual(request.call_count, 1)

    def test_manual_reference_does_not_replace_live_evidence(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for file in ('catalog.json', 'decisions.json'):
                (root/file).write_bytes((ROOT/file).read_bytes())
            config = json.loads((ROOT/'research_sources.json').read_text())
            config['sources'] = [s for s in config['sources'] if 'manual_reference' in s]
            self.assertEqual(len(config['sources']), 3)
            (root/'research_sources.json').write_text(json.dumps(config))
            pages = {s['url']:(s['title'] + ' identity and provenance'*12).encode()
                     for s in config['sources']}
            first = collect(root, pages.__getitem__)
            self.assertFalse(first['errors'])
            state = (root/'research_state.json').read_bytes()
            failed = collect(root, lambda url: b'Blocked')
            self.assertEqual(len(failed['errors']), 3)
            self.assertTrue(all('manual_reference' in e for e in failed['errors']))
            self.assertFalse(failed['events'])
            self.assertEqual(state, (root/'research_state.json').read_bytes())
            self.assertEqual(failed['pending'], first['pending'])

    @patch('review_research.render_article')
    @patch('urllib.request.urlopen')
    def test_render_on_transient_failure_only(self, request, render):
        url = next(s['url'] for s in json.loads((ROOT/'research_sources.json').read_text())['sources']
                   if s['name']=='McKinsey playbook')
        for code, headers in [(403, {}), (503, {'Retry-After':'60'})]:
            request.side_effect = HTTPError(url, code, 'offline', headers, None)
            with self.assertRaises(HTTPError):
                fetch_page(url)
        render.assert_not_called()
        request.side_effect = TimeoutError()
        render.return_value = b'Error'
        with self.assertRaises(ValueError):
            fetch_page(url)
        render.return_value = b'Agentic security controls ' * 200
        self.assertEqual(fetch_page(url), render.return_value)
