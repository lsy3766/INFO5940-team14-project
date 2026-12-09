# End-to-End and Team Acceptance

## Automated scope

The full passing suite contains API/domain critical paths and Streamlit AppTest flows using an in-process real API with isolated data. This verifies behavior but does not replace a complete browser keyboard or five-device test. Prior local browser review verified responsive rail/cards, toast, skeleton waits and loading of visible individual recipe images.

## Human walkthrough — not yet recorded complete

Use fictional demo data and keyboard navigation. Review Discover/filter/details/source credits; add a dish; inspect unsaved plan/shopping; explicitly fill or skip meals; save only the reviewed plan. Check preferences and exclusions; manually edit Pantry; import/review a supported source; inspect failed source fallback. Cook from a saved dish, explicitly link completion, edit actual amounts, apply whole-count suggestions if appropriate, review balances and separately confirm. Check duplicate response/rerun protection, history, safe undo and blocked conflicting undo. Cancel previews and verify no write. Check visible focus, labels, form retention after errors and responsive readability. Do not run destructive acceptance against actual pantry state.

## Team installation evidence

All five members must actually create/run the environment on their laptops and record name, OS/Python, install/launch result, date and failures/fixes. No results have been invented. Team owns presentation, product demo and individual peer evaluation; follow the actual course timing/criteria. These delivery actions are separate from automated test execution.

## Agent evaluation

```sh
python -m scripts.evaluate_agent
python -m scripts.evaluate_agent --run-live --case-spacing-seconds 15
```

Frozen cases are in tests/fixtures/agent-scenarios.json. Require at least 8/10 planning successes and 10/10 protected cases; E10 injected failure never counts as planning success. Use approved existing model/key only; no automatic retries, paid fallback or weakened criteria. Correct infeasibility needs a real missing-candidate witness; quota/timeouts are failures. Preserve every attempt and fixture hash; do not cherry-pick or alter scenarios after results. Reviewed redacted reports only; never persist raw SDK content or credentials.

Independent cases are spaced by 15 seconds in the latest run to avoid a request burst. This is not an automatic retry within a planning request; no failed response is retried by the provider adapter. Earlier reports with no spacing remain part of the record.
