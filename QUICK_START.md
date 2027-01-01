# Quick Start: 5-Minute Orientation

**Goal:** Understand what this platform is and where to go next.

---

## The Problem

Most AI systems fail in production because:
- Safety is only in prompts ❌
- Tools have unlimited access ❌  
- Audit trails are incomplete ❌
- Humans aren't in the loop ❌

## The Solution

Architecture that enforces governance:

> **AI proposes → Policy decides → Tools execute → Audit logs everything.**

This platform shows you **how to build that.**

---

## The Platform: 4 Repos

### 1. [Agents, Layer by Layer](https://github.com/jk1224-23/agents-layer-by-layer) — Visual Guide
**Time:** 15 minutes | **Best for:** Visual learners

Explore nine guides and 147 lessons, beginning with the ten orchestration patterns. [Open the live guide](https://jk1224-23.github.io/agents-layer-by-layer/) in your browser; no installation or build step required.

👉 **Start here if:** You like learning visually.

---

### 2. [ai-reference-architecture](https://github.com/jk1224-23/ai-reference-architecture) — Design Decisions
**Time:** 2-4 hours | **Best for:** Architects & decision makers

Complete architecture for a regulated-domain AI assistant. Covers:
- Policy enforcement (how to keep AI in control)
- Threat model (what can go wrong)
- Agent patterns (what the assistant can do)
- Governance (who decides what)
- Compliance (healthcare example)

👉 **Start here if:** You're designing a system and need the "why" behind decisions.

---

### 3. [ai-reference-implementation](https://github.com/jk1224-23/ai-reference-implementation) — Running Code
**Time:** 2-3 hours | **Best for:** Engineers & builders

Config-driven implementation showing:
- How policy config becomes control
- Tool contracts & validation schemas
- Worked example (request → decision → execution → audit)
- What breaks in practice (pitfalls)
- SLOs & metrics to monitor

👉 **Start here if:** You want to build it and see actual code.

---

### 4. [js-reference-architecture](https://github.com/jk1224-23/js-reference-architecture) — Backend Patterns
**Time:** Variable | **Best for:** Backend engineers

Production patterns for integrating AI:
- Session management & state
- API design for AI tools
- Scalability patterns
- Observability

👉 **Start here if:** You're building the backend that AI calls.

---

## Choose Your Path

### "I have 15 minutes"
1. Read this file (5 min)
2. Browse [Agents, Layer by Layer](https://github.com/jk1224-23/agents-layer-by-layer) (10 min)

### "I have 1 hour"
1. This file (5 min)
2. [Agents, Layer by Layer](https://github.com/jk1224-23/agents-layer-by-layer) (15 min)
3. [ai-reference-architecture README](https://github.com/jk1224-23/ai-reference-architecture) (20 min)
4. Skim one threat model section (20 min)

### "I have a day"
1. All of the above
2. Read [ai-reference-architecture](https://github.com/jk1224-23/ai-reference-architecture) in full (3-4 hours)
3. Clone [ai-reference-implementation](https://github.com/jk1224-23/ai-reference-implementation) and read worked example (1-2 hours)

### "I need to build this"
1. [ai-reference-architecture](https://github.com/jk1224-23/ai-reference-architecture) for decisions
2. [ai-reference-implementation](https://github.com/jk1224-23/ai-reference-implementation) for code
3. [js-reference-architecture](https://github.com/jk1224-23/js-reference-architecture) for backend patterns

---

## Key Ideas to Understand

### AI Proposes
The language model generates **proposals**: "I can do X, here's my reasoning"

### Policy Decides
A policy engine **outside the LLM** evaluates:
- Is this intent allowed?
- Does this need human approval?
- Which tools can be called?

Result: ALLOW, DENY, or ALLOW_WITH_HITL

### Tools Execute
Only approved tools run. Calls are validated. Results are logged.

### Audit Logs Everything
Every decision is traceable: what was proposed, what was allowed, what was executed.

---

## Common Questions

**Q: Is this production code?**  
A: No. It's reference architecture + implementation patterns. Use it to design your own system.

**Q: Can I use this commercially?**  
A: Yes. It's MIT licensed.

**Q: What if I use a different LLM?**  
A: Doesn't matter. The policy engine doesn't care which model you use.

**Q: What if I use a different tech stack?**  
A: The patterns are language/framework agnostic. Adapt as needed.

**Q: How do I contribute?**  
A: See [CONTRIBUTING.md](./CONTRIBUTING.md)

---

## Next Steps

1. **Pick a repo** based on your role
2. **Follow the README** in that repo
3. **Ask questions** via GitHub issues

---

**Ready?** Start with [Agents, Layer by Layer](https://github.com/jk1224-23/agents-layer-by-layer) or jump straight to the repo that matches your role.

Good luck! 🚀
