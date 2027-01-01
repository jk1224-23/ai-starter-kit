"""Synthetic deny-by-default healthcare delegation reference; no real PHI."""
from dataclasses import dataclass, field
from datetime import datetime
import hashlib
from threading import Lock
import json

class Denied(PermissionError):
    pass

@dataclass(frozen=True)
class Delegation:
    principal: str
    patient: str
    scopes: frozenset[str]
    expires: datetime
    revoked: bool = False

@dataclass(frozen=True)
class Approval:
    id: str
    principal: str
    patient: str
    tool: str
    payload_hash: str
    expires: datetime

def payload_hash(payload):
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(',', ':')).encode()).hexdigest()

@dataclass
class Engine:
    used: set[str] = field(default_factory=set)
    cases: dict = field(default_factory=dict)
    audit: list = field(default_factory=list)

    lock: Lock = field(default_factory=Lock, repr=False, compare=False)

    def execute(self, tool, delegation, patient, now, payload=None, approval=None):
        with self.lock:
            return self._execute(tool, delegation, patient, now, payload, approval)

    def _execute(self, tool, delegation, patient, now, payload, approval):
        outcome = 'denied'
        try:
            if now.tzinfo is None or delegation.expires.tzinfo is None:
                raise Denied('timezone required')
            if (not patient or not delegation.principal.strip() or delegation.revoked or now >= delegation.expires
                    or delegation.patient != patient):
                raise Denied('delegation invalid')
            if tool == 'claims.read.v1':
                if 'claims:read' not in delegation.scopes:
                    raise Denied('read scope missing')
                outcome = 'allowed'
                return {'patient': patient, 'claims': [], 'synthetic': True}
            if tool == 'case.create.v1':
                if 'case:create' not in delegation.scopes or not isinstance(payload, dict) or set(payload) != {'summary'} or not isinstance(payload['summary'], str) or not payload['summary'].strip():
                    raise Denied('write scope or payload invalid')
                if (approval is None or not approval.id or approval.id in self.used
                    or approval.principal != delegation.principal or approval.patient != patient
                    or approval.tool != tool or approval.expires.tzinfo is None
                    or now >= approval.expires or approval.payload_hash != payload_hash(payload)):
                    raise Denied('approval invalid')
                if (patient, payload['summary']) in self.cases.values():
                    raise Denied('duplicate synthetic case')
                self.used.add(approval.id)
                case_id = 'case-' + approval.id
                self.cases[case_id] = (patient, payload['summary'])
                outcome = 'allowed'
                return {'case_id': case_id, 'synthetic': True}
            raise Denied('tool not allowlisted')
        finally:
            self.audit.append({'principal': delegation.principal, 'patient': patient,
                               'tool': tool, 'outcome': outcome, 'version': 'demo-1', 'at': now.isoformat()})
