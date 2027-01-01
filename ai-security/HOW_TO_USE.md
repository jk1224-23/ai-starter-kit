# AI Security Field Guide — How to Use

## Guided assessment

Describe a fictional task or select Shopping, Healthcare, Banking, Travel, Coding or Email. Exact example names ignore case. Other descriptions start with all capabilities marked Unsure. The assessment uses your answers, without sending text to a model.

Try **buy a book**. The shopping example assumes a $100 total limit, account access, external listings, changing prices, purchase approval, retries and store availability. Seven problems apply. Enable generated code changes to include PS-08. Disable consequential actions to hide approval and repeat-action questions. Limits appear only when cumulative impact is enabled.

Authority, writes, duplicate effects, untrusted inputs, shared limits and generated changes are the first review group. Fact validity and outages follow. Confirm unknown capabilities before relying on the result. Download the plain-text checklist for owners and test targets. It contains your inputs. No assessment runs tools or verifies a real system.

## Catalog walkthrough
1. Describe the AI use case, data involved, agent permissions, and trust boundaries.
2. Select the most relevant security problem statement from the eight-problem catalog in [the catalog](PROBLEM_STATEMENTS.md).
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
Document user identity, explicit consent, authorized scope, token lifetime, resource-level checks, audit trail, revocation, and human approval for high-impact actions. Include tests for expired delegation, cross-user access, missing scope, prompt injection, and replay. Run the [synthetic walkthrough](README.md#ps-01-walkthrough) to check both tools.

## Research review

GitHub Actions checks ten sources on Tuesdays and Fridays at 13:00 UTC. [Open the run history](https://github.com/jk1224-23/ai-starter-kit/actions/workflows/ai-security-research.yml). The guide displays the latest successful main-branch totals or a dated fallback.

1. Download the research artifact. Check source coverage and errors in research_review.json. Failed reads preserve prior fingerprints. Compare actual content before treating a changed fingerprint as new evidence.
2. Inspect mapped proposals and unmapped items. Confirm the original publication, date, article type and any corrections. Treat keywords as leads and preprints as preliminary evidence.
3. Record the URL, fingerprint, reviewer, date, decision, reason and evidence in decisions.json. KEEP retains existing guidance. HOLD keeps an item open. EVOLVE and ADD also require change, expected_observation and test_result.
4. Include the catalog change and test evidence for independent review. Regenerate the guide with build.py. The collector never publishes guidance automatically.

The cache is best effort. Git preserves editorial decisions across cache resets. A new fingerprint requires a new review.
