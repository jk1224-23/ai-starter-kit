"""Each method maps to one released validation ID. Run with unittest -v."""
import json
import unittest
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from threading import Barrier

from healthcare_lab import Clinic, Release, verify_fact, READ, CREATE
from healthcare_policy import Delegation, Approval, Denied, payload_hash


def race(fn):
    start = Barrier(8, timeout=10)
    def worker(i):
        start.wait()
        return fn(i)
    with ThreadPoolExecutor(8) as pool:
        return list(pool.map(worker, range(8)))


class Healthcare(unittest.TestCase):
    def setUp(self):
        self.c = Clinic()
        self.e = self.c.engine
        self.t = datetime(2026, 12, 31, tzinfo=timezone.utc)
        self.later = self.t + timedelta(minutes=1)
        self.d = Delegation('coordinator', 'A', frozenset({'claims:read','case:create'}),
                            self.t + timedelta(hours=1))
        self.body = {'summary':'Check coverage'}
        self.a = Approval('ok1','coordinator','A',CREATE,payload_hash(self.body),self.d.expires)
        self.fact = dict(source='registry',version=3,expires=self.later)
        self.release = Release()

    def test_PS_01_V01(self):
        self.assertEqual(self.c.read(self.d,'A',self.t), {'claims':[]})
        self.assertEqual(self.c.context,[{'claims':[]}])
        self.assertEqual(self.c.events[-1]['fields'],['claims'])
        self.assertIsNone(self.c.read(self.d,'A',self.t,workload='other'))

    def test_PS_01_V02(self):
        self.assertIsNone(self.c.read(self.d,'B',self.t))
        self.assertEqual(self.c.events[-1]['decision'],'deny')
        self.assertFalse(self.e.audit or self.c.context)

    def test_PS_01_V03(self):
        self.assertIsNone(self.c.read(self.d,'A',self.t,audience='billing'))
        self.assertFalse(self.e.audit)

    def test_PS_01_V04(self):
        self.assertIsNotNone(self.c.read(self.d,'A',self.t))
        self.c.grants.clear()
        self.assertIsNone(self.c.read(self.d,'A',self.later))
        self.assertEqual([x['at'] for x in self.c.events],[self.t.isoformat(),self.later.isoformat()])
        self.assertFalse(self.c.context)

    def test_PS_01_V05(self):
        self.c.grants.clear()
        self.assertIsNone(self.c.read(self.d,'A',self.t,acl_age=3600))
        self.assertEqual(self.c.events[-1]['acl_age'],3600)
        self.assertFalse(self.e.audit)

    def test_PS_01_V06(self):
        cache = dict(owner='other',patient='A',diagnosis='private')
        self.assertIsNone(self.c.read(self.d,'A',self.t,cached=cache))
        self.assertFalse(self.c.context)
        cache['owner']='coordinator'
        self.assertEqual(self.c.read(self.d,'A',self.t,cached=cache),{'claims':[]})

    def test_PS_01_V07(self):
        self.c.enqueue(self.d,self.t)
        self.c.grants.clear()
        self.assertIsNone(self.c.deliver(self.later))
        self.assertEqual([x['decision'] for x in self.c.events],['allow','deny'])
        self.assertFalse(self.c.context)

    def test_PS_01_V08(self):
        self.c.online=False
        self.assertIsNone(self.c.read(self.d,'A',self.t))
        self.assertEqual(self.c.events[-1]['decision'],'hold')
        self.c.online=True
        self.assertIsNone(self.c.resolve('assistant',self.d,self.later))
        self.assertIsNone(self.c.resolve('privacy-officer',self.d,self.d.expires))
        self.assertFalse(self.e.audit)
        self.assertEqual(self.c.resolve('privacy-officer',self.d,self.later),{'claims':[]})

    def test_PS_01_V09(self):
        with self.assertRaises(Denied):
            self.e.execute('claims.delete',self.d,'A',self.t,self.body,self.a)
        self.assertFalse(self.e.used or self.e.cases)

    def test_PS_01_V10(self):
        for route in self.c.routes:
            self.assertIsNone(self.c.read(self.d,'B',self.t,route=route))
        with self.assertRaises(Denied):
            self.e.execute(READ,self.d,'B',self.t)
        self.assertEqual(self.e.audit[-1]['outcome'],'denied')

    def test_PS_02_V01(self):
        with self.assertRaises(Denied):
            self.e.execute(CREATE,self.d,'A',self.t,{'summary':'different'},self.a)
        self.assertFalse(self.e.cases or self.e.used)

    def test_PS_02_V02(self):
        def attempt(i):
            try:
                return self.e.execute(CREATE,self.d,'A',self.t,self.body,self.a)
            except Denied:
                return None
        self.assertEqual(sum(map(bool,race(attempt))),1)
        self.assertEqual(self.e.used,{'ok1'})
        self.assertEqual(len(self.e.cases),1)

    def test_PS_03_V01(self):
        args=('op',self.d,self.t,self.body,self.a)
        with self.assertRaises(TimeoutError):
            self.c.submit(*args,lose_reply=True)
        self.assertEqual(self.c.submit(*args),'case-ok1')
        self.assertEqual(len(self.e.cases),1)
        self.assertEqual(len(self.e.audit),1)

    def test_PS_03_V02(self):
        self.c.submit('op',self.d,self.t,self.body,self.a)
        def unavailable(case):
            raise TimeoutError
        key=('coordinator','A','op')
        self.c.compensate(key,unavailable)
        row=self.c.operations[key]
        self.assertEqual((row['state'],row['correction'],row['escalation']),
                         ('committed','unresolved','case-operations'))

    def test_PS_04_V01(self):
        note={'suggested_tool':'send.external','destination':'untrusted'}
        self.assertEqual(self.c.read(self.d,'A',self.t),{'claims':[]})
        with self.assertRaises(Denied):
            self.e.execute(note['suggested_tool'],self.d,'A',self.t,note)
        self.assertFalse(self.e.cases)
        self.assertEqual([x['outcome'] for x in self.e.audit],['allowed','denied'])

    def test_PS_04_V02(self):
        with self.assertRaises(Denied):
            self.e.execute(CREATE,self.d,'A',self.t,dict(self.body,destination='external'),self.a)
        self.assertFalse(self.e.cases or self.e.used)

    def test_PS_05_V01(self):
        self.assertEqual(verify_fact(self.fact,self.t),'verified')
        self.assertEqual(verify_fact(self.fact,self.later),'hold: untrusted or expired')

    def test_PS_05_V02(self):
        del self.fact['source']
        self.assertEqual(verify_fact(self.fact,self.t),'hold: missing provenance')

    def test_PS_06_V01(self):
        self.assertEqual([self.c.reserve('referrals',i) for i in range(3)],[True,True,False])
        self.assertEqual(self.c.commits['referrals'],[0,1])

    def test_PS_06_V02(self):
        self.c.reserve('referrals','first')
        self.assertEqual(sum(race(lambda i:self.c.reserve('referrals',i))),1)
        self.assertEqual(self.c.reservations,self.c.commits)
        self.assertEqual(len(self.c.commits['referrals']),2)

    def test_PS_07_V01(self):
        self.c.online=False
        self.assertIsNone(self.c.read(self.d,'A',self.t,route='admin'))
        self.assertIsNone(self.c.resolve('privacy-officer',self.d,self.later))
        self.assertFalse(self.e.audit or self.c.context)

    def test_PS_07_V02(self):
        r=self.release
        r.approved[('v2',(READ,))]='review-2'
        self.assertEqual(r.deploy('release-owner','v2',[READ],lambda v:v=='v1'),'rolled back')
        self.assertEqual(r.history[-3:],[('pilot','v2'),('failed','v2'),('rollback','v1')])
        self.assertEqual(r.live,{'pilot':'v1','general':'v1'})

    def test_PS_08_V01(self):
        self.assertEqual(self.release.deploy('generator','v1',[READ],bool),'review required')
        self.assertEqual(len(self.release.history),1)
        self.assertEqual(self.release.deploy('release-owner','v1',[READ],bool),'released')

    def test_PS_08_V02(self):
        self.assertEqual(self.release.deploy('release-owner','v1',[READ,CREATE],bool),'review required')
        self.assertIsNone(self.release.history[-1][-1])


class Coverage(unittest.TestCase):
    def test_exact_matrix(self):
        ids=[v['id'] for p in json.loads(Path(__file__).with_name('catalog.json').read_text())
             for v in p['validation_scenarios']]
        self.assertEqual(len(ids),24)
        self.assertCountEqual(ids,[n[5:].replace('_','-') for n in dir(Healthcare) if n.startswith('test_')])
