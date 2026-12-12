# Link and Command Verification

[Home](./README.md) · [Adoption guide](./QUICK_START.md) · [FAQ](./FAQ.md) · [Glossary](./GLOSSARY.md)

Review date: **2026-12-12**. This record describes a bounded documentation and local-runtime review. It is not a production readiness claim or authorization to publish changes.

## Reviewed baselines

| Repository | Reviewed commit |
|---|---|
| [Starter kit](https://github.com/jk1224-23/ai-starter-kit) | `76b051e7800506d3126201f441044b7f9b2438ab` (the December 8 adoption-path baseline) |
| [Architecture](https://github.com/jk1224-23/ai-reference-architecture) | `68ba638bc5bcf80c382f310bd005dec957c46e63` |
| [Implementation](https://github.com/jk1224-23/ai-reference-implementation) | `c8159918199acb163627c12e579f819dcef770cb` |
| [AgentLens](https://github.com/jk1224-23/agentlens) | `93565faa61e381a8b2992916451171b8862bca0d` |
| [JS/TS reference](https://github.com/jk1224-23/js-reference-architecture) | `7dadcbe053f4adce4e8d1f9cc596544985ec8796` |
| [AI SDLC reference](https://github.com/jk1224-23/ai-sdlc-reference) | `b65ea2e400e80c510ea171e0c39a2437d4388fc5` |

The documentation patch is based on the starter-kit commit above. Cross-repository `main` links remain useful entry points; the SHAs record the versions inspected and must be refreshed on a later review.

## Link review

Scope: all tracked Markdown files in this starter kit, including the README, quickstart, FAQ, glossary, profile template, contributing guidance, code of conduct and this record. The review checks relative paths and heading fragments, GitHub repository/file/directory targets and external HTTP reachability. Local server addresses and clone commands are checked as runtime commands rather than public links.

The original 25 unique external URLs resolved. The adoption problem was stale ordering, scope and claims, not a discovered set of 404s. The revised documents use one core path, mark companions optional and link to the actual runnable repository.

Results: **8 Markdown files reviewed, 7 edited; 89 documentation link occurrences checked** (48 relative and 41 external), including 13 heading-fragment occurrences. All targets and fragments resolved. All **16 unique public HTTP URLs returned 200**. The loopback demo address was excluded from public-link checks and verified by the runtime checks below. `git diff --check` passed for the documentation patch.

A successful HTTP response establishes reachability at review time, not correctness of every statement on the linked page. File/fragment checks use the reviewed repository trees and Markdown headings. This review does not recursively certify companion repositories or execute their optional applications.

## Executed command checks

Commands were run from `ai-reference-implementation/reference-implementation` in a fresh virtual environment on Linux with **Python 3.12.16**. The implementation's existing CI targets **Python 3.11**; that interpreter and Windows PowerShell were not executed in this review.

| Check | Observed result |
|---|---|
| Read-only Git clone and correct working directory | Passed. |
| `python -m venv .venv` and Bash activation | Passed. |
| `python -m pip install -r requirements.txt` | Completed successfully; dependencies are unpinned upstream. |
| `python scripts/validate_tools.py` | Passed: registry schema and allowlist consistency. |
| `python -m pytest -q` | **29 passed**, one Starlette/httpx deprecation warning. |
| `python -m uvicorn api:app --host 127.0.0.1 --port 8001` | Server started and shut down cleanly. |
| `GET /health`, UI root and documented claim-status curl request | Passed: health `ok`, UI HTML served and synthetic claim lookup allowed. |
| Appeal pending → recorded approval → resubmission | Blocked while pending; synthetic case creation succeeded after approval. |
| Unknown approval ID, unauthorized claim and explicit injection example | Blocked/denied as expected. |
| Voice, unsupported member update and KB-only boundary probes | Observed confirmation/no execution, denial and placeholder response respectively. |

Key resolved packages: FastAPI 0.168.0, Uvicorn 0.56.0, pytest 9.2.0, httpx 0.29.0, PyYAML 6.0.4 and jsonschema 4.26.0. Package versions and generated IDs may differ on a later install; preserve the environment and logs when reproducing results.

The current pytest suite does not consume the golden-set or red-team JSON files. No dataset evaluation, production retrieval test, production IAM test, browser click-through or new GitHub Actions run is claimed. HTTP checks exercised the same approval API used by the UI; UI event wiring was inspected in source.

## Repeat the review after changes

1. Record each repository's current commit with `git rev-parse HEAD`; inspect the core reading order and implementation scope again.
2. Enumerate links in every tracked Markdown file. Check relative targets and heading fragments locally, then verify GitHub paths at the recorded commits and external HTTP reachability. Treat redirects, authentication failures and fragments separately from a simple HTTP success.
3. Follow the [adoption guide](./QUICK_START.md#3-run-the-local-mvp) from a clean environment. Record Python/package versions, validator and pytest output, health/API results, denial cases and approval behavior. Rerun with the CI interpreter when that is required for release evidence.
4. Run `git diff --check` on documentation changes and inspect the patch. Keep execution failures or untested steps visible in the review record.
5. Submit the reviewed change through the repository's contribution process. Verification results do not grant permission to push or merge.
