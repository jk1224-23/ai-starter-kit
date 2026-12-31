import json
import tempfile
import unittest
from pathlib import Path
from build import render, ROOT
from collect import collect, entries
from demo import walkthrough
from workflow_status import read_status

# Offline editorial summary, based on Microsoft's 30 December 2026 publication.
URL = 'https://www.microsoft.com/en-us/security/blog/2026/12/30/turning-threat-intelligence-into-action-strengthening-defenses-against-emerging-ai-powered-attacks/'
SUMMARY = 'Review application identity and trim unnecessary integration permissions.'


class Acceptance(unittest.TestCase):
    def test_catalog_and_outputs(self):
        data = json.loads((ROOT/'catalog.json').read_text())
        self.assertEqual([p['id'] for p in data],[f'PS-0{i}' for i in range(1,9)])
        self.assertIn('content',data[3]['title'].lower())
        for item in data:
            self.assertTrue(item['implementation_steps'] and item['validation_scenarios'] and item['sources'])
            for source in item['sources']:
                self.assertTrue(source['url'].startswith('https://'))
        for name,body in render().items():
            self.assertEqual((ROOT/name).read_text(), body)

    def test_full_feed_content(self):
        rss = b"""<rss xmlns:content="http://purl.org/rss/1.0/modules/content/"><channel>
        <item><title>Update</title><link>https://example.org/post</link>
        <description>Read more</description><content:encoded>Application identity</content:encoded>
        </item></channel></rss>"""
        self.assertIn('Application identity', next(entries({},rss))['html'])

    def test_healthcare(self):
        self.assertEqual(len(walkthrough()),6)

    def test_review_cycle(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for file in ('catalog.json','decisions.json'):
                (root/file).write_bytes((ROOT/file).read_bytes())
            (root/'research_sources.json').write_text(json.dumps({'sources':[{'url':'https://example.org','name':'Fixture'}]}))
            def feed(description):
                return ('<rss><channel>'+''.join(
                    f'<item><title>{title}</title><pubDate>2026-12-30</pubDate><link>{url}</link><description>{body}</description></item>'
                    for title,url,body in [('Microsoft security',URL,description),('Repeat',URL+'?utm_source=test',description),('Travel','https://example.org/travel','Beach holidays')])+'</channel></rss>').encode()
            first = collect(root,lambda _:feed(SUMMARY))
            self.assertEqual(len(first['events']),2)
            event = first['events'][0]
            self.assertEqual(event['ids'],['PS-01'])
            self.assertEqual(event['published'],'2026-12-30')
            self.assertEqual(first['events'][1]['review_status'],'unmapped')
            self.assertEqual(len(first['pending']),1)
            self.assertEqual(collect(root,lambda _:feed(SUMMARY))['events'][0]['status'],'unchanged')
            (root/'decisions.json').write_text(json.dumps([dict(url=event['url'],fingerprint=event['fingerprint'],decision='KEEP',reviewer='fixture',date='2026-12-31',reason='covered',evidence='scope test')]))
            self.assertFalse(collect(root,lambda _:feed(SUMMARY))['pending'])
            changed=collect(root,lambda _:feed('Synthetic prompt injection'))
            self.assertEqual(changed['events'][0]['status'],'changed')
            self.assertEqual(changed['events'][0]['ids'],['PS-04'])
            self.assertEqual(changed['events'][0]['publication_status'],'not-published')
            old=(root/'research_state.json').read_bytes()
            self.assertTrue(collect(root,lambda _:b'invalid')['errors'])
            self.assertEqual(old,(root/'research_state.json').read_bytes())
            self.assertEqual(read_status(root/'workflow_status.json')['tasks']['collection']['status'],'failed')
