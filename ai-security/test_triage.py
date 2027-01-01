import json
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from collect import collect

URL='https://example.org/1'


class Triage(unittest.TestCase):
    def setUp(self):
        directory=TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root=Path(directory.name)
        (self.root/'research_sources.json').write_text(json.dumps(
            {'sources':[dict(name='fixture',url=URL)]}))
        (self.root/'catalog.json').write_bytes(Path(__file__).with_name('catalog.json').read_bytes())
        self.decisions=self.root/'decisions.json'
        self.decisions.write_text('[]')

    def feed(self,text):
        return collect(self.root,lambda u:(
            f'<rss><channel><item><title>Study</title><link>{URL}</link>'
            f'<description><p>{text}</p></description></item></channel></rss>').encode())

    def decide(self,row,decision,**kwargs):
        self.decisions.write_text(json.dumps([dict(url=URL,decision=decision,
            reviewer='fixture',date='2026-12-31',evidence='test',reason='test',
            fingerprint=row['fingerprint'],**kwargs)]))

    def test_hold_survives_loss_of_keywords(self):
        first=self.feed('approval')['pending'][URL]
        self.decide(first,'HOLD')
        self.assertEqual(self.feed('approval')['pending'][URL]['review_status'],'held')
        result=self.feed('new terminology')
        self.assertEqual(result['pending'][URL]['review_status'],'unmapped')
        self.assertEqual(result['history'][URL][0]['review_status'],'held')
        self.decide(first,'KEEP')
        self.assertIn(URL,self.feed('new terminology')['pending'])

    def test_unmapped_persists_then_promotes(self):
        self.assertIn(URL,self.feed('novel issue')['triage'])
        self.assertIn(URL,self.feed('novel issue')['triage'])
        result=self.feed('provenance is missing')
        self.assertFalse(result['triage'])
        proposal=result['pending'][URL]['proposals'][0]
        self.assertEqual(proposal['scenario'],'PS-05-V02')
        self.assertIn('provenance is missing',proposal['excerpt'])
        self.assertTrue(proposal['observe'])
        self.assertEqual(proposal['fingerprint'],result['events'][0]['fingerprint'])

    def test_evidence_gate(self):
        first=self.feed('authorization')['pending'][URL]
        self.decide(first,'EVOLVE')
        with self.assertRaises(ValueError):
            self.feed('authorization')
        self.decide(first,'EVOLVE',change='check audience',expected_observation='deny',
                    test_result='PS-01-V03 passed')
        self.assertFalse(self.feed('authorization')['pending'])
        self.assertIn(URL,self.feed('authorization revised')['pending'])

    def test_legacy_cache_reclassifies(self):
        self.feed('novel issue')
        path=self.root/'research_state.json'
        state=json.loads(path.read_text())
        state.pop('triage')
        path.write_text(json.dumps(state))
        self.assertIn(URL,self.feed('novel issue')['triage'])

    def test_aged_out_legacy_proposal_stays_visible(self):
        self.feed('approval')
        path=self.root/'research_state.json'
        state=json.loads(path.read_text())
        state['pending'][URL]['proposals']=[{'candidate':'legacy'}]
        path.write_text(json.dumps(state))
        result=collect(self.root,lambda u:b'<rss><item><title>Notice</title><link>https://example.org/2</link></item></rss>')
        self.assertEqual(result['pending'][URL]['review_status'],'verify-source')
        self.assertFalse(result['pending'][URL]['proposals'])
        self.assertEqual(result['history'][URL][0]['proposals'][0]['candidate'],'legacy')

    def test_journal_review_has_specific_case(self):
        from proposals import REVIEWS
        for url,(key,phrase,index,action) in REVIEWS.items():
            result=collect(self.root,lambda u:(
                f'<rss><item><title>{phrase}</title><link>{url}</link></item></rss>').encode())
            row=result['pending'][url]['proposals'][0]
            self.assertEqual(row['candidate'],action)
            self.assertEqual(row['scenario'],f'{key}-V{index:02}')
