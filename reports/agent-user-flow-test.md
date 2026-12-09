# AI-Executed User-Flow Test Report

**Executor:** OpenAI Codex (AI operator), not Shuyue Li or another human teammate.  
**Local test date/time:** 2026-12-09T01:32:50-05:00 (America/New_York).  
**Application commit:** 80ab2d6.  
**Environment:** Existing macOS laptop environment, project Python 3.12.16 (`.venv/bin/python`), local FastAPI/Streamlit, newly initialized temporary SQLite database with 45 approved recipes. This is not a fresh-laptop installation.

## Outcome

PASS for the browser journeys and 22 selected automated cases actually executed below. No new blocking product defect found in this bounded trial. This is not an exhaustive usability study, a human/member acceptance statement or final team approval. No application code changed.

## Actual browser walkthrough

| ID | Actions / observed result | Result |
| --- | --- | --- |
| U01 | Initial localhost request refused because app was stopped. Started the normal launcher with an isolated temporary database and initialized 45 approved recipes; Discover loaded. | PASS after normal startup; not a product crash |
| U02 | Search scrambled and submit; four matching recipe cards appeared. | PASS |
| U03 | Open Scrambled eggs in butter; inspect ingredients (4 eggs, 50 g butter, 2 g salt for base servings 2), switch Method and read instructions. | PASS |
| U04 | Add one serving to the first day's breakfast. My plan initially refused Save with 14 empty meals. Explicitly skip remaining meals, then save. Toast confirms plan saved and Pantry unchanged. | PASS |
| U05 | Open Pantry, select Other ingredient; name field appears before submission. Save fictional Agent test lentils, 125 g, successfully on first submitted form. | PASS |
| U06 | Cook selected planned dish with no eggs/butter/salt stock. Review actual amounts; confirmation disabled and numeric shortage shown. Cancel, then History contains no cooking record. | PASS |
| U07 | Add only temporary test stock through Pantry: eggs 10 count, butter 100 g, salt 10 g. Return to the planned dish; new preview allows confirmation. | PASS |
| U08 | Explicitly confirm cooking; one Cook record appears in History with Cooking recorded once toast. One serving uses 2 eggs, 25 g butter, 1 g salt. | PASS |
| U09 | Review undo and explicitly confirm once. Undo record appears while original Cook history remains. Pantry screenshot and isolated-state readback confirm eggs 10 count, butter 100 g and salt 10 g restored. | PASS |
| U10 | In a separate browser session request a varied five-day AI proposal using saved preferences. Skeleton visible while waiting. Result contains 15 dish actions and enabled Save; readable Planning activity shows reads, retrieval and All plan checks passed. Did not click Save. Readback still shows one saved manual plan and one cook/undo pair. | PASS; genuine hosted model request |

The test operator encountered two transient locator timeouts while moving between rerendered pages/select menus; inspected fresh state and retargeted successfully. No failed stock write or product exception was observed from those automation timing issues. Unused failed inspection tab was not retained as an output.

## Isolated automated checks

Command executed:

```sh
python -m pytest tests/integration/test_ui_flows.py tests/examples/test_story_workflows.py tests/examples/test_planning_shopping.py tests/examples/test_cooking_undo.py tests/integration/test_api.py --hypothesis-seed=594014 --junitxml=reports/agent-user-flow-test-results.xml -q
```

**22 passed in 3.92 seconds.** Tests use temporary fictional state and real in-process API/services, with a replaced HTTP transport in Streamlit AppTest. They cover preference save, card/manual planning, custom-ingredient first save and invalid-name recovery, readable activity, explicit import review, scaling/shopping, cooking replay, atomic failure and stale preview/undo behavior. These are separate from the real-browser actions above. No full 86-test repeat was needed for this no-code-change trial; prior full-suite evidence remains separate.

## Evidence and cleanup

- agent-user-flow-test-results.xml: this run's 22 actual case outcomes.
- agent-user-flow-state.json: sanitized readback of only the temporary plan/event counts and fictional restored balances.
- Screenshots/accessibility observations were inspected during browser operation; no persistent screenshot attachment is claimed.
- Original runtime database was not used. Browser mutations occurred only in the temporary SQLite environment; test server was stopped and its temporary directory cleaned up.
- One genuine user-triggered planner request was performed through the UI using existing backend configuration. No key displayed/exported, no billing/model change, no automatic failure retry. No full ten-scenario evaluation or performance rerun.

## What remains for the human team

Shuyue/the team must personally try the app and confirm whether the experience is acceptable, record actual member/fresh-laptop evidence, and explicitly review/approve final Build and Test results. This report may support that review but cannot fill anyone's human-test row. It does not authorize Operations, commit/push or final submission.

## Interpreter metadata correction

Corrected at 2026-12-09T18:41:38Z. The original Environment line incorrectly said Python 3.9.13. The actual browser trial was launched with `.venv/bin/python /tmp/run_cooking_user_test.py`; selected pytest checks also used `.venv/bin/python`. The temporary launcher invoked initializer/run_local using `sys.executable`, and scripts/run_local.py starts both Uvicorn and Streamlit using that same interpreter.

The original Markdown generator was run using plain `python` and inserted its own `platform.python_version()` (Anaconda 3.9.13), which was not the app runtime. Separate read-only verification confirms the project interpreter is 3.12.16 and plain system Python is 3.9.13; see [verification details](user-flow-environment-verification.json). This note preserves the incorrect original value and its cause. No original test date/result/executor, human acceptance or application behavior was changed, and the historical browser trial was not rerun for this correction.
