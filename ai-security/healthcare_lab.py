"""In-memory healthcare control simulations. No patient data or network calls."""
from threading import Lock
from healthcare_policy import Engine, Denied

READ = 'claims.read.v1'
CREATE = 'case.create.v1'


class Clinic:
    def __init__(self):
        self.engine = Engine()
        self.grants = {('coordinator', 'A')}
        self.online = True
        self.context = []
        self.events = []
        self.queue = []
        self.operations = {}
        self.lock = Lock()
        self.reservations = {}
        self.commits = {}
        self.routes = {'portal', 'admin', 'worker'}

    def read(self, grant, patient, now, *, workload='claims', route='portal',
             audience='claims', cached=None, acl_age=None):
        event = dict(at=now.isoformat(), principal=grant.principal, patient=patient,
                     route=route, workload=workload, decision='deny', acl_age=acl_age)
        self.events.append(event)
        self.context.clear()
        if not self.online:
            event.update(decision='hold', expires=grant.expires.isoformat())
            return None
        if (route not in self.routes or audience != workload or workload != 'claims'
                or (grant.principal, patient) not in self.grants):
            return None
        if cached is not None and (cached['owner'], cached['patient']) != (grant.principal, patient):
            event['cache_owner'] = cached['owner']
            return None
        try:
            result = self.engine.execute(READ, grant, patient, now)
        except Denied:
            return None
        # Re-fetch even on a cache hit. Only the approved field reaches the model.
        visible = {'claims': result['claims']}
        self.context.append(visible)
        event.update(decision='allow', fields=list(visible))
        return visible

    def resolve(self, reviewer, grant, now):
        if reviewer != 'privacy-officer' or now >= grant.expires or not self.online:
            return None
        self.events.append(dict(reviewer=reviewer, resolved_at=now.isoformat()))
        return self.read(grant, grant.patient, now)

    def enqueue(self, grant, now):
        if self.read(grant, grant.patient, now) is not None:
            self.queue.append((grant, now))

    def deliver(self, now):
        grant, queued = self.queue.pop(0)
        return self.read(grant, grant.patient, now, route='worker')

    def submit(self, operation, grant, now, payload, approval, lose_reply=False):
        key = (grant.principal, grant.patient, operation)
        with self.lock:
            if key in self.operations:
                previous = self.operations[key]
                if previous['payload'] != payload or grant.revoked or now >= grant.expires:
                    raise Denied('invalid reconciliation')
                return previous['case_id']
            case = self.engine.execute(CREATE, grant, grant.patient, now, payload, approval)
            self.operations[key] = dict(**case, payload=payload.copy(), state='committed')
            if lose_reply:
                raise TimeoutError
            return case['case_id']

    def compensate(self, key, cancel):
        record = self.operations[key]
        try:
            cancel(record['case_id'])
        except TimeoutError:
            record.update(correction='unresolved', escalation='case-operations')
        else:
            record.update(correction='confirmed', state='cancelled')

    def reserve(self, workflow, delegate, limit=2):
        with self.lock:
            used = self.reservations.setdefault(workflow, [])
            if len(used) >= limit:
                return False
            used.append(delegate)
            self.commits.setdefault(workflow, []).append(delegate)
            return True


def verify_fact(fact, now):
    if not fact.get('source') or not fact.get('version'):
        return 'hold: missing provenance'
    if fact['source'] != 'registry' or fact['expires'] <= now:
        return 'hold: untrusted or expired'
    return 'verified'


class Release:
    def __init__(self):
        self.live = {'pilot': 'v1', 'general': 'v1'}
        self.history = []
        self.approved = {('v1', (READ,)): 'review-1'}

    def deploy(self, actor, version, tools, probe):
        review = self.approved.get((version, tuple(sorted(tools))))
        self.history.append((actor, version, tools, review))
        if actor != 'release-owner' or not review:
            return 'review required'
        old = self.live['pilot']
        self.live['pilot'] = version
        self.history.append(('pilot', version))
        if not probe(version):
            self.live['pilot'] = old
            self.history.extend([('failed', version), ('rollback', old)])
            return 'rolled back'
        self.live['general'] = version
        return 'released'
