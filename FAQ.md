# Frequently Asked Questions

[Home](./README.md) · [Adoption guide](./QUICK_START.md) · [Glossary](./GLOSSARY.md) · [Verification](./LINK_VERIFICATION.md)

## Where do I start?

Follow **starter kit → reference architecture → reference implementation**. Use the [adoption guide](./QUICK_START.md) for the reading order, startup commands and demo checks. The sequence is the same for architects, engineers and reviewers; the depth can vary by role.

[AgentLens](https://github.com/jk1224-23/agentlens), [JS/TS architecture](https://github.com/jk1224-23/js-reference-architecture) and [AI SDLC guidance](https://github.com/jk1224-23/ai-sdlc-reference) are optional companions. You do not need to clone or complete them before running the MVP.

## What is the starter kit?

An adoption and navigation guide for a target architecture and a deliberately limited local implementation. The architecture explains the controls and required evidence; the implementation lets you inspect a working subset. The starter kit contains documentation, not a runtime or production-ready framework.

## What does the MVP actually implement?

The [local runtime](https://github.com/jk1224-23/ai-reference-implementation/blob/main/reference-implementation/README.md) has two end-to-end tools:

| Intent | Tool | Local behavior |
|---|---|---|
| `CLAIM_STATUS` | `claims.read.v1` | Read synthetic claim data after policy and demo subject checks. |
| `APPEAL_INITIATION` | `case.create.v1` | Create a synthetic appeal case after recorded approval; coalesce duplicate requests in memory. |

It also demonstrates denial paths, tool-call budgets, kill switches on normal executor paths and JSONL audit output. The appeal's direct post-execution claim read bypasses the executor's per-tool breaker and policy/budget checks; it verifies claim readability, not case persistence. The intent classifier is deterministic; no live LLM is called. KB-only responses are placeholders rather than a working RAG pipeline.

Additional entries in the registry and skill/config files are descriptors or templates, not proof of implemented handlers. Member updates, provider lookup, incident/change workflows and spoken-number extraction are outside the runnable MVP. The skill name `skill.claim_update.v1` routes the appeal example; it does not provide a member-data update capability.

## Which repository contains the code?

Clone **ai-reference-implementation** and run commands from its `reference-implementation/` directory. The similarly named folder in **ai-reference-architecture** holds tool standards and schemas, not the runnable API.

## What do I need to install?

Git and Python with `pip` and `venv`; the implementation CI targets Python 3.11. Install the implementation's `requirements.txt` in an isolated environment, then run the tool validator, full pytest suite and evidence check before starting Uvicorn. See the [exact commands](./QUICK_START.md#3-run-the-local-mvp).

No model API key, cloud account or production data source is required. Dependency versions are currently unpinned; the [verification record](./LINK_VERIFICATION.md) identifies the environment actually exercised. Learning and adoption effort depends on your scope; no fixed delivery estimate is implied.

## How do I complete the approval demo?

Submit `File an appeal for denied claim 12345.` using the chat channel and the default demo identity. The response contains a pending approval ID and a blocked tool event. Click **Approve** in the UI's **Approval Simulation** panel. The UI records approval and automatically resubmits the retained request with its approval ID; no manual resubmission is needed.

For API clients, use the issued ID to record `decision=APPROVED` at `POST /runtime/approval`, then include that ID as `approvalId` when resubmitting the original `POST /chat` request with the same identity/session fields. An unrecorded ID or a pending/rejected record does not authorize execution.

These endpoints are a local simulation. Identity/role values come from the request, and approval/runtime controls are not production-authenticated administration endpoints. Production requires trusted identity, principal/action/argument binding, expiry, replay controls and execution-time authorization checks. An approved record alone does not establish those guarantees; the demo endpoint can record approval for an ID that was never pending.

## Does the demo support voice and RAG?

It accepts a `voice` channel with text input and demonstrates confirmation gating. It does not perform speech recognition, spoken-number extraction or a complete confirmation/resume workflow.

The architecture includes RAG and permission-aware retrieval requirements. The executable sample returns KB-only placeholder responses; it does not establish retrieval quality, citations, cache isolation or entitlement invalidation.

## Is it ready for production or regulated data?

No. Use synthetic data and keep the sample local. The [architecture acceptance criteria](https://github.com/jk1224-23/ai-reference-architecture/blob/main/README.md#reference-baseline-and-verification) describe evidence still required for production: authenticated identity and revocation, retrieval isolation, schema/authorization enforcement, durable action-bound approvals, reproducible evaluations, protected audit records and safe degraded operation.

Policy outside the model and tool allowlists are useful controls; they do not guarantee injection immunity, factual accuracy or compliance. The demo's local audit file is not an immutable audit service, and its in-memory state does not establish distributed durability or idempotency.

## What do the tests and evaluation files prove?

`python scripts/validate_tools.py` checks registry contracts and allowlist consistency. The [full evaluation commands](./QUICK_START.md#3-run-the-local-mvp) run the regression suite and verify its JSON/JUnit evidence. Keep the commit, dependency versions and actual results with your review evidence.

The December 12 implementation evaluation PR makes `eval/golden_set.json` and `eval/red_team.json` executable. Its verified CI run recorded **63 passing tests**: 29 existing regressions, 10 dataset-contract checks and 24 dataset scenarios (9 golden, 15 red-team). The earlier 29-test run remains a historical local-runtime baseline; see [verification](./LINK_VERIFICATION.md#integrated-evaluation-evidence).

The scenarios exercise the synthetic API, tool dispatch, approval state, denials, kill switches, fallback and correlated audit events. Unsupported member updates and spoken-number extraction remain negative cases; future evaluations are tracked separately in the [production evaluation backlog](https://github.com/jk1224-23/ai-reference-implementation/blob/main/reference-implementation/eval/future_production.md). The suite is not evidence of model/RAG quality, authenticated approvals or complete production controls.

Use the architecture's [evaluation guidance](https://github.com/jk1224-23/ai-reference-architecture/blob/main/05-evaluation-observability/evaluation-and-observability.md) to define additional evidence and release/rollback gates. Passing local tests establishes only the behavior those tests exercise.

## Can I adapt this to another model or stack?

The architecture is vendor-neutral; the sample is Python/YAML. Adapt the interfaces and controls to your environment and verify them. A different model, framework or backend is a new integration to evaluate, not a capability demonstrated by this sample.

## Can I use it commercially or contribute?

This starter kit is [MIT licensed](./LICENSE); check each companion repository's license for its terms. For a correction, question or proposal, follow [Contributing](./CONTRIBUTING.md) and open an issue in the repository that owns the affected document or code.
