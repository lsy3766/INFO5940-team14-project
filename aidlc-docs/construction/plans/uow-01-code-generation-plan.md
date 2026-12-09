# UOW-01 Code Generation Plan

Status: Entire plan/sequence approved and steps 1–18 generated/checked. Await separate team code-artifact approval before Build and Test. No final quality acceptance inferred.

## Unit context and prerequisites

Workspace: /Users/lishuyue/Cornell/2026Fall/INFO5940/INFO5940-team14-project. Greenfield, one whole-application UOW-01; all 19 stories belong here. No dependency on another team-owned unit. Prerequisite Inception, Functional Design, NFR Requirements and NFR Design artifact approvals received. Infrastructure Design remains skipped under approved local-only scope. Next approval covers the entire generation sequence below; final generated code has its own review gate before Build and Test.

Inputs: approved requirements/stories/personas, component contracts/dependencies, unit maps, functional rules/entities/frontend and NFR QN-01–16/TS-01–12/ND-01–08/LC-01–16. All original story Given/When/Then scenarios and explicit refinements apply. Preserve one local profile, 1–10 diners, 15 slots, eligible-source floor, hard exclusions, user confirmation, exact Decimal/whole actual count, atomic linked completion, durable replay/compensation and no model commit tools. Do not reinterpret plan approval as permission for paid billing, cloud deployment or unsupported data licensing.

## Exact generation locations

All paths below are relative to the workspace root; application/config/data/tests never go under aidlc-docs.

| Area | Planned paths |
| --- | --- |
| Root configuration | pyproject.toml, requirements.txt, requirements-dev.txt, .env.example, .gitignore; never overwrite local .env |
| Composition and transport M06 | app/__init__.py, app/bootstrap.py, app/config.py, app/api.py, app/ui.py, app/api_errors.py |
| Authoritative contracts | app/contracts/__init__.py, common.py, recipes.py, inventory.py, planning.py, cooking.py, errors.py |
| Pure policies M07 | app/policies/__init__.py, identity.py, quantities.py, eligibility.py, plan_validation.py, shopping.py, cooking_guards.py |
| Cohesive persistence M10 | app/persistence/__init__.py, schema.sql, database.py, gateway.py, migrations.py |
| Capability services | app/preferences/service.py, app/inventory/service.py, app/recipes/service.py, app/recipes/cache.py, app/planning/service.py, app/cooking/service.py; __init__.py in each package |
| External adapters M09 | app/adapters/__init__.py, provider.py, public_fetch.py, recipe_parser.py |
| Agent M08 | app/orchestration/__init__.py, budget.py, tools.py, planner.py, traces.py |
| Seed acquisition and setup | scripts/acquire_recipes.py, scripts/validate_corpus.py, scripts/init_demo.py, scripts/run_local.py; data/recipes/catalog.json, data/recipes/source-manifest.json |
| Examples and PBT | tests/conftest.py; tests/strategies/{__init__,domain,commands}.py; tests/examples/{test_preferences_inventory,test_recipes_import,test_planning_shopping,test_cooking_undo,test_agent_failures}.py; tests/properties/{test_contracts_quantities,test_eligibility_cache,test_planning,test_gateway_stateful,test_tool_boundaries}.py |
| Integration/security/UI | tests/integration/{test_api,test_atomic_recovery,test_restart_backup,test_provider_budget,test_safe_fetch,test_ui_flows,test_dependencies}.py |
| Benchmark/evaluation | scripts/benchmark_local.py, scripts/evaluate_agent.py, tests/fixtures/agent-scenarios.json, tests/fixtures/source-documents/; reports/corpus-readiness.md, reports/implementation-readiness.md, reports/agent-evaluation.md |
| Local delivery/CI | .github/workflows/tests.yml, README.md, docs/PREPARATION.md; ignored local .venv/, .local/ and runtime database artifacts |
| AI-DLC code summaries only | aidlc-docs/construction/uow-01/code/{business-logic-summary,repository-summary,api-summary,frontend-summary,code-generation-summary}.md |

Brace lists above enumerate specific files, not shell commands. Source-documents contains only permitted small source fixtures named/documented when source feasibility is checked; no credential/live user data. Runtime SQLite lives in ignored .local/cooking-assistant.sqlite3, never replaces seed JSON. Persisted acquisition manifests retain truthful source terms/provenance, not invented licenses. Actual supported domains must be reviewed before inclusion. No Docker/cloud infrastructure required; local launcher/config/README are deployment artifacts for this scope.

## Dependency and contract ordering

M07 pure policies and app/contracts precede dependent modules. M10 may call M07 but never M05/M08; M01/02/03 use M07/M10, M02 may use M09; M04 uses M01/02/03/M07/M10, M05 uses M02/03/M07/M10; M08 uses read/compute M01–04/M07/M09 only. M06 calls M01–05/M08, not M09/M10. Composition wiring in bootstrap supplies interfaces without reverse service calls. No duplicate DTOs or reverse contract imports.

C10 owns profile, ingredient/recipe revisions and catalog version, inventory/global version, plan/dish revisions/permissions/annotations, preview state, cooking/compensation and request outcome storage. Its transaction couples stock/event/link/outcome. Trace/cache remain in memory; reviewed evaluation exports are separate. Exact table/index/DDL implementation follows approved domain contracts and is documented before coding if a design amendment is needed.

## Numbered generation sequence

- [x] Step 1 — Read all approved inputs and reconfirm actual filesystem/environment without reading secrets into outputs. Preserve existing docs/uncommitted work and ignored .env. Verify Python 3.12 availability, official provider SDK native-tool/cancellation/retry capabilities and safe-fetch transport feasibility from primary docs. Record results in reports/implementation-readiness.md. If a binding capability cannot be met, report and resolve before affected implementation; do not weaken design.
- [x] Step 2 — Create project/package skeleton and dependency/config manifests at listed root paths; resolve and pin mutually compatible releases in an isolated local environment. Include Hypothesis and pytest explicitly in requirements-dev.txt (PBT-09), compatible TestClient dependency and selected official SDK in manifests. Keep .env.example placeholders only, localhost defaults and ignored secrets/runtime state. Verify clean install/import, shrinking/seed/stateful capabilities; do not claim tests pass before running them.
- [x] Step 3 — Define app/contracts typed entities, immutable revision refs, Decimal strings, field validation, typed errors, user intent and bound request fingerprints. Map all planned API/tool inputs/results to the approved interface catalog. Add round-trip/boundary example/property coverage. US-01–19; P01/P02/P07/P09.
- [x] Step 4 — Implement M07 identity/quantity/eligibility/scaling/time-family validation/shopping/cooking guards. Exact normalized names, compatible conversions, disclosed precision and whole-count confirmation; sum needs then stock credit once. Generate and run isolated examples/reference properties for these pure rules. US-01/03/06–09/11–15/18; P02–P07.
- [x] Step 5 — Create schema.sql, safe versioned schema initialization/migration and operation-scoped M10 connection/gateway. Use explicit BEGIN IMMEDIATE, zero lock wait, exact quantities, revision guards, parameterization/constraints and atomic cooking/undo/outcome operations. Unknown/corrupt existing state must not auto-reset. Generate/run repository examples and stateful model/rollback/replay tests. US-02/10–17; P04/P06/P10.
- [x] Step 6 — Implement preferences/inventory services and manual confirmed edits, stable identities and nonnegative/whole count rules; add service/API-ready tests. US-01/02; P02/P04. Manual correction must not fabricate cooking/undo history.
- [x] Step 7 — Implement safe public-fetch/parser adapters and reviewed recipe service, immutable revision/archive/variant, local retrieval/coverage and 100-entry revision-keyed LRU. Enforce ten-second total/two redirects/2 MiB decoded, public-address binding, supported source checks and pasted fallback. Test hostile redirects/rebinding/oversize/slow data and cache bounds/current eligibility with fakes. US-03–05/18; P03/P07/P09.
- [x] Step 8 — Investigate permitted real source data/pages before acquisition; record exact terms/provenance, approved classifications and completeness. Acquire/curate at least 45 distinct eligible Chinese/Western recipes across all meal types in data/recipes with source manifest and validator scripts; synthetic fixtures cannot satisfy the floor. Run corpus validation and record gaps honestly. If permission/coverage cannot be established, stop affected acceptance claim and seek a concrete team source/scope decision, never manufacture metadata or authorship. US-03–06; AC-02.
- [x] Step 9 — Implement M04 plan drafts/explicit saves, exact soft permissions, replacements/skip/annotations, completed-instance-aware shopping and immutable references. No stock reservation or deduction from planning. Test all plan/revision/permission/quantity boundaries. US-06–10/16/17; P05/P07.
- [x] Step 10 — Implement M05 actual cooking preview/confirm/undo with exact actual quantities, optional explicit links and gateway atomicity. Test stale/short stock, linked edits, unlinked cooking, same-ID changed payload, successful replay after later changes and conservative once-only undo. Check all atomic records and rejected-command no effects. US-11–16; P01/P06/P10.
- [x] Step 11 — Implement M09 provider and M08 explicit allowlisted tools, shared monotonic deadline/cancellable calls, max three invocations/one revision, no failure retries/paid fallback and session-memory traces. Add fake SDK/network/clock/tool tests, tool-schema input validation and no-write-capability checks. Run a bounded real SDK text/native-tool readiness check only against the configured exact model without logging the key; record actual outcome and account/quota limitations. US-06/07/16/19; P08/P09.
- [x] Step 12 — Generate FastAPI composition/routes/error mapper for approved frontend interaction catalog. Validate bindings, request IDs and expected revisions; use C01-derived specific user action, never model boolean authority. Add TestClient examples/integration failures and confirm no UI/model direct persistence path. Produce api-summary.md including actual endpoints and typed errors. US-01–19; P01/P06/P08/P10.
- [x] Step 13 — Generate Streamlit pages/controls for preferences, inventory, source review, 15-slot planning/exception save, shopping, actual cooking and history/undo. Preserve IDs across reruns, edits create new previews, keyboard labels and waiting/final states. Use stable widget keys and labels plus stable data-testid attributes where supported; verify automation access with actual framework capabilities rather than injecting brittle hidden DOM. If a required stable selector needs an adapted approach, record it explicitly before implementation. US-01–19; P01.
- [x] Step 14 — Generate/run UI behavior tests with supported local framework tools, plus API/domain integration; keyboard/source/error/retry/confirmation walkthrough. Test cancel/navigation and repeated reruns never write; verify incomplete linked meals and unsafe undo messaging. Produce frontend-summary.md. No private traces/screenshots/keys in evidence.
- [x] Step 15 — Complete all full PBT obligations PBT-01–10: P01–P10 plus cache freshness/bounds, exact round-trip versus disclosed lossy precision, invariants/idempotency, sum/reference and stateful model comparisons after every command. Central reusable bounded domain strategies, shrinking on, reproducible seed/minimal failure, CI offline examples/properties and permanent counterexample regressions. Add tests.yml, verify manifest and CI commands locally; do not claim remote CI succeeded before it runs.
- [x] Step 16 — Generate benchmark/evaluation scripts and freeze ten scenario inputs/expected outcomes before live execution. Fixtures cover normal/boundary diners, exclusions, time/repetition permission, eligible-source shortage, shared dishes, stock shortage/shopping and provider/tool failure. Distinguish usable plan/correct domain infeasibility from quota/timeout error. Build metrics for 8/10 usefulness, all-ten hard/consent protection and at most one requested feasible revision. Full measured benchmark/live evaluation execution is reserved for Build and Test, not falsely marked complete by script creation.
- [x] Step 17 — Generate local setup/demo launcher and explicit initialization, manual stopped-app backup/restore guidance, API usage and fresh-laptop README instructions. Preserve existing team names/NetIDs/collaboration and approved scope; update preparation/upstream references with actual implementation decisions. Generate business-logic-summary.md and repository-summary.md linking real files. Verify local launch with fictional data and no auto-reset of real state; no cloud deployment.
- [x] Step 18 — Run relevant generation smoke/examples/properties/integration checks after fixes, scan for sensitive content/placeholders, compare all 19 stories/52 original scenarios and all FR/NFR/AC/QN requirements against concrete files/tests. Record actual failures/results and remaining Build and Test work in code-generation-summary.md. Update per-step/per-story checkboxes only with evidence. Present generated code at separate approval gate; do not start Build and Test or Operations without its required approval.

Steps are sequential dependency order, not separate work units. Tests run during generation catch defects; the later Build and Test stage still produces its required instructions and comprehensive actual evidence. Do not repeatedly run broad suites without a changed risk/failure. If a listed exact file requires a split/rename, update this plan with reason and review material impact before executing the departure.

## Story completion ledger — not yet implemented

Mark each story only when its behavior and corresponding generation tests are present; artifact approval is not test evidence.

- [x] US-01 — implement all original acceptance scenarios and approved refinements; steps 3/4/6/12–14, cross-cutting 15/18.
- [x] US-02 — implement all original acceptance scenarios and approved refinements; steps 5/6/12–14, cross-cutting 15/18.
- [x] US-03 — implement all original acceptance scenarios and approved refinements; steps 4/7/8/12–14, cross-cutting 15/18.
- [x] US-04 — implement all original acceptance scenarios and approved refinements; steps 7/8/12–14, cross-cutting 15/18.
- [x] US-05 — implement all original acceptance scenarios and approved refinements; steps 7/12–14, cross-cutting 15/18.
- [x] US-06 — implement all original acceptance scenarios and approved refinements; steps 4/8/9/11–14, cross-cutting 15/18.
- [x] US-07 — implement all original acceptance scenarios and approved refinements; steps 4/9/11–14, cross-cutting 15/18.
- [x] US-08 — implement all original acceptance scenarios and approved refinements; steps 4/9/12–14, cross-cutting 15/18.
- [x] US-09 — implement all original acceptance scenarios and approved refinements; steps 4/9/12–14, cross-cutting 15/18.
- [x] US-10 — implement all original acceptance scenarios and approved refinements; steps 5/9/12–14, cross-cutting 15/18.
- [x] US-11 — implement all original acceptance scenarios and approved refinements; steps 4/10/12–14, cross-cutting 15/18.
- [x] US-12 — implement all original acceptance scenarios and approved refinements; steps 5/10/12–14, cross-cutting 15/18.
- [x] US-13 — implement all original acceptance scenarios and approved refinements; steps 5/10/12–14, cross-cutting 15/18.
- [x] US-14 — implement all original acceptance scenarios and approved refinements; steps 5/10/12–14, cross-cutting 15/18.
- [x] US-15 — implement all original acceptance scenarios and approved refinements; steps 5/10/12–14, cross-cutting 15/18.
- [x] US-16 — implement all original acceptance scenarios and approved refinements; steps 9–14, cross-cutting 15/18.
- [x] US-17 — implement all original acceptance scenarios and approved refinements; steps 5/9/12–14, cross-cutting 15/18.
- [x] US-18 — implement all original acceptance scenarios and approved refinements; steps 4/7/12–14, cross-cutting 15/18.
- [x] US-19 — implement all original acceptance scenarios and approved refinements; steps 7/11–14, cross-cutting 15/18.

## Full PBT compliance plan and quality gates

PBT-01: approved component property inventory and added cache properties are mandatory inputs to steps 3–15. PBT-02: exact contract/conversion round-trips; document precision-loss oracle separately. PBT-03: all documented exclusions/quantity/stock/plan/atomic invariants. PBT-04: exact replay/normalization observable idempotence. PBT-05: independent arithmetic/aggregation/state reference models. PBT-06: generated commands including empty sequences, later stock/link edits, archive, uncertain response and repeated undo with assertion after every command. PBT-07: reusable realistic constrained domain strategies/invalid partitions. PBT-08: shrinking, logged reproducible seed/minimal example and CI commands. PBT-09: actual dev dependency manifest/configuration verification. PBT-10: named critical-path examples and retained counterexample regressions. Do not claim implemented compliance from this checklist; all remain unchecked until evidence exists.

Security/Resiliency extension sets disabled; explicit approved safety requirements still apply in every step. Property tests use no real network/credentials. No new extension opt-in inferred.

## Readiness limitations and handling

No newly unanswered product policy is identified. Technical feasibility (SDK cancellation/retries, safe connected-peer binding, pinned dependencies, source permission/corpus and local UI selector support) must be verified in named early steps and recorded honestly. Plan approval authorizes local implementation/testing/acquisition within existing permitted public-source/free-only boundaries; it does not establish legal permission, free quota or guarantee internet access. Respect system network/installation approvals if required. Ask a concentrated concrete question only when evidence exposes a substantive blocker or necessary scope change. Never silently substitute toy seed data, fake model behavior or weakened unsafe URL checking for acceptance.

## Plan approval gate

- [x] Read stage rules, approved unit/dependency/story context and completed design scope.
- [x] Specify exact target paths, eighteen ordered steps, all story mappings and full PBT/testing obligations.
- [x] Log explicit plan review request before asking for approval.
- [x] Team explicitly approves the entire Code Generation plan and generation sequence.
- [x] Execute steps 1–18 with same-interaction checkbox/state updates.
- [x] Team reviews and explicitly approves generated code before Build and Test.

Request changes, or explicitly approve this UOW-01 Code Generation plan to authorize application code, tests, local configuration and permitted data acquisition in the listed sequence. No files listed above have been created merely by writing this plan. Stop after generated-code review request; no automatic stage approval, commit/push or Operations.


## Step 1 feasibility record

Python 3.12.16 installed project-locally and ignored. Official async/manual-tools/retry and custom-transport interfaces examined. Runtime verification follows dependency pinning; if SDK cancellation or address binding fails its tests, affected implementation/acceptance stops. No provider/safety substitution. See reports/implementation-readiness.md.


## Implementation checkpoint — steps 2–7

Python 3.12 isolated dependencies pinned, typed contracts and pure rules generated. Transaction gateway, recipe/inventory/profile services, bounded cache and guarded public fetch implemented. Generation suite: 29 tests passed with seed 594014, including 20-example state machine, rollback injection at four write points, successful replay after later stock changes, quantity properties and controlled private/redirect/oversize checks. Public fetch accepts identity encoding only and blocks compressed responses rather than weakening decoded-size safety. Two initial mocked-fetch tests failed because the mock body was already consumed; corrected mock streaming, then all relevant tests passed. No live safe-source import or complete corpus/evaluation evidence yet. Cooking service scaffolding follows gateway tests but step 10 remains incomplete pending full linked-state scenarios.


## Current step 8 checkpoint

34 generation tests pass (seed 594014). Source prefilter inspected 3,013 open-corpus records: seven mechanical candidates, none Chinese; actual application eligible count zero. No acceptance floor met, no downstream steps 8–18 or story ledger auto-completed. Focused corpus-resolution question prepared; await real team route/correction-review answer before altering source handling. All fictional fixtures remain tests only.


## Step 8 route answer A — concrete batch preparation

Received and validated actual answer A; no follow-up ambiguity. Within step 8 data curation, added data/recipes/proposed-adaptations.json, data/recipes/LICENSE.md and a concrete review file aidlc-docs/construction/plans/uow-01-corpus-batch-review.md. These are review data/docs within the authorized route, not a new implementation feature or separate unit. Prepared 45 source-derived pending recipes and per-record amendments with machine-translation/attribution/change markings; canonical source facts kept separate from proposed values. No source was silently declared team-approved, no generic spoon/density conversions enabled. Step 8 checkbox stays open until explicit batch review resolves concerns and eligible validated corpus exists. Steps 9–18 remain unexecuted by this interaction.


## Batch answer ambiguity checkpoint

At 2026-12-08T23:08:11Z, batch [Answer] begins A but its statement/reason repeats the previous prepare-for-review route answer exactly. No batch approval inferred. Step 8 remains open; one focused scope clarification created at uow-01-corpus-batch-approval-clarification.md. No answers rewritten, eligible data promoted or downstream plan steps executed.


## Approved corpus and service checkpoint

Exact 45-record batch explicitly approved in chat and promoted; corpus validator passes both cuisines/all meal types. Planning service and cooking guarded workflows implemented with examples including linked completion/changed-linked undo rejection; 35 generation tests pass at this checkpoint. SDK-native-tool bounded live check started; first restricted-network attempt failed safely with no model/domain success claim. Step 11 still pending SDK/fake-budget verification.


## Contract/UI engineering refinement before page implementation

Plan drafts now carry a distinct draft_id alongside saved revision so every manual change can invalidate exact soft-permission keys without violating expected saved revision+1. This implements the approved draft-specific permission policy, not a new product choice. Native Streamlit widgets expose framework-level data-testid and stable widget keys/labels, not a supported per-widget semantic data-testid argument. Use stable named keys, labelled keyboard controls and AppTest selectors rather than brittle hidden-DOM injection; container keys supply stable scopes. Both adaptations preserve approved behavior and are recorded before page implementation.


## UI/PBT verification checkpoint

Streamlit AppTest navigates overview/preferences/cooking/import and confirms reruns/cancel do not mutate stock; initial test path was fixed to absolute. A cold first pyarrow/UI initialization exceeded a 10-second test harness wait; use a 30-second harness startup allowance with cold startup explicitly separate from warm action benchmark. This is not an increase of the two-second local action target. Corrected deprecated width usage. Added tests/properties/test_policy_invariants.py for direct decimal/exclusion invariants within step 15 test scope. Hypothesis state model now generates manual edit/cook/replay/undo sequences and checks balances/version/event count after every command. Relevant 19-test property/UI/recovery/dependency group passes; complete final suite and CI-equivalent check still pending step 18.


## Additional test-file organization within steps 15/18

Added tests/integration/test_atomic_recovery_extra.py to keep the actual process-interruption regression separate from in-process fault injection, and tests/properties/test_policy_invariants.py for pure policy properties. Shared structured strategies now cover all domain document round-trips; both stock-only and linked-plan command sequence reference models check every step. These extend listed test responsibilities without changing approved application scope or stage gates.


## Attribution display and evaluation readiness

Optional Provenance credit/history/license/changes/machine_translated fields now carry existing approved attribution data into UI/history instead of only the external source-manifest sidecar; no source or quantity decision changed. Immutable review snapshot retained. Frozen ten-scenario evaluation and benchmark scripts generated, not yet executed as final evaluation. E10 controlled provider failure is explicitly disclosed and cannot count as planning success. Full test/launch verification continues in step 18.


## Generation review gate

At 2026-12-08T23:43:33Z, all eighteen generation steps and all nineteen story implementation ledger entries complete. Final full suite 65 passed with seed 594014; approved real corpus 45, localhost launch and one actual validated fifteen-slot proposal smoke passed. Full ten-case/performance/manual/fresh-laptop acceptance remains Build and Test work. All five code summaries present; sensitive-content scan found no configured key or Chinese project text in checked files. Await explicit generated-code approval; no commit/push or next-stage execution.


## User-requested UX revision

At 2026-12-08T23:51:58Z, user requested overall card/image/direct-selection redesign and simpler flow. See uow-01-ux-revision-plan.md for authorized UI revision scope, files and explicit-empty/skip compatibility. Reopened affected contract/planning/frontend/tests/final-review steps; previous 65-test result remains historical evidence, not a pass for this revision. No new framework/provider, source changes or inventory-authority changes.

## UX revision generation evidence

Recipe-first cards, icon rail, responsive bento tiles, structural skeletons and black/white toasts implemented under the user change request. Explicit empty/manual skip compatibility added without weakening native-agent full-plan validation. Final seeded generation suite: 68 passed. Desktop/narrow browser walkthrough and real proposal waiting state checked. Revised artifacts still require explicit team approval; Build and Test has not started. See uow-01-ux-revision-plan.md.

## Recipe image/activity follow-up

All 45 approved recipes have separate generated PNG assets with unique SHA-256 hashes and recipe-ID mappings in assets/food/manifest.json. No recipe quantities/sources were changed. Category atlas reuse removed. Planning activity now renders readable ordered steps and reviewed plain-text export. Latest seeded generation suite: 69 passed; final scoped UI verification recorded in audit. Revised-code approval still pending, no Build and Test or commit/push.

Current revised implementation explicitly approved; Build and Test authorized at 2026-12-09T01:44:05Z. Earlier pending-review statements are historical checkpoints.
