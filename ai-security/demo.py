"""Offline walkthrough with trusted synthetic identity and approval fixtures."""
from datetime import datetime, timedelta, timezone
from healthcare_policy import Engine, Delegation, Approval, Denied, payload_hash


def walkthrough():
    now = datetime.now(timezone.utc)
    end = now + timedelta(minutes=5)
    user = Delegation('coordinator', 'A', frozenset({'claims:read', 'case:create'}), end)
    engine = Engine()
    data = {'summary': 'Synthetic follow-up'}
    write = 'case.create.v1'
    grant = Approval('demo', user.principal, 'A', write, payload_hash(data), end)
    for tool, patient, body, approval in [
        ('claims.read.v1','A',None,None), ('claims.read.v1','B',None,None),
        (write,'A',data,None), (write,'A',{'summary':'Changed'},grant),
        (write,'A',data,grant), (write,'A',data,grant)
    ]:
        try:
            engine.execute(tool,user,patient,now,body,approval)
        except Denied:
            pass
    if [r['outcome'] for r in engine.audit] != ['allowed','denied','denied','denied','allowed','denied'] or len(engine.cases)!=1:
        raise RuntimeError('Unexpected authorization result')
    return engine.audit


if __name__ == '__main__':
    for row in walkthrough():
        print(row)
