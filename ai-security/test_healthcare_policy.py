import unittest
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from healthcare_policy import Engine, Delegation, Approval, Denied, payload_hash

class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 31, tzinfo=timezone.utc)
        self.d = Delegation('user1', 'patient1', frozenset({'claims:read', 'case:create'}), self.now + timedelta(hours=1))
        self.e = Engine()
        self.payload = {'summary': 'synthetic example'}
        self.a = Approval('approval1', 'user1', 'patient1', 'case.create.v1', payload_hash(self.payload), self.now + timedelta(minutes=5))

    def test_authorized_read(self):
        self.assertTrue(self.e.execute('claims.read.v1', self.d, 'patient1', self.now)['synthetic'])

    def test_wrong_patient(self):
        with self.assertRaises(Denied): self.e.execute('claims.read.v1', self.d, 'patient2', self.now)

    def test_revoked(self):
        with self.assertRaises(Denied): self.e.execute('claims.read.v1', replace(self.d, revoked=True), 'patient1', self.now)

    def test_expired(self):
        with self.assertRaises(Denied): self.e.execute('claims.read.v1', self.d, 'patient1', self.d.expires)

    def test_missing_scope(self):
        with self.assertRaises(Denied): self.e.execute('claims.read.v1', replace(self.d, scopes=frozenset()), 'patient1', self.now)

    def test_unlisted_tool(self):
        with self.assertRaises(Denied): self.e.execute('records.delete.v1', self.d, 'patient1', self.now)

    def test_write_requires_approval(self):
        with self.assertRaises(Denied): self.e.execute('case.create.v1', self.d, 'patient1', self.now, self.payload)

    def test_approved_write(self):
        self.assertEqual(self.e.execute('case.create.v1', self.d, 'patient1', self.now, self.payload, self.a)['case_id'], 'case-approval1')

    def test_replay_denied(self):
        self.e.execute('case.create.v1', self.d, 'patient1', self.now, self.payload, self.a)
        with self.assertRaises(Denied): self.e.execute('case.create.v1', self.d, 'patient1', self.now, self.payload, self.a)
        self.assertEqual(len(self.e.cases), 1)

    def test_payload_tampering_denied(self):
        with self.assertRaises(Denied): self.e.execute('case.create.v1', self.d, 'patient1', self.now, {'summary':'changed'}, self.a)

    def test_wrong_approval_principal(self):
        with self.assertRaises(Denied): self.e.execute('case.create.v1', self.d, 'patient1', self.now, self.payload, replace(self.a, principal='other'))

    def test_expired_approval(self):
        with self.assertRaises(Denied): self.e.execute('case.create.v1', self.d, 'patient1', self.now, self.payload, replace(self.a, expires=self.now))

    def test_denied_call_audited(self):
        with self.assertRaises(Denied): self.e.execute('claims.read.v1', self.d, 'patient2', self.now)
        self.assertEqual(self.e.audit[-1]['outcome'], 'denied')

if __name__ == '__main__': unittest.main()
