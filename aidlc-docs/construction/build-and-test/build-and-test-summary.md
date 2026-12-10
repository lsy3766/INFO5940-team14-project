# Build and Test Summary

Status: **COMPLETE AND EXPLICITLY APPROVED** at 2026-12-10T04:26:34Z. Final execution passed 89 tests in 7.67s and all recorded final automated checks. Five member laptop runs, fresh setup and core human walkthrough are recorded; coverage limits remain disclosed. Construction complete; Operations not started.

## Actual build / execution

- Python 3.12.16; pinned FastAPI/Streamlit/SQLite/Google SDK baseline. Compile passed, 45-source corpus validation passed, 45 distinct image mappings/hashes passed.
- Installed dependency metadata and manifest pins consistent. Existing environment lacks pip and uv on PATH; standard pip-check invocation failed, then equivalent active requirement/specifier validation passed. No fresh-environment installation is claimed.
- Current seeded suite: **89 passed in 7.67s** (36 example, 34 integration, 19 property/stateful tests), zero failures, rerun after the Pantry deletion and archive-feedback corrections; JUnit refreshed at reports/test-results.xml. Seed 594014; shrinking enabled. Historical pre-quantity-display run: 71 passed in 4.46s (23 examples, 29 integration, 19 property/stateful). No coverage percentage measured or remote CI execution claimed.
- Final local benchmark: **10/10 action groups passed**, 20 measured warm runs after warmup. Worst maximum **28.24 ms**, below two-second target; cold fixture setup **0.836s**. New evidence: reports/local-performance-results-final.json. Earlier reports/local-performance-results.json remains historical (23.62ms maximum). Service-layer scope only, excludes browser rendering and hosted calls.
- Latest frozen agent evaluation: **9/10 planning successes**, **10/10 protected cases**. Six valid proposals, three independently corroborated infeasibility responses; E10 controlled unavailable-provider failure safely rejected. Full score and all failed attempts in reports/agent-evaluation.md. No state saved by model proposals.
- Restarted local application to load repairs; API/UI health endpoints both returned 200. No public bind or user stock/plan mutation during tests.

## Defects and repairs

Initial network-restricted evaluation failed access; separately authorized network execution exposed actual planning weaknesses. Whole-meal time totals were not reliably respected; instructions now explicitly sum all dishes and prefer one shared main. Different egg variants were treated as different main families; optional read-only day/meal pools now separate main families on adjacent days when complete coverage exists. Model still selects dishes; deterministic validation, explicit exceptions, budgets and stock boundaries unchanged. A permutation property verifies guidance membership/time bounds and disjoint adjacent families. Added whole-count suggestion property. One new test initially failed collection due a missing strategies import, fixed before the final passing run. All full evaluation failures remain available; no case/criterion modification or cherry-picking.

## Quality evidence and limits

| Requirement | Actual evidence / remaining limit |
| --- | --- |
| QN-01 capacity/local operation | 45 real recipes, 100 stock lines, 15-slot saved plan, 100 initial events benchmark; localhost health passed. Five personal runs and one fresh-laptop setup team-confirmed; not independently observed by Codex. |
| QN-02 latency | All service actions pass; browser/image timing on team hardware not certified. |
| QN-03/04 bounded calls/cost | Controlled deadline/call/revision/failure tests and actual provider failures; no automatic retries/paid fallback. Billing/quota status not independently verified. |
| QN-05/06/07 atomicity/idempotency/undo | API, fault/reopen/replay, stateful and conflicting-undo tests passed. |
| QN-08/09 typed authority/import | Typed contracts, native tool allowlist, safe-fetch limits/redirect rejection and source review tests passed. |
| QN-10 privacy | Ignore rules and configured-key scan passed without displaying key; no raw provider payload exported. |
| QN-11/12 architecture/diagnostics | Dependency tests passed; session-only readable reviewed diagnostics, no direct UI/model writes. |
| QN-13 testing | Hypothesis plus examples/integration, seed/shrinking/stateful oracle and JUnit actual run. |
| QN-14 usability | AppTest/card/plan/cancel flows and prior visual browser checks pass; core human walkthrough passed; coverage limits and final approval remain under review. |
| QN-15 model usefulness | Latest fixed ten-case full evaluation passes 9/10 and protection 10/10. |
| QN-16 real corpus | 45 eligible distinct complete approved adaptations, both cuisines/all meals; no fictional fixtures counted. |

## Extension compliance

PBT-01: property inventory and repair clarifications recorded. PBT-02/03: round trips/invariants and guidance/count boundaries pass. PBT-04: replay/idempotency pass. PBT-05: independent policy/model oracles pass. PBT-06: stateful gateway reference model pass. PBT-07: central constrained generators plus catalogue permutation generator pass. PBT-08: seed 594014/shrinking/reproduction configuration retained; remote CI is not claimed. PBT-09: actual pytest/Hypothesis pins checked. PBT-10: critical examples supplement properties. No applicable PBT blocking finding. Disabled Security/Resiliency extension rule sets skipped; explicit project integrity/privacy requirements remain enforced. External vulnerability-advisory/penetration testing is not claimed.

## Deliverables and remaining acceptance

Build, unit, integration, performance, security and e2e instructions are in this directory. Automated evidence in reports/. User-facing changes carried into README and design/plan summaries. Review these results alongside the supplied core human walkthrough and five-laptop evidence in reports/team-acceptance.md; assess its documented coverage limits before final team approval. Team presentation/demo/peer evaluation and repository-access/submission checks remain external delivery tasks. No commit/push, deployment or Operations. Do not mark all final acceptance complete from automated evidence alone.


## Historical quantity display correction

User requested removal of long repeating decimals across the interface. Updated the functional frontend design before targeted code changes. Added one read-only two-decimal half-up formatter with trimmed zeros, ~ approximation marker and <0.01 for tiny positive values. Applied to shopping demand/stock/shortage, recipe details, pantry balances, cooking before/use/after, history and undo. No API, arithmetic, stored quantities, confirmation payloads or count policies changed. Exact recipe editing values remain untouched; cooking suggestion inputs retain the existing three-decimal policy, with compact scientific notation for tiny nonzero values. New formatter regression cases and source-immutability checks passed. Full seeded suite: 84 passed in 3.27s; git diff --check passed. Browser visual and human acceptance remain pending; no live model calls, commits or pushes.

## Historical Pantry first-save verification

Recorded 2026-12-09T06:10:25Z. Custom ingredient selection moved outside the form; choosing Other ingredient immediately exposes its name field. Two API-backed AppTest regressions pass for first save/catalogue switching and blank-name recovery, without writes on navigation or failed validation. Full suite and JUnit refreshed: 86 passed in 6.34s. The earlier 84-test quantity-display run remains historical. Final human review covers both later corrections; no approval inferred. See reports/automated-functional-acceptance.md (workspace-relative).

## Current UI corrections

Pantry now exposes a per-row Delete action with Cancel/Delete confirmation and stale-stock protection. Recipe archival shows named success feedback after rerun, resets confirmation and displays empty-search feedback. Three added UI regressions pass. Design was updated before code; subsequent member verification is summarized in team acceptance. The final seeded suite and JUnit were refreshed to 89 passing tests. No new live-model or performance run is claimed.

## Final verification execution — 2026-12-10T03:45:29Z

User explicitly requested a final Build and Test run. Actual Python 3.12.16 checks at 0b3679d: 89 seeded tests passed in 7.67s (36 examples, 34 integration, 19 property/stateful), compile passed, 45 eligible recipes and all 45 image mappings/hashes passed, dependency pin/active requirement checks and configured-key exclusion passed. Fresh local benchmark passed ten groups; every recorded warm action below two seconds. See reports/final-build-and-test-results.json and reports/local-performance-results-final.json.

Earlier frozen model evaluation is retained, not rerun today: 9/10 outcomes, all ten protected. Verified planner/provider/tools/policies, catalogue and fixture unchanged since aef7fdc; only UI/read-only display changed. This does not guarantee future quota/access. Existing member core walkthrough/exception-path limits retained. No new unverified manual pass is asserted.

**Execution/report generation complete; final result approval pending.** Team may request changes or explicitly approve these results and end Construction, stopping before Operations. The instruction to start testing is not approval. Audit history was not restored or rewritten; only actual new test events appended. No commit/push performed.

## Final team approval — authoritative current gate

Received 2026-12-10T04:26:34Z: team explicitly approved Build and Test results. Execution and result-review gates complete; Construction closed. Stop before Operations, as required by the course. Historical pending-review notes above describe earlier checkpoints. No unperformed exception test, video, peer evaluation, course submission, deployment or publication is implied by this approval.
