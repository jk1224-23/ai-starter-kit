# Enterprise AI Architecture Starter Kit

[Adoption guide](./QUICK_START.md) · [FAQ](./FAQ.md) · [Glossary](./GLOSSARY.md) · [Verification](./LINK_VERIFICATION.md) · [Contributing](./CONTRIBUTING.md)

An entry point for adopting policy-first AI architecture and a local reference implementation. Use it to choose a use case, understand the controls, and inspect executable evidence.

> **AI proposes → Policy decides → Tools execute → Audit records decisions.**

## Core adoption path

| Step | Start here | Outcome |
|---|---|---|
| 1. Orient | [Adoption guide](./QUICK_START.md) | Define the use case, actors, data scope and allowed actions. |
| 2. Design | [AI Reference Architecture](https://github.com/jk1224-23/ai-reference-architecture) | Review decisions, controls and production acceptance criteria. |
| 3. Implement | [AI Reference Implementation: local quickstart](https://github.com/jk1224-23/ai-reference-implementation/blob/main/reference-implementation/README.md) | Run the synthetic-data MVP, validate its behavior and inspect the audit output. |

Follow this order for every role. Architects can spend more time on design; engineers can move from the architecture baseline to the runnable sample. Optional companions below support this path.

## What runs today

The implementation demonstrates a local control plane with a deterministic classifier and two end-to-end tool capabilities:

| Capability | Implemented tool | Demonstrated behavior |
|---|---|---|
| Synthetic claim status | `claims.read.v1` | Read-only lookup after demo subject and policy checks. |
| Synthetic appeal initiation | `case.create.v1` | Case creation after a recorded demo approval; in-memory idempotency. |

The registry and configuration contain additional descriptors and templates; these do not establish additional executable capabilities. KB-only responses are placeholders, and the sample has no live model or production retrieval service. See the [MVP boundaries and approval instructions](./FAQ.md#what-does-the-mvp-actually-implement).

Use synthetic data only. The starter kit is an adoption guide; the runtime is a local demonstration. The executable regression suite provides synthetic MVP evidence; production identity, permission-aware retrieval, durable action-bound approvals, audit protection and production release evidence require further implementation and validation against the [architecture acceptance criteria](https://github.com/jk1224-23/ai-reference-architecture/blob/main/README.md#reference-baseline-and-verification).

## Find the next document

| Need | Document |
|---|---|
| Run and verify the MVP | [Adoption guide](./QUICK_START.md) |
| Understand scope, prerequisites and approvals | [FAQ](./FAQ.md) |
| Understand the vocabulary | [Glossary](./GLOSSARY.md) |
| Review architecture rationale | [Architecture decisions](https://github.com/jk1224-23/ai-reference-architecture/blob/main/00-overview/architecture-decisions.md) |
| Assess threats and controls | [Threat model](https://github.com/jk1224-23/ai-reference-architecture/blob/main/02-governance/ai-threat-model.md) |
| Distinguish knowledge from transactional truth | [RAG versus systems of record](https://github.com/jk1224-23/ai-reference-architecture/blob/main/03-data-strategy/rag-vs-systems-of-record.md) |
| Define evaluation and release gates | [Evaluation and observability](https://github.com/jk1224-23/ai-reference-architecture/blob/main/05-evaluation-observability/evaluation-and-observability.md) |
| Define a tool contract | [Architecture tool contract standard](https://github.com/jk1224-23/ai-reference-architecture/blob/main/reference-implementation/standards/tool-contract-standard.md) |
| Check this documentation's evidence | [Link and command verification](./LINK_VERIFICATION.md) |

The architecture repository's `reference-implementation/` folder contains standards and schemas. Run code from the separate **ai-reference-implementation** repository.

## Optional companions

These repositories are supporting resources, not prerequisites or extra steps in the core path.

| Repository | Use when |
|---|---|
| [AgentLens](https://github.com/jk1224-23/agentlens) | A visual explanation of agent concepts would help. |
| [JavaScript Reference Architecture](https://github.com/jk1224-23/js-reference-architecture) | You need JS/TS backend integration patterns. |
| [AI SDLC Reference](https://github.com/jk1224-23/ai-sdlc-reference) | You are defining AI participation, human gates and evidence across delivery. |

## Scope and contributions

The core references cover architecture decisions, governance, local enforcement examples and evaluation guidance. Model training, fine-tuning and complete production deployments are outside this starter kit's scope. Passing the demo tests does not establish production readiness or compliance certification.

For corrections and proposals, see [Contributing](./CONTRIBUTING.md). This repository is [MIT licensed](./LICENSE); review each companion repository's license separately.
