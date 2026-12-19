# Contributing

[Home](./README.md) · [Adoption guide](./QUICK_START.md) · [FAQ](./FAQ.md) · [Verification](./LINK_VERIFICATION.md)

This platform is open for feedback and contributions. Here's how to help:

## Issues & Feedback

Found a broken link, confusing explanation, or missing pattern?

- **Open an issue** in the relevant repo describing the problem
- **Be specific:** Link to the page, quote the confusing text, explain what's unclear
- **Choose the owning repository:** adoption/navigation feedback belongs here; architecture decisions belong in [ai-reference-architecture](https://github.com/jk1224-23/ai-reference-architecture); executable behavior belongs in [ai-reference-implementation](https://github.com/jk1224-23/ai-reference-implementation). Optional companion issues belong in that companion's repository.

## Discussions

Have a question or want to debate an architecture decision?

- **Open a Discussion** if enabled in the relevant repo; otherwise open an issue
- Best for: "Should we do X instead of Y?" or "Does this apply to healthcare?"
- We'll answer in context

## What We're Looking For

### ✅ Helpful contributions:
- Dead links, typos, clarity improvements
- Real-world examples of patterns in use
- Questions that reveal gaps in documentation
- Alternative approaches (with tradeoffs)
- Security/compliance feedback
- Implementation pitfalls from your own work

### ❌ Out of scope:
- Adding vendor-specific implementation details (keep it vendor-neutral)
- Porting to new languages/frameworks (that's a separate effort)
- Requests for full production code (we're a reference, not a framework)
- Unrelated AI topics (fine-tuning, model training, etc.)

## Pull Requests

Before opening a PR, please open an issue first so we can discuss the direction.

**For accepted PRs:**
- Keep commits clean and focused
- Reference the issue in your commit message
- Update relevant documentation
- Preserve the core path: starter kit → architecture → implementation; label companions optional
- Verify links, fragments and documented commands; record results and limitations in [LINK_VERIFICATION.md](./LINK_VERIFICATION.md)
- Separate target controls and illustrative templates from behavior verified in the runnable MVP
- No vendor-specific code

## Code of Conduct

Be respectful. We're building something together. Questions like "why did you do X?" are welcome. Attacks are not.

---

**Questions?** Open a Discussion or issue in the repo you're working with.

Thanks for helping improve the platform! 🚀
