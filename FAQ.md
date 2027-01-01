# Frequently Asked Questions

## General Questions

### "What is this platform?"
A complete reference for building policy-first AI systems where **architecture enforces safety**, not prompts.

It includes:
- Architecture decisions (the why)
- Implementation patterns (the how)
- Worked examples (the proof)
- Pitfalls & lessons (the gotchas)

### "Who is this for?"
- **Architects** designing AI systems for regulated domains
- **Engineers** building policy-first AI implementations
- **Security/Compliance teams** evaluating AI safety posture
- **Teams** integrating AI into existing backends
- **Job candidates** learning enterprise AI patterns

### "Is this just another AI tutorial?"
No. This is a **reference architecture** — the type you'd actually use to design and build systems at scale.

It includes threat models, governance policies, operational SLOs, and real pitfalls.

### "Can I use this for my company?"
Yes. It's MIT licensed. Adapt it to your needs.

---

## Technical Questions

### "Do I need to use a specific LLM?"
No. The architecture is LLM-agnostic. Whether you use Claude, GPT, or an open-source model—the policy engine works the same way.

### "Do I need to use a specific tech stack?"
No. The patterns are language and framework agnostic. The implementation examples use Python/YAML, but you can port to any stack.

### "What about fine-tuning or training?"
This platform doesn't cover model training or fine-tuning. It assumes you have a capable LLM and focuses on **how to control it**.

### "Can I use this for prompt engineering?"
Not really. This is the opposite—it shows why you *shouldn't* rely on prompts for safety. The policy engine is the control mechanism.

### "How does this differ from LangChain / LlamaIndex / etc?"
Those are **frameworks**. This is **architecture guidance** showing *why* certain design decisions matter in regulated domains.

You could implement these patterns in LangChain/LlamaIndex, or build your own.

---

## Architecture Questions

### "What is 'bounded autonomy'?"
The AI can act within boundaries set by policy:
- Can call **these tools** (allowlist)
- **Cannot call** those tools
- High-risk actions require **HITL approval**
- Everything is **audited**

### "What is HITL?"
**Human-in-the-loop** — critical decisions require human approval before execution.

Examples:
- "Delete user account" → needs approval
- "Provide account balance" → automatic
- "Refund transaction" → needs approval

### "What is the policy engine?"
A system (outside the LLM) that makes decisions:
- Intent mapping: what is the user asking?
- Policy lookup: is this allowed?
- Decision: ALLOW / DENY / REQUIRE_APPROVAL

### "Why is the policy engine outside the LLM?"
Because LLMs can be jailbroken. You **cannot trust** the model to enforce governance.

The policy engine is deterministic, versionable, and auditable. The model is not.

### "What if the policy blocks everything?"
Then the system is safe but useless. The art is finding the right balance:
- Enable enough to be useful
- Block enough to be safe
- Escalate to humans for edge cases

---

## Security Questions

### "How do you prevent prompt injection?"
Multiple layers:
1. **Input validation** — reject obvious jailbreak attempts
2. **Strict schemas** — limit what tools can accept
3. **Allowlists** — no dynamic tool discovery
4. **Audit logs** — detect anomalies
5. **Human escalation** — humans review flagged attempts

It's not just one thing—it's defense in depth.

### "What about hallucinations?"
The architecture addresses this by:
- **Grounding** with RAG (retrieval-augmented generation)
- **Tool calls** instead of predictions (execute real queries)
- **Citations** for all answers
- **Audit logs** to catch failures

The model can hallucinate all it wants—if it can't call a tool to make it real, it doesn't matter.

### "How do you handle PHI/PII?"
Multiple strategies depending on your domain:
1. **Exclude from training data**
2. **Exclude from RAG indexes** (don't retrieve it)
3. **Redact in logs** (don't log patient names)
4. **Tokenize sensitive fields** (hash instead of storing)
5. **Separate audit stores** (encrypted, access-controlled)

See the compliance section of ai-reference-architecture for details.

---

## Implementation Questions

### "How long does this take to build?"
Depends on your starting point:
- **Reference implementation** (understanding): 1-2 weeks
- **Minimal implementation** (basic policy engine): 4-6 weeks  
- **Production implementation** (full stack): 3-6 months

### "What's the minimum I need?"
At minimum:
1. Policy engine (decide what's allowed)
2. Tool registry (which tools can do what)
3. Audit logs (trace everything)

Everything else is optimization.

### "Can I start with prompts and add policy later?"
Technically yes. Practically no. It's like building a house and then adding a foundation.

Better to start with policy architecture and enhance from there.

### "How do I measure if I'm doing it right?"
Use the **SLOs** in ai-reference-implementation:
- Safety: HITL compliance rate (must be 100% for gated actions)
- Correctness: Accuracy against evaluation set
- Operational: Time-to-decision vs. manual baseline
- Reliability: Tool-call error rates and latency

---

## Learning Questions

### "Where do I start?"
Depends on your role:
- **Visual learner:** [Agents, Layer by Layer](https://github.com/jk1224-23/agents-layer-by-layer)
- **Architect:** [ai-reference-architecture](https://github.com/jk1224-23/ai-reference-architecture)
- **Engineer:** [ai-reference-implementation](https://github.com/jk1224-23/ai-reference-implementation)
- **Backend engineer:** [js-reference-architecture](https://github.com/jk1224-23/js-reference-architecture)

See [QUICK_START.md](./QUICK_START.md) for paths.

### "How much time should I spend?"
- **Understand the concepts:** 2-4 hours
- **Understand the architecture:** 4-8 hours
- **Understand the implementation:** 8-16 hours
- **Build your own system:** 12-24 weeks (depending on complexity)

### "What if I get stuck?"
Open an issue in the relevant repo. We'll help.

### "Can I use this for interviews?"
Absolutely. This is **exactly the kind of work** that impresses technical hiring teams:
- You solved a real problem
- You documented the solution
- You thought about edge cases (threat model)
- You know production reality (pitfalls)

---

## Career Questions

### "Is this enough to get hired?"
Not by itself. But it's a **strong portfolio piece** that shows:
- Deep thinking (architecture decisions)
- Production experience (pitfalls)
- Safety mindset (threat model)
- Communication skills (4 repos, clear docs)

Combine with 1-2 real projects and you're competitive for senior/architect roles.

### "What roles does this position me for?"
- AI Architect
- AI/ML Platform Engineer
- AI Safety Engineer (regulated domains)
- Solutions Architect
- Technical Lead (AI-first teams)

Not: Data Scientist, ML Engineer, Prompt Engineer.

### "How do I talk about this in interviews?"
Share the platform and walk through:
1. **The problem:** "Most AI systems fail because..."
2. **Your approach:** "I built policy-first architecture because..."
3. **The proof:** "Here's the threat model, here are the pitfalls, here's how to measure success"
4. **Real example:** Use healthcare example from architecture

### "What if my company doesn't do policy-first AI?"
That's a question to ask them: "How are you handling governance?"

If they don't have a good answer, this is a signal that either:
- They're early stage (opportunity to build it)
- They're not thinking about it (risk)

---

## Support

### "Found a typo/broken link"
Open an issue in the relevant repo. We'll fix it.

### "Disagree with a decision"
Open an issue. Include your reasoning. We discuss in public.

### "Want to add something"
See [CONTRIBUTING.md](./CONTRIBUTING.md)

### "Have a question not answered here"
Open a Discussion in the repo. We'll answer and consider adding it to the FAQ.

---

**Still have questions?** Open an issue. We're here to help. 🚀
