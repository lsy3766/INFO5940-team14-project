# Current Implementation and Acceptance Baseline

Recorded: 2026-12-09T06:10:25Z. Current reviewed commit: 8414f4d (includes f3fa6d0 Pantry/document corrections); this follow-up updates documentation/evidence only. Earlier dated source decisions, answers, approvals and 84/71-test results remain historical.

## Product and orchestration

One local UOW-01 uses Python 3.12, FastAPI, Streamlit and SQLite. Product model: Gemini Developer API gemini-3.5-flash-lite; no model/provider/billing change. Forty-five reviewed source-adapted recipes support both cuisines and all three meals. Local catalogue retrieval is distinct from user-triggered supported-source import.

The coordinator calls read_preferences, read_inventory and retrieve_recipes before the model request. Tools.schemas() declares those three operations plus validate_plan. The Gemini adapter restricts native model calls to validate_plan: the model selects recipe IDs and servings, submits the full 15-slot proposal, and uses deterministic feedback for at most one requested revision. Scaling and shopping aggregation are deterministic application services, not separately exposed native model tools. Optional day/meal candidate pools respect individual time budgets and separate adjacent-day main families when complete coverage exists; they are guidance, not a replacement for validation. No model tool saves plans, edits inventory, confirms cooking, imports records or undoes events.

One proposal has a 120-second total budget, at most three provider invocations and one requested revision. Each provider call has at most 60 seconds, bounded by remaining total time. User confirmations remain separate from model proposals. Existing quantity display uses compact rounded read-only values without changing stored precision.

## Evidence and scope

- Current offline suite: 86 passed in 6.34 seconds, seed 594014, rerun after the Pantry correction. JUnit: reports/test-results.xml (workspace-relative). No coverage percentage asserted.
- Corpus validator rerun: 45 eligible distinct records, Chinese/Western and breakfast/lunch/dinner coverage passed.
- Earlier recorded service benchmark: 10/10 groups passed; excludes browser rendering and model latency. Not rerun here.
- Earlier frozen live agent evaluation: 9/10 outcomes, 10/10 protected; six valid proposals, three correct infeasibility outcomes, one controlled provider failure. Not rerun here. Failed attempts remain retained.
- The 84/71-test runs are historical evidence preceding the latest Pantry regressions; it is not the current suite count. Remote CI was not independently rechecked in this correction.

## Approval and remaining work

The audit entry "Code Approval / Build and Test Start" at 2026-12-09T01:44:05Z records approval of the then-current revised implementation and authorization to begin Build and Test. This does not approve later patches or final results automatically. The quantity-display and Pantry corrections have passing regression evidence and still await human review.

Human functional acceptance may use the mouse; dedicated and embedded mandatory keyboard checks are excluded by the user's subsequent scope decision. Existing keyboard support is retained but not specifically verified. No accessibility certification is claimed.

Team confirmed all five personal laptop runs and Yuyi Long fresh-laptop README setup on 2026-12-09. Pending: shared human functional acceptance, Danying’s personal plan-save retest, and final team review/approval of Build and Test. Video, public-link checks, individual peer evaluation and Canvas submission require actual external evidence. Stop before Operations. No commit or push is performed by this correction.

Pantry custom selection now reruns outside the explicit-submit form; custom naming, first successful save and invalid-name recovery are covered. Automated AppTest evidence does not count as human acceptance.

See [Build and Test summary](build-and-test-summary.md), [human procedure](e2e-test-instructions.md), [team evidence](../../../reports/team-acceptance.md) and [audit](../../audit.md).
