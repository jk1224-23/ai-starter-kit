# Architecture decision record

Copy this file per workflow. Replace bracketed fields and adapt the diagram. Use synthetic identifiers and link to restricted evidence instead of pasting patient data, tokens or logs.

| Decision | Value |
|---|---|
| System and version | [name, commit, environment] |
| Request and business consequence | [who wants which outcome] |
| Risk IDs and boundaries | [PS IDs, tenant, region, data class] |
| Accountable owner and independent reviewer | [roles and names] |
| Review date and next trigger | [date, change or incident] |
| Decision | [outcome and date] |

## Request and trust boundaries

```mermaid
flowchart TD
  U[Requester] --> A[Agent proposes action]
  A --> P{Policy and resource check}
  P -->|Deny or unknown| H[Hold and audit]
  P -->|Read| T[Target rechecks scope]
  P -->|Write| B{Exact approval valid?}
  B -->|No| H
  B -->|Yes| T
  T --> R[Filter result for recipient]
  T --> L[Record actual effect]
  R --> U
```

| Boundary | Trusted inputs | Check and owner | Failure response | Evidence |
|---|---|---|---|---|
| Person to agent | [identity and consent] | [delegation expiry] | [deny] | [trace reference] |
| Agent to tool | [workload and audience] | [allowlist and scope] | [hold] | [policy version] |
| Tool to record | [resource and tenant] | [target enforcement] | [no effect] | [target audit] |
| Reply, cache or queue | [current recipient] | [field and delivery checks] | [withhold] | [released fields] |

## Decisions to record

1. Specify the allowed data and actions. List alternate routes, untrusted inputs and prohibited destinations.
2. Define material approval fields, expiry, single-use enforcement, operation identity, retry reconciliation and compensation.
3. Record source authority, freshness window, shared limits, outage policy and escalation owner.
4. Identify protected artifacts, reviewer independence, rollout cohort, rollback triggers and recovery owner.
5. Attach the completed control register. Explain exclusions, failed tests and residual risk. Record approval, expiry and the next review date.

## Worked example to replace

PS-01-V10. A coordinator delegated access to A requests B via the worker. The target must deny before returning any field. Correlate the worker event and target decision by request ID. Missing target evidence leaves the check open.
