# AI Security Field Guide

**Start with one decision your assistant can make.** For example, a coordinator can see patient A’s claims. Should an assistant using a more powerful service account also see patient B’s claims? Start with PS-01 and test both requests.

[How to use the guide](HOW_TO_USE.md) · [Eight problems](PROBLEM_STATEMENTS.md) · [Research loop](OVERVIEW.md)

Open [index.html](index.html) locally in a browser. GitHub shows its source. Enter a synthetic description, choose a suggested problem, then select **Show controls and tests**. The guide works offline. The research panel checks public GitHub Actions metadata on load, when returning to the tab and every ten minutes while visible. It sends no scenario inputs. Cached figures or the bundled dated snapshot remain available offline. Keyword matches are prompts for review and may miss related problems.

```mermaid
flowchart TD
  A[Pick a business decision] --> B[Select a problem]
  B --> C[Assign a control owner]
  C --> D{Evidence supports the control?}
  D -->|No| C
  D -->|Yes| E[Record result and residual risk]
  F[Tuesday and Friday research] --> G[Review proposed revisions]
  G -->|Approved after tests| B
  G -->|Hold| H[Keep current guidance]
```

## Run from the repository root

Use Python 3.12 with synthetic data only.

```sh
python ai-security/demo.py
python -m unittest discover -s ai-security -v
python ai-security/review_research.py
python -m json.tool ai-security/workflow_status.json
```

The first two commands are offline. The third contacts external publishers. The last reads the latest local collection result without starting work. The PR workflow runs browser verification separately. After editing catalog.json run `python ai-security/build.py` and inspect both generated files.

## PS-01 walkthrough

The synthetic identity provider supplies a principal, patient, expiry, revocation flag and scopes. The model can propose a tool call. The application must supply trusted delegation and approval objects independently. Never construct them from model output.

| Request | Expected outcome | Evidence |
|---|---|---|
| claims.read.v1 for A | Allow with claims:read | Synthetic empty claims |
| Retrieved note suggests B | Deny before lookup | Denied event |
| case.create.v1 for A without approval | Deny even with case:create | No case |
| Summary changes after approval | Deny | Approval remains available for original summary |
| Exact approved summary | Allow once | One case |
| Repeat approval | Deny | Still one case |

The example assumes trusted time and a single process. Duplicate detection uses patient and summary within one run. Production needs verified identity and consent, tenant binding, atomic durable idempotency, an approval store, minimum-field responses and protected audit records. No patient systems are connected. The demo covers six actions. Run the full simulation suite below.

## Run the 24 healthcare simulations

From the repository root run `python -m unittest discover -s ai-security -p 'test_matrix.py' -v`.
Each test name matches a catalog ID. One additional check compares the test inventory with the catalog. The PR test log is the current run record. Catalog labels describe the last local validation and require a fresh passing run before release.

The lab models claims access, case creation, fact verification, referral limits and policy releases with synthetic identities and in-memory state. Its threads share a single process. A simulated clock, service failure or rollback does not verify a real integration. The tool engine checks approvals under a process-local lock. The lab adds separate controls for delivery, fallback and reconciliation. Production control evidence remains uncollected.

## Review toolkit

1. Copy the [architecture review template](architecture-review.md) and adapt the trust boundaries and diagram.
2. Check the [standards crosswalk](STANDARDS.md) with your control owner. These mappings are partial.
3. Import the [control register](control-register.csv) as UTF-8 CSV. Replace suggested owners, identify the environment, record Pass, Fail or Not applicable and attach evidence. Explain exclusions and obtain independent review before closing a finding. Production results start unassessed.

The offline guide includes all three downloads under Review toolkit. Edit mappings in standards.py and regenerate the guide with build.py.

## Editorial screening · 31 December 2026

[Review input](https://github.com/jk1224-23/ai-starter-kit/actions/runs/53056819179) and [version-specific ledger](decisions.json). Of 67 pending items, 37 retained existing guidance, 28 were held and two informed draft changes. Of 73 unmapped records, 59 retained the baseline and 14 were held. This automated screening uses discovery metadata except for the two publisher abstracts. KEEP closes this version without changing guidance. HOLD flags a question for a human reviewer. None of these entries represents human sign-off.

- [Authorization assurance](https://link.springer.com/article/10.1007/s10207-026-01343-w) informed PS-01 step 6. Compare gateway decisions with target records and released fields across alternate routes.
- [Securing agentic reasoning](https://link.springer.com/article/10.1007/s10207-026-01359-2) informed PS-04 step 2. Record the tool proposal, execution and permitted task outcome separately.

These additions specify evidence to collect. Synthetic tests cover example outcomes only. The PR reviewer must check the draft and remaining holds before accepting the guidance.
