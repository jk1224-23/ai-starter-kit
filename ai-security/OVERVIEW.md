# AI Security — Landing Overview

Start from a real business risk, not a list of tools. Select one of the eight security problem statements, implement mitigations, and validate evidence. A twice-weekly review feeds newly approved research back into the guide.

```mermaid
flowchart LR
 U[Describe AI use case] --> P[Choose one of 8 problem statements]
 P --> R[Understand risk and impact]
 R --> C[Select controls and templates]
 C --> T[Test security boundaries]
 T --> A{Evidence accepted?}
 A -->|No| C
 A -->|Yes| V[Version approved guidance]
 S[Twice-weekly research sources] --> D[Detect changes and duplicates]
 D --> M[Map findings to problems]
 M --> H[Human review and regression tests]
 H -->|Approved| V
 V --> P
```

**First worked example:** Healthcare user-delegated access, including per-patient authorization, least-privilege scopes, revocation, and approval for high-impact writes.

**Getting started:** [How to Use](HOW_TO_USE.md) · [Eight Problem Statements](PROBLEM_STATEMENTS.md).

**Update-cycle limitation:** A source-content hash change is a review signal, not proof that new security guidance has been published. Findings require source verification and human approval before release.
