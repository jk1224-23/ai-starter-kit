# AI Security Field Guide — How to Use

## Start here
1. Describe the AI use case, data involved, agent permissions, and trust boundaries.
2. Select the most relevant security problem statement from the eight-problem catalog (catalog under development).
3. Review the risk, business impact, controls, and implementation checklist.
4. Use the healthcare user-delegated-access scenario as the detailed reference example.
5. Validate controls with positive, negative, and abuse-case tests before approving changes.
6. Review research updates and approve evidence-backed revisions before publishing.

## Guide workflow
```mermaid
flowchart TD
 A[Describe AI use case] --> B[Select security problem statement]
 B --> C[Review risks and controls]
 C --> D[Implement mitigation]
 D --> E[Test and collect evidence]
 E --> F{Review approved?}
 F -->|No| C
 F -->|Yes| G[Version approved guidance]
 H[Twice-weekly research review] --> I[Deduplicate and check sources]
 I --> J[Map findings to eight statements]
 J --> K[Propose and test revisions]
 K --> F
 G --> B
```

## Healthcare example: user-delegated access
Document user identity, explicit consent, authorized scope, token lifetime, resource-level checks, audit trail, revocation, and human approval for high-impact actions. Include tests for expired delegation, cross-user access, missing scope, prompt injection, and replay. This is a checklist, not yet a completed reference implementation.

## Twice-weekly evidence review — MVP acceptance criteria
- Run a source review at least twice per week covering OWASP, NIST, Microsoft, major consultancies, and relevant peer-reviewed research.
- Capture source URL, title, publication date, retrieval date, affected problem statements, confidence, and reviewer decision.
- Deduplicate findings; reject irrelevant or unsupported claims.
- Propose changes as reviewable diffs; do not automatically publish.
- Test a new risk, an updated mitigation, an irrelevant finding, a duplicate, and source traceability.
- Keep an auditable change history and require approval before merge or deployment.

**Implementation status:** This document defines the workflow; scheduled execution, eight complete problem statements, landing-page diagram, and end-to-end tests still require implementation and verification.
