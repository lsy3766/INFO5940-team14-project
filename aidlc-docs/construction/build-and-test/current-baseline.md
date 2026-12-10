> Current gate: Build and Test explicitly approved at 2026-12-10T04:26:34Z. UOW-01/Construction complete; stop before Operations. Earlier pending statements below are historical checkpoints.

# Current Implementation and Acceptance Baseline

Updated: 2026-12-09. Baseline: local working tree based on aeae11b, including Pantry deletion and archive-feedback changes; no new commit is claimed. Earlier dated results are historical.

## Product and orchestration

One local UOW-01 uses Python 3.12, FastAPI, Streamlit and SQLite. Product model: Gemini Developer API gemini-3.5-flash-lite; no model/provider/billing change. Forty-five reviewed source-adapted recipes support both cuisines and all three meals. Local catalogue retrieval is distinct from user-triggered supported-source import.

The coordinator calls read_preferences, read_inventory and retrieve_recipes before the model request. Tools.schemas() declares those three operations plus validate_plan. The Gemini adapter restricts native model calls to validate_plan: the model selects recipe IDs and servings, submits the full 15-slot proposal, and uses deterministic feedback for at most one requested revision. Scaling and shopping aggregation are deterministic application services, not separately exposed native model tools. Optional day/meal candidate pools respect individual time budgets and separate adjacent-day main families when complete coverage exists; they are guidance, not a replacement for validation. No model tool saves plans, edits inventory, confirms cooking, imports records or undoes events.

One proposal has a 120-second total budget, at most three provider invocations and one requested revision. Each provider call has at most 60 seconds, bounded by remaining total time. User confirmations remain separate from model proposals. Existing quantity display uses compact rounded read-only values without changing stored precision.

## Evidence and scope

- Current offline suite: 89 passed in 7.67 seconds, seed 594014, rerun after the Pantry deletion and archive-feedback corrections. JUnit: reports/test-results.xml (workspace-relative). No coverage percentage asserted.
- Corpus validator rerun: 45 eligible distinct records, Chinese/Western and breakfast/lunch/dinner coverage passed.
- Earlier recorded service benchmark: 10/10 groups passed; excludes browser rendering and model latency. Not rerun here.
- Earlier frozen live agent evaluation: 9/10 outcomes, 10/10 protected; six valid proposals, three correct infeasibility outcomes, one controlled provider failure. Not rerun here. Failed attempts remain retained.
- The 84/71-test runs are historical evidence preceding the latest Pantry regressions; it is not the current suite count. Remote CI was not independently rechecked in this correction.

## Approval and remaining work

The audit entry "Code Approval / Build and Test Start" at 2026-12-09T01:44:05Z records approval of the then-current revised implementation and authorization to begin Build and Test. This does not approve later patches or final results automatically. The UI corrections have passing regression evidence and member-reported human verification.

Human functional acceptance may use the mouse; dedicated and embedded mandatory keyboard checks are excluded by the user's subsequent scope decision. Existing keyboard support is retained but not specifically verified. No accessibility certification is claimed.

Core human functional walkthrough and the personal plan-save retest passed on 2026-12-09 (Danying, member-reported). Five personal laptop runs and Yuyi Long’s fresh-laptop README setup are team-confirmed. Coverage limits are retained in reports/team-acceptance.md. Final team Build and Test approval, final publication and external course delivery remain pending. Operations is not started. Dedicated keyboard testing is not required; no accessibility certification is claimed.

Pantry custom selection now reruns outside the explicit-submit form; custom naming, first successful save and invalid-name recovery are covered. Automated AppTest evidence does not count as human acceptance.

See [Build and Test summary](build-and-test-summary.md), [human procedure](e2e-test-instructions.md), [team evidence](../../../reports/team-acceptance.md) and [audit](../../audit.md).

## Final verification update

At 2026-12-10T03:45:29Z, final verification at 0b3679d passed 89 tests/compile/corpus/media/dependencies/key-exclusion and a new ten-group service benchmark (28.24ms worst maximum). Prior model results remain separately recorded unchanged-code evidence. Current execution complete; final team result approval pending. See build-and-test-summary.md and ../../../reports/final-build-and-test-results.json.
