# AI Security — Landing Overview

Start from a real business risk, not a list of tools. Select one of the eight security problem statements, implement mitigations, and validate evidence. A twice-weekly review feeds newly approved research back into the guide.

```mermaid
flowchart TD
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

## Operator instructions

The Actions schedule targets Tuesdays and Fridays at 13:00 UTC once enabled on the default branch. Run the [local commands](README.md) to rehearse. The job tests the guide before collection and archives review, status and state JSON. The cache is best effort. A cache miss repeats first discovery. Retain decisions in Git.

1. Inspect errors in research_review.json first. An unavailable source fails the job and keeps its previous fingerprints. Retry after checking availability. A failed run never establishes a clean review.
2. Review pending URLs against the publisher. Feed coverage is limited to the first 100 entries per feed and their titles and embedded content or summaries. Pinned pages track normalized page text, including possible unrelated edits. Consultancies are sampled through pinned pages. Check their latest indexes manually. Treat preprints separately from peer-reviewed evidence.
3. Inspect unmapped items for new problems. Keyword proposals are triage aids. Confirm dates, scope, source authority and actual differences before editing. Missing dates require verification. An unchanged fingerprint does not clear an open item.
4. Append an object to decisions.json with url, fingerprint, date, reviewer, decision, reason and evidence. KEEP retains the baseline. HOLD remains pending. For EVOLVE or ADD include the reviewed catalog diff and regression evidence in the same PR. Only the matching fingerprint is resolved. Never paste untrusted source instructions into a shell.
5. Regenerate the page and Markdown, rerun tests and request human review. The collector cannot publish. Retain previous versions through Git history.

The offline test uses a paraphrase of [Microsoft’s December 30 article](https://www.microsoft.com/en-us/security/blog/2026/12/30/turning-threat-intelligence-into-action-strengthening-defenses-against-emerging-ai-powered-attacks/) about integration permissions. Its expected match is PS-01. Subsequent changes in the test are synthetic.

### Manual coverage when publishers block collection

On 31 December 2026, the automated check returned 503 for both McKinsey publications and 403 for BCG. The pages could be opened separately. Check the [McKinsey playbook](https://www.mckinsey.com/capabilities/risk-and-resilience/our-insights/deploying-agentic-ai-with-safety-and-security-a-playbook-for-technology-leaders), [enterprise security analysis](https://www.mckinsey.com/capabilities/risk-and-resilience/our-insights/securing-the-agentic-enterprise-opportunities-for-cybersecurity-providers) and [BCG data risk analysis](https://www.bcg.com/publications/2026/managing-data-risk-in-the-age-of-agentic-ai) directly. Record the retrieval date, source version, relevant IDs and review outcome in the review PR. Keep the automated failure visible until the collector succeeds.

A change to parsing rules can cause a one-time change in fingerprints. Compare the actual publication before treating any change as new guidance.

### Verify before merging

Same-repository pull requests changing the collector, source registry or research workflow run the research job with read-only repository permissions. Each PR uses a separate cache prefix and concurrency group. The scheduled job continues to use its own state. Check the coverage rows, workflow_status.json and research_review.json in the ai-security-review artifact. A later attempt should restore the preceding cache.

The collector retries a 502, 503 or 504 once unless the server specifies Retry-After. It does not retry a 403. If a consultation page fails, the error record includes a dated manual reference and a suggested review question. These references never count as live reads or overwrite fingerprints. Any missing source still fails the collection step.
