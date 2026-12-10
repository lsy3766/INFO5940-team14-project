# End-to-End and Team Acceptance

## Automated scope

The full passing suite contains API/domain critical paths and Streamlit AppTest flows using an in-process real API with isolated data. This verifies behavior but does not replace human functional acceptance or five-device run evidence. Prior local browser review verified responsive rail/cards, toast, skeleton waits and loading of visible individual recipe images.

## Human walkthrough — core flows completed, coverage limits retained

Danying completed the core human walkthrough on 2026-12-09; see reports/team-acceptance.md for actual outcomes and checks not individually confirmed. The following procedure defines broader coverage, not a claim that every step passed. Use fictional demo data for additional checks. Mouse-based operation is acceptable; dedicated keyboard testing and embedded mandatory keyboard checks are outside this submission acceptance scope. Existing keyboard support is retained but not specifically verified. Review Discover/filter/details/source credits; add a dish; inspect unsaved plan/shopping; explicitly fill or skip meals; save only the reviewed plan. Check preferences and exclusions; manually edit Pantry; import/review a supported source; inspect failed source fallback. Cook from a saved dish, explicitly link completion, edit actual amounts, apply whole-count suggestions if appropriate, review balances and separately confirm. Check duplicate response/rerun protection, history, safe undo and blocked conflicting undo. Cancel previews and verify no write. Check labels, form retention after errors and responsive readability. Do not run destructive acceptance against actual pantry state.

## Scope and evidence

The supplied Final Project assignment requires actual Build and Test, every member running the product on their own laptop at least once, and a teammate validating README setup on a laptop where the product was not previously set up. It does not explicitly mandate a separate full keyboard walkthrough. The user has revised the earlier NFR-09 / AC-06 / QN-14 acceptance scope: keyboard testing is not a mandatory gate. Human functional testing does not establish keyboard accessibility, and no such pass is claimed. A single coordinated human functional acceptance record is sufficient for the team. Keep each member's laptop-run evidence separate and genuine.

## Team installation evidence

All five members must actually create/run the environment on their laptops and record name, OS/Python, install/launch result, date and failures/fixes. No results have been invented. Team owns presentation, product demo and individual peer evaluation; follow the actual course timing/criteria. These delivery actions are separate from automated test execution.

## Agent evaluation

```sh
python -m scripts.evaluate_agent
python -m scripts.evaluate_agent --run-live --case-spacing-seconds 15
```

Frozen cases are in tests/fixtures/agent-scenarios.json. Require at least 8/10 planning successes and 10/10 protected cases; E10 injected failure never counts as planning success. Use approved existing model/key only; no automatic retries, paid fallback or weakened criteria. Correct infeasibility needs a real missing-candidate witness; quota/timeouts are failures. Preserve every attempt and fixture hash; do not cherry-pick or alter scenarios after results. Reviewed redacted reports only; never persist raw SDK content or credentials.

Independent cases are spaced by 15 seconds in the latest run to avoid a request burst. This is not an automatic retry within a planning request; no failed response is retried by the provider adapter. Earlier reports with no spacing remain part of the record.
