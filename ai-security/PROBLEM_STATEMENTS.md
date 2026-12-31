# AI Security — Eight Problem Statements (MVP draft)

These eight working categories require validation against source publications before being represented as standards mappings. Each entry follows risk → impact → controls → evidence.

| ID | Problem statement | Business impact | Minimum controls | Validation evidence |
|---|---|---|---|---|
| PS-01 | Agent acts beyond a user's delegated authority | Unauthorized access or transaction | Scoped short-lived credentials; per-resource authorization; consent, revocation and approval for high-impact writes | Denied out-of-scope and revoked-token tests; audit logs |
| PS-02 | Untrusted content redirects an agent's instructions | Data leakage or unsafe actions | Trust-boundary separation; tool allowlists; content provenance; output review | Prompt-injection negative tests |
| PS-03 | Agent tools expose excessive permissions | Lateral movement and privilege escalation | Least privilege; deny-by-default; server-side policy checks | Tool permission matrix and denied-call tests |
| PS-04 | Sensitive data leaks through retrieval, prompts or outputs | Privacy and contractual exposure | Data classification; redaction; tenant isolation; retention limits | Cross-tenant and exfiltration tests |
| PS-05 | External tools, packages or knowledge sources are compromised | Supply-chain compromise | Dependency pinning; provenance; sandboxing; egress controls | SBOM and adversarial connector tests |
| PS-06 | Multi-step agent execution bypasses human oversight | Irreversible or unapproved actions | Risk-tiered approvals; transaction boundaries; idempotency; rollback | Approval replay and duplicate-write tests |
| PS-07 | AI behavior cannot be reconstructed or evaluated | Failed incident response and governance | Structured traces; versioned policies; evaluation sets; tamper-resistant logs | Trace replay and audit completeness |
| PS-08 | Threat guidance becomes stale as capabilities evolve | Unmitigated emerging threats | Twice-weekly evidence review; mapping; human approval; regression tests | Dated source register, change log, tested proposals |

## PS-01 healthcare delegated-access reference

**Scenario:** A healthcare assistant reads a patient's authorized records and may draft a care-coordination case, but must not access another patient's records or submit a write without explicit approval.

**Trust boundaries:** user → identity provider → policy enforcement → agent → restricted read tool / approved transactional tool → audit log.

**Enforcement checklist:** authenticate the delegating user; verify delegated scope, patient/resource identity, expiration and revocation on each tool call; bind write approval to exact action and payload; log purpose, principal, scope, outcome and policy version; minimize PHI in prompts and logs.

**Abuse tests:** missing scope, wrong patient, revoked token, expired token, replayed approval, injected retrieval instruction, and duplicate write all fail closed. Authorized read and separately approved write succeed.

**Status:** This is a design specification, not a verified production implementation.

## Research governance

Source review should cover OWASP, NIST, Microsoft, relevant consulting research and peer-reviewed publications. A finding must have a source URL, date, affected PS IDs, reviewer decision and test evidence before its guidance is published. Do not silently overwrite approved guidance.
