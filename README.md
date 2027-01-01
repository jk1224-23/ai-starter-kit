# Enterprise AI Architecture Starter Kit

> Policy-first AI systems for regulated domains — design, implementation, and governance in one platform.

**[Open the AI Security Guide](https://jk1224-23.github.io/ai-starter-kit/ai-security/)** · Describe a task, review its risks and download a security checklist.

---

## The Problem This Solves

Most AI systems fail in production not because the model is wrong, but because:
- Safety is in prompts (easy to bypass)
- Tools have unrestricted access
- Audit trails are incomplete
- Humans aren't in the loop when they should be
- Nobody defined what "in control" means

This platform provides reference guidance for building AI systems where **architecture enforces governance** — not prompts.

---

## Core Stance

> **AI proposes → Policy decides → Tools execute → Audit logs everything.**

The LLM is not trusted to make decisions about what it can do. A policy engine does that — outside the LLM, in enforced configuration.

---

## AI Security Field Guide

Try “buy a book” in the guided assessment, or explore how a healthcare assistant handles patient access.

- [Start the guided assessment](https://jk1224-23.github.io/ai-starter-kit/ai-security/#assessment)
- [Try the healthcare walkthrough](https://jk1224-23.github.io/ai-starter-kit/ai-security/#health)
- [Browse eight risks and controls](https://jk1224-23.github.io/ai-starter-kit/ai-security/#identify)
- [Download review templates](https://jk1224-23.github.io/ai-starter-kit/ai-security/#resources)

## The Platform

### Core adoption path

| Step | Repository | Outcome |
|---|---|---|
| 1. Orient | This starter kit | Select the use case, scope and adoption path. |
| 2. Design | [AI Reference Architecture](https://github.com/jk1224-23/ai-reference-architecture) | Understand architecture decisions, controls and production acceptance criteria. |
| 3. Implement | [AI Reference Implementation](https://github.com/jk1224-23/ai-reference-implementation) | Run the minimal policy-first control plane and validate behavior. |

Start with the architecture, then run the implementation using its [local quickstart](https://github.com/jk1224-23/ai-reference-implementation/blob/main/reference-implementation/README.md). Keep the demo limited to synthetic data. Before extending it, define identity boundaries, data permissions, tool contracts, approval requirements, evaluation gates and rollback criteria. The starter kit is an adoption guide, not a standalone runtime or production-ready framework.

### Repository catalog

The following repositories provide core and optional supporting resources:

### 1. [Agents, Layer by Layer](https://github.com/jk1224-23/agents-layer-by-layer) — Understand the patterns
Optional visual companion. Explore nine guides and 147 lessons, with interactive examples and React + D3 illustrations. [Open the live guide](https://jk1224-23.github.io/agents-layer-by-layer/) — no installation or build step required.

Best for: Understanding agent orchestration visually before reading the code.

---

### 2. [ai-reference-architecture](https://github.com/jk1224-23/ai-reference-architecture) — The design decisions
Policy-first reference architecture for a healthcare AI assistant (voice + chat). Covers governance, agent patterns, data strategy, security, compliance, and operations.

Best for: Architects designing governed AI systems. Understanding the *why* behind every decision.

**Key sections:**
- Bounded autonomy and HITL gates
- Policy enforcement outside the LLM
- RAG vs. Systems of Record
- Threat model and PHI controls
- Evaluation strategy and SLOs
- Pitfalls and lessons learned

---

### 3. [ai-reference-implementation](https://github.com/jk1224-23/ai-reference-implementation) — The running code
Config-driven reference implementation. Selected architecture decisions are demonstrated in runnable YAML and Python; production controls require further implementation and validation. Policy is external, versioned, and validated.

Best for: Engineers building governed AI systems. Understanding how config becomes control.

**Key sections:**
- skill_registry.yaml — what skills exist and their constraints
- tool_allowlist.yaml — which tools are allowed per intent
- Worked example: from YAML config to tool execution
- Implementation pitfalls and lessons
- Operational SLOs

---

### 4. [js-reference-architecture](https://github.com/jk1224-23/js-reference-architecture) — The backend reference
Production JS/TS reference architecture covering AI integration, session management, security, observability, and scaling patterns. 53 documents from startup to enterprise.

Best for: Backend engineers integrating AI into existing JS/TS systems.

---

### 5. [ai-sdlc-reference](https://github.com/jk1224-23/ai-sdlc-reference) — The development process
13-phase framework for integrating AI agents into software delivery. Documents where AI proposes, where humans decide, and how to measure every phase. From requirements through production observability.

Best for: Engineering teams, architects, and PMs standardizing how AI participates in their SDLC.

**Key sections:**
- All 13 phases documented with patterns, anti-patterns, checklists
- Human gates and decision points — where AI stops
- Adoption roadmap — pilot to enterprise scale
- Worked examples — features end-to-end through all phases
- Templates — specs, ADRs, eval harnesses

---

## Recommended Learning Paths

### "I want to understand agent patterns first"
1. [Agents, Layer by Layer](https://github.com/jk1224-23/agents-layer-by-layer) — visual overview
2. [ai-reference-architecture/04-agent-patterns/](https://github.com/jk1224-23/ai-reference-architecture/tree/main/04-agent-patterns) — deep dive

### "I'm an architect designing a governed AI system"
1. [ai-reference-architecture README](https://github.com/jk1224-23/ai-reference-architecture) — start here
2. [architecture decisions](https://github.com/jk1224-23/ai-reference-architecture/blob/main/00-overview/architecture-decisions.md) — the why
3. [threat model](https://github.com/jk1224-23/ai-reference-architecture/blob/main/02-governance/ai-threat-model.md) — security posture

### "I'm an engineer and I want to run something"
1. [ai-reference-implementation](https://github.com/jk1224-23/ai-reference-implementation) — clone and run
2. [config/skill_registry.yaml](https://github.com/jk1224-23/ai-reference-implementation/blob/main/reference-implementation/config/skill_registry.yaml) — start with config
3. [worked example](https://github.com/jk1224-23/ai-reference-implementation/blob/main/reference-implementation/docs/worked-example-config-to-execution.md) — trace a request

### "I'm building a JS/TS backend that integrates with AI"
1. [js-reference-architecture](https://github.com/jk1224-23/js-reference-architecture) — backend patterns
2. [tool contracts](https://github.com/jk1224-23/ai-reference-implementation/tree/main/reference-implementation/standards) — schema and validation

---

## What This Platform Covers

| Topic | Where |
|-------|-------|
| Agent patterns (visual) | [Agents, Layer by Layer](https://jk1224-23.github.io/agents-layer-by-layer/) |
| AI security assessment | [AI Security Guide](https://jk1224-23.github.io/ai-starter-kit/ai-security/) |
| Bounded autonomy | [ai-reference-architecture/04-agent-patterns/](https://github.com/jk1224-23/ai-reference-architecture/tree/main/04-agent-patterns) |
| HITL gates by risk tier | [ai-reference-architecture](https://github.com/jk1224-23/ai-reference-architecture/blob/main/04-agent-patterns/human-in-the-loop.md) |
| Policy enforcement | [ai-reference-architecture/02-governance/](https://github.com/jk1224-23/ai-reference-architecture/tree/main/02-governance) |
| RAG vs. Systems of Record | [ai-reference-architecture/03-data-strategy/](https://github.com/jk1224-23/ai-reference-architecture/tree/main/03-data-strategy) |
| Threat model | [ai-reference-architecture](https://github.com/jk1224-23/ai-reference-architecture/blob/main/02-governance/ai-threat-model.md) |
| PHI/PII controls | [ai-reference-architecture/06-security-compliance/](https://github.com/jk1224-23/ai-reference-architecture/tree/main/06-security-compliance) |
| Prompt injection defense | [ai-reference-architecture/04-security/](https://github.com/jk1224-23/ai-reference-architecture/tree/main/04-security) |
| Evaluation strategy | [ai-reference-architecture/05-evaluation-observability/](https://github.com/jk1224-23/ai-reference-architecture/tree/main/05-evaluation-observability) |
| Config-driven policy | [ai-reference-implementation/config/](https://github.com/jk1224-23/ai-reference-implementation/tree/main/reference-implementation/config) |
| Tool contracts | [ai-reference-implementation/standards/](https://github.com/jk1224-23/ai-reference-implementation/tree/main/reference-implementation/standards) |
| Operational SLOs | [ai-reference-implementation/docs/](https://github.com/jk1224-23/ai-reference-implementation/tree/main/reference-implementation/docs) |
| Pitfalls & lessons | [ai-reference-architecture](https://github.com/jk1224-23/ai-reference-architecture/blob/main/00-overview/pitfalls-and-lessons-learned.md) + [ai-reference-implementation](https://github.com/jk1224-23/ai-reference-implementation/blob/main/00-overview/pitfalls-implementation.md) |
| JS/TS backend patterns | [js-reference-architecture](https://github.com/jk1224-23/js-reference-architecture) |

---

## What's NOT Here

This platform does not cover:
- Fine-tuning or model training
- Prompt engineering techniques
- Vendor-specific implementation (everything is vendor-neutral)
- Full production deployments (patterns only, not production code)

---

## Contributing

All repos are open for issues and discussions. If you find a pattern missing, a diagram unclear, or a pitfall not documented — open an issue in the relevant repo.

For the SDLC repo, start with [README](https://github.com/jk1224-23/ai-sdlc-reference) or explore the [13 phases](https://github.com/jk1224-23/ai-sdlc-reference/tree/main/phases).
