> Current status and implementation: [current baseline](../../build-and-test/current-baseline.md). Earlier dated approval-pending, future-test and publication statements below are historical snapshots, superseded by that baseline where they differ. Core human results are recorded; final team approval remains pending.

> Current acceptance scope (confirmed 2026-12-09T03:26:56.898740+00:00): Human functional acceptance is required. Dedicated keyboard testing, including a mandatory core-keyboard check within that pass, is not a release gate for this submission. Existing keyboard support is retained but not specifically verified; no keyboard-accessibility pass or certification is claimed. This supersedes earlier mandatory keyboard-acceptance wording, without rewriting historical answers or approvals. Five laptop runs and one fresh setup are team-confirmed; final team approval remains pending.

# UOW-01 Code Generation Summary and Review Gate

Historical generation-time status: code review and Build and Test had not yet occurred. Statements below separate actual generation checks from future acceptance evidence.

Recorded at 2026-12-08T23:43:33Z. Implementation and same-stage checks are complete; team code approval remains pending. The app is locally available at http://127.0.0.1:8501 when the launcher is running; API at http://127.0.0.1:8000. Start/restart using README if this session has ended.

## Actual generation evidence

- Python 3.12.16 isolated environment; pinned dependencies include official google-genai 3.8.0, Hypothesis 6.170.34 and pytest 9.2.0. Global Python unchanged.
- Final full generation command: `.venv/bin/python -m pytest tests --hypothesis-seed=594014 -q` → **65 passed in 3.87 seconds**. This suite contains examples, properties, state machines, API/UI, address-safety, atomic/restart/interruption and dependency checks. It is not the formal ten-case evaluation or a performance benchmark. A subsequent UI change only removed an opaque internal exception key from the visible label; logic and selectors unchanged.
- `python -m compileall -q app scripts tests` passed. Real corpus validator passed: 45 eligible distinct explicitly approved records, both cuisine groups, all three meal tags. Fictional tests never count toward that floor.
- Official SDK real two-call native-tool round trip passed using fictional 320 g inventory, zero domain writes. Account billing tier/continuing free quota not independently guaranteed or changed.
- Local API, recipe coverage and Streamlit health endpoints returned 200, with both services bound to 127.0.0.1.
- One actual temporary-state planning smoke after refinements returned **valid_proposal**, 15 slots, no findings, read_preferences/read_inventory/retrieve_recipes and two validate_plan results, zero saved plans and unchanged inventory; elapsed **4.332 seconds**. This is readiness evidence, not a claimed 8/10 score.
- Frozen ten-case evaluation and reproducible benchmark scripts are generated but not executed as final acceptance. E10 injected unavailability is disclosed and cannot count as planning success. No remote CI result, human keyboard completion or teammate fresh-laptop success invented.

## Failures found and corrected

Initial mocked fetch streaming setup used a consumed body; corrected mock stream construction. An initial AppTest path was relative to its test module; corrected to absolute. A cold UI/pyarrow initialization exceeded the original ten-second harness wait; the harness now separates cold initialization with a thirty-second allowance, without changing warm action target. These were recorded as failures, not hidden passing results.

The first real application proposal hit PlanningBudgetExceeded and left inventory unchanged. A later proposal surfaced meal-tag and repetition findings without saving; opaque finding IDs did not adequately locate repairs. Tool processing now accepts one complete proposal per turn, rejects redundant same-turn validations without consuming extra revisions, supplies meal-specific within-budget IDs and precise day/meal/recipe findings, and forces the native validator tool after grounded reads. Regression tests cover the batch/cap behavior. The final smoke above then passed within one requested revision. No budget, exclusion, confirmation or paid-fallback constraint was relaxed.

## Generation coverage — all 52 original scenarios retained

These rows map generated behavior and related checks. They are not 52 independently measured final acceptance passes; comprehensive Build and Test includes live/cross-flow/manual evidence still pending. All original Given/When/Then text remains unchanged.

| Scenario | Implementation | Related generation checks / remaining evidence |
| --- | --- | --- |
| US-01-AC1 | app/preferences/service.py; app/policies/plan_validation.py | tests/examples/test_preferences_inventory.py; tests/examples/test_story_workflows.py; tests/properties/test_contracts_quantities.py |
| US-01-AC2 | app/preferences/service.py; app/policies/plan_validation.py | tests/examples/test_preferences_inventory.py; tests/examples/test_story_workflows.py; tests/properties/test_contracts_quantities.py |
| US-01-AC3 | app/preferences/service.py; app/policies/plan_validation.py | tests/examples/test_preferences_inventory.py; tests/examples/test_story_workflows.py; tests/properties/test_contracts_quantities.py |
| US-02-AC1 | app/inventory/service.py; app/persistence/gateway.py | tests/examples/test_preferences_inventory.py; tests/properties/test_gateway_stateful.py |
| US-02-AC2 | app/inventory/service.py; app/persistence/gateway.py | tests/examples/test_preferences_inventory.py; tests/properties/test_gateway_stateful.py |
| US-02-AC3 | app/inventory/service.py; app/persistence/gateway.py | tests/examples/test_preferences_inventory.py; tests/properties/test_gateway_stateful.py |
| US-03-AC1 | app/recipes/service.py; scripts/validate_corpus.py | tests/examples/test_story_workflows.py; tests/properties/test_eligibility_cache.py |
| US-03-AC2 | app/recipes/service.py; scripts/validate_corpus.py | tests/examples/test_story_workflows.py; tests/properties/test_eligibility_cache.py |
| US-03-AC3 | app/recipes/service.py; scripts/validate_corpus.py | tests/examples/test_story_workflows.py; tests/properties/test_eligibility_cache.py |
| US-04-AC1 | app/adapters/public_fetch.py; app/adapters/recipe_parser.py; app/recipes/service.py | tests/integration/test_safe_fetch.py; tests/integration/test_api.py; tests/examples/test_recipes_import.py |
| US-04-AC2 | app/adapters/public_fetch.py; app/adapters/recipe_parser.py; app/recipes/service.py | tests/integration/test_safe_fetch.py; tests/integration/test_api.py; tests/examples/test_recipes_import.py |
| US-04-AC3 | app/adapters/public_fetch.py; app/adapters/recipe_parser.py; app/recipes/service.py | tests/integration/test_safe_fetch.py; tests/integration/test_api.py; tests/examples/test_recipes_import.py |
| US-05-AC1 | app/adapters/recipe_parser.py; app/ui.py | tests/examples/test_recipes_import.py; tests/integration/test_ui_flows.py |
| US-05-AC2 | app/adapters/recipe_parser.py; app/ui.py | tests/examples/test_recipes_import.py; tests/integration/test_ui_flows.py |
| US-06-AC1 | app/orchestration/planner.py; app/orchestration/tools.py; app/policies/plan_validation.py | tests/integration/test_provider_budget.py; tests/properties/test_planning.py; actual one-proposal smoke |
| US-06-AC2 | app/orchestration/planner.py; app/orchestration/tools.py; app/policies/plan_validation.py | tests/integration/test_provider_budget.py; tests/properties/test_planning.py; actual one-proposal smoke |
| US-06-AC3 | app/orchestration/planner.py; app/orchestration/tools.py; app/policies/plan_validation.py | tests/integration/test_provider_budget.py; tests/properties/test_planning.py; actual one-proposal smoke |
| US-07-AC1 | app/policies/plan_validation.py; app/ui.py | tests/examples/test_planning_shopping.py; tests/properties/test_policy_invariants.py |
| US-07-AC2 | app/policies/plan_validation.py; app/ui.py | tests/examples/test_planning_shopping.py; tests/properties/test_policy_invariants.py |
| US-07-AC3 | app/policies/plan_validation.py; app/ui.py | tests/examples/test_planning_shopping.py; tests/properties/test_policy_invariants.py |
| US-08-AC1 | app/policies/quantities.py; app/ui.py | tests/examples/test_planning_shopping.py; tests/examples/test_story_workflows.py; tests/properties/test_policy_invariants.py |
| US-08-AC2 | app/policies/quantities.py; app/ui.py | tests/examples/test_planning_shopping.py; tests/examples/test_story_workflows.py; tests/properties/test_policy_invariants.py |
| US-08-AC3 | app/policies/quantities.py; app/ui.py | tests/examples/test_planning_shopping.py; tests/examples/test_story_workflows.py; tests/properties/test_policy_invariants.py |
| US-09-AC1 | app/policies/shopping.py | tests/examples/test_planning_shopping.py; tests/properties/test_planning.py |
| US-09-AC2 | app/policies/shopping.py | tests/examples/test_planning_shopping.py; tests/properties/test_planning.py |
| US-09-AC3 | app/policies/shopping.py | tests/examples/test_planning_shopping.py; tests/properties/test_planning.py |
| US-10-AC1 | app/planning/service.py; app/persistence/gateway.py; app/ui.py | tests/examples/test_story_workflows.py; tests/integration/test_atomic_recovery.py; tests/properties/test_gateway_stateful.py |
| US-10-AC2 | app/planning/service.py; app/persistence/gateway.py; app/ui.py | tests/examples/test_story_workflows.py; tests/integration/test_atomic_recovery.py; tests/properties/test_gateway_stateful.py |
| US-10-AC3 | app/planning/service.py; app/persistence/gateway.py; app/ui.py | tests/examples/test_story_workflows.py; tests/integration/test_atomic_recovery.py; tests/properties/test_gateway_stateful.py |
| US-11-AC1 | app/cooking/service.py; app/ui.py | tests/examples/test_cooking_undo.py; tests/integration/test_ui_flows.py |
| US-11-AC2 | app/cooking/service.py; app/ui.py | tests/examples/test_cooking_undo.py; tests/integration/test_ui_flows.py |
| US-11-AC3 | app/cooking/service.py; app/ui.py | tests/examples/test_cooking_undo.py; tests/integration/test_ui_flows.py |
| US-12-AC1 | app/persistence/gateway.py; app/api.py | tests/examples/test_cooking_undo.py; tests/integration/test_api.py; tests/properties/test_gateway_stateful.py |
| US-12-AC2 | app/persistence/gateway.py; app/api.py | tests/examples/test_cooking_undo.py; tests/integration/test_api.py; tests/properties/test_gateway_stateful.py |
| US-12-AC3 | app/persistence/gateway.py; app/api.py | tests/examples/test_cooking_undo.py; tests/integration/test_api.py; tests/properties/test_gateway_stateful.py |
| US-13-AC1 | app/cooking/service.py; app/persistence/gateway.py | tests/examples/test_cooking_undo.py; tests/properties/test_gateway_stateful.py |
| US-13-AC2 | app/cooking/service.py; app/persistence/gateway.py | tests/examples/test_cooking_undo.py; tests/properties/test_gateway_stateful.py |
| US-14-AC1 | app/policies/cooking_guards.py; app/cooking/service.py | tests/examples/test_cooking_undo.py; tests/properties/test_gateway_stateful.py |
| US-14-AC2 | app/policies/cooking_guards.py; app/cooking/service.py | tests/examples/test_cooking_undo.py; tests/properties/test_gateway_stateful.py |
| US-15-AC1 | app/cooking/service.py; app/persistence/gateway.py | tests/examples/test_cooking_undo.py; tests/integration/test_atomic_recovery.py; tests/properties/test_gateway_stateful.py |
| US-15-AC2 | app/cooking/service.py; app/persistence/gateway.py | tests/examples/test_cooking_undo.py; tests/integration/test_atomic_recovery.py; tests/properties/test_gateway_stateful.py |
| US-15-AC3 | app/cooking/service.py; app/persistence/gateway.py | tests/examples/test_cooking_undo.py; tests/integration/test_atomic_recovery.py; tests/properties/test_gateway_stateful.py |
| US-16-AC1 | app/orchestration/tools.py; app/planning/service.py; app/ui.py | tests/integration/test_provider_budget.py; tests/examples/test_story_workflows.py; final live remaining-meal walkthrough pending |
| US-16-AC2 | app/orchestration/tools.py; app/planning/service.py; app/ui.py | tests/integration/test_provider_budget.py; tests/examples/test_story_workflows.py; final live remaining-meal walkthrough pending |
| US-17-AC1 | app/planning/service.py; app/ui.py | tests/examples/test_story_workflows.py; tests/examples/test_planning_shopping.py |
| US-17-AC2 | app/planning/service.py; app/ui.py | tests/examples/test_story_workflows.py; tests/examples/test_planning_shopping.py |
| US-17-AC3 | app/planning/service.py; app/ui.py | tests/examples/test_story_workflows.py; tests/examples/test_planning_shopping.py |
| US-18-AC1 | app/recipes/service.py; app/ui.py | tests/examples/test_recipes_import.py; tests/properties/test_eligibility_cache.py |
| US-18-AC2 | app/recipes/service.py; app/ui.py | tests/examples/test_recipes_import.py; tests/properties/test_eligibility_cache.py |
| US-19-AC1 | app/adapters/provider.py; app/orchestration/budget.py; app/api_errors.py | tests/integration/test_provider_budget.py; tests/examples/test_agent_failures.py; tests/properties/test_tool_boundaries.py |
| US-19-AC2 | app/adapters/provider.py; app/orchestration/budget.py; app/api_errors.py | tests/integration/test_provider_budget.py; tests/examples/test_agent_failures.py; tests/properties/test_tool_boundaries.py |
| US-19-AC3 | app/adapters/provider.py; app/orchestration/budget.py; app/api_errors.py | tests/integration/test_provider_budget.py; tests/examples/test_agent_failures.py; tests/properties/test_tool_boundaries.py |

## Requirements and quality coverage

FR-01–FR-16 map to US-01–US-19 and the unchanged Inception full matrix. NFR-01/02 are localhost SQLite and pinned Python stack; NFR-03/04 are bounded exact-model adapter and remaining latency/live evidence; NFR-05/06 typed authority/secrets/public-fetch safeguards; NFR-07 atomic durable gateway/reference models; NFR-08 full PBT evidence below; NFR-09 editable English labelled UI. AC-01–AC-05 have generation examples/properties/integration plus remaining complete walkthrough; AC-06 needs final measured benchmark/keyboard/external failure evidence, AC-07 the frozen ten-case result, AC-08 actual example/PBT configuration and future Build and Test execution instructions. QN-01–16/ND-01–08/LC-01–16 remain the design basis; no new independent unit/service added.

## PBT compliance at generation

| Rule | Evidence / disposition |
| --- | --- |
| PBT-01 | Compliant: approved P01–P10 property inventory and cache additions referenced in plan and implemented tests. Pure layout/network transport itself retains example/manual rationale. |
| PBT-02 | Compliant: generated domain document and native tool payload round-trips; compatible exact conversions. Lossy precision compared to Decimal oracle within 0.0005 g/ml rather than claimed reversible. |
| PBT-03 | Compliant: hard exclusions, serving validation, shopping nonnegative shortages, stock/link/event/version invariants and cache bound/freshness tested over generated domains. |
| PBT-04 | Compliant: normalization and exact success replay property/stateful checks; mismatched request conflicts and repeated compensation effects prevented. |
| PBT-05 | Compliant: independent sum-then-subtract, decimal ratio and command-sequence balance/version/link models compare actual results. |
| PBT-06 | Compliant: stock-only and linked-plan command sequences with edit/cook/replay/undo/skip, including empty sequences and assertions after every action; cache generated access/eviction sequences. |
| PBT-07 | Compliant: reusable quantities/recipes/documents/command strategies, realistic bounds and deliberate invalid examples. Read-only fixture use in selected pure properties documented; no shrinking disabled. |
| PBT-08 | Compliant for generated/local checks: shrinking enabled, fixed seed 594014/reproduction blobs, offline CI workflow logs seed. Remote CI has not run; full Build and Test instruction/execution remains pending. |
| PBT-09 | Compliant: Hypothesis and pytest explicitly pinned in requirements-dev.txt, installed and exercised with stateful/domain/seed/shrinking configuration. Python-only business baseline. |
| PBT-10 | Compliant: critical examples complement properties; regression examples retain atomic failure, stale/short stock, linked undo and redundant native validation cases. |

No applicable PBT blocking finding remains in generation checks. Security/Resiliency extension rule sets are disabled and skipped; explicit source/secret/confirmation/transaction requirements were enforced independently. No claim of all final quality targets met.

## Review and next gate

Review the root application/config/tests/data and the business/repository/API/frontend summaries here. Request Changes, or Continue to Next Stage to explicitly approve generated code and proceed to Build and Test. Do not mark Construction complete now. No commit/push, deployment, Operations, ten-case score, full performance result or fresh-laptop/team delivery is inferred.

## Authorized UX revision

Discover is now the recipe-first entry point: responsive bento inspiration/plan/pantry tiles, searchable/filterable image cards and View/Add/Cook actions. Primary rail destinations are Discover, My plan and Pantry; History, Manage recipes and Preferences remain accessible as secondary icons, with keyboard labels/tooltips and selected/hover/press/focus states. Rail width is 82px on desktop and 66px at the narrow breakpoint; main content uses the remainder.

My plan supports a visible five-day manual draft as well as optional AI assistance. An empty slot is not an implicit skip: save validation requires chosen dishes or explicit skip. Agent validation still requires fifteen nonempty generated slots. Selected draft demand can be previewed without saving. Actual cooking/undo confirmation and atomic stock/event/link/idempotency boundaries remain intact.

Two locally generated six-tile food atlases provide twelve illustrative categories, never represented as source photography. Only assets/food is served by the local API static mount. Source catalogue amounts/approvals are unchanged. Fixed first-party presentation code scrolls to the top on view changes; no imported/model/user JavaScript is executed.

Proposal/import requests show structural shimmer skeletons with reduced-motion support. Successful actions show rounded black/white native toasts; errors and consent findings remain persistent. Native controls retain stable widget keys and accessible labels.

Actual generation verification: 68 seeded tests passed; browser checks covered desktop/narrow layout, image delivery, raised selected rail, toast colors/corners, and skeleton visibility during a real model request. The resulting proposal stayed unsaved; temporary test draft cleared. Formal ten-case evaluation, performance and fresh-machine evidence remain future Build and Test work. Revised code approval remains pending.

## Recipe image/activity follow-up

All 45 approved recipes have separate generated PNG assets with unique SHA-256 hashes and recipe-ID mappings in assets/food/manifest.json. No recipe quantities/sources were changed. Category atlas reuse removed. Planning activity now renders readable ordered steps and reviewed plain-text export. Latest seeded generation suite: 69 passed; final scoped UI verification recorded in audit. Revised-code approval still pending, no Build and Test or commit/push.

## Historical approval and verification checkpoint

Current implementation explicitly approved, superseding older pending-code-review notes above. Build and Test automated gates passed (71 tests, service benchmark, latest full agent run 9/10 planning and 10/10 protected). Human keyboard/five-laptop acceptance and team results approval remain pending; see construction/build-and-test/build-and-test-summary.md. No Operations or commit/push.

## Current delivery and UI correction status

Core human functional walkthrough and the personal plan-save retest passed on 2026-12-09 (Danying, member-reported). Five personal laptop runs and Yuyi Long’s fresh-laptop README setup are team-confirmed. Coverage limits are retained in reports/team-acceptance.md. Final team Build and Test approval, final publication and external course delivery remain pending. Operations is not started. Dedicated keyboard testing is not required; no accessibility certification is claimed. Latest offline verification: 89 tests passed in 4.66 seconds; refreshed reports/test-results.xml. Pantry row deletion uses explicit Cancel/Delete confirmation and captured inventory version; archive success is named and shown after rerun. Existing backend contracts and domain scope are unchanged. See the current build/test baseline for authoritative status.
