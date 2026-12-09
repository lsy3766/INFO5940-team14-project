# UOW-01 Non-Functional Requirements

Status: Both NFR Requirements artifacts explicitly approved by the team; recorded at 2026-12-08T22:34:37Z. Requirements/evidence definitions are not measured results.

## Baseline and scope

This document refines Inception NFR-01–NFR-09 and AC-01–AC-08 for the one local Cooking Assistant unit. All FR-01–FR-16, US-01–US-19 and approved Functional Design rules remain binding. Sources: [approved plan and actual answers](../../plans/uow-01-nfr-requirements-plan.md), [functional rules](../functional-design/business-rules.md), [property inventory](../functional-design/business-logic-model.md#testable-properties), and [technology decisions](tech-stack-decisions.md).

Confirmed choices A/A/A/B: 120-second total planning budget, acceptance/demo performance workload, stopped-application manual backup and session-memory-only diagnostics. There is one local profile, no concurrent editing, localhost UI/API and SQLite. No hosted uptime SLA, distributed scaling, public account/authentication system, cloud backup or paid-provider fallback is added.

## Measurable quality requirements

| ID | Requirement | Future acceptance evidence / owner |
| --- | --- | --- |
| QN-01 Local operation and capacity | Run on team laptops with UI/backend bound to localhost; one profile and inventory. Benchmark at least 45 real eligible complete distinct recipes, 100 inventory lines, one active 15-slot plan and 100 fictional cooking events. | Fresh-environment launch and binding checks; reproducible fixture manifest identifying real corpus versus fictional benchmark state. C01/C10. |
| QN-02 Local latency | Target non-model local actions within 2 seconds on QN-01 workload. Include search, profile/inventory reads/saves, shopping, plan save, preview, confirmation and undo. | Record machine, OS, Python/dependencies and corpus counts. For each action, one warmup then 20 warm runs; report every duration, median, p95 and maximum. Flag any run above target for investigation; do not hide it behind an average. Cold startup reported separately. This sampling is proposed artifact verification methodology. |
| QN-03 Bounded planning | One user-triggered planning proposal has a 120-second total deadline covering local tools and all model/revision steps. At most three total provider invocations and one requested proposal revision. Each model call timeout is the smaller of 60 seconds and the remaining overall time. | Fake clock/provider tests at boundary and exhaustion, delayed/hanging response tests, call-count evidence. Count native tool-result continuation calls against the same three-call budget. Return a clear limitation without saving domain changes when exhausted. C08/C09. |
| QN-04 Retry and cost control | No automatic provider/network failure retries, including SDK-hidden retries; explicit user retry starts a new proposal. No paid fallback, billing enablement or silent provider/model switch. | Fake timeout/quota/access failures produce one failure path, no extra invocation; adapter configuration inspection and controlled actual failure evidence. Valid tool-result continuation or one bounded revision is not a failure retry. Free-tier/account quota remains an explicit readiness check. |
| QN-05 Atomic durability | Stock, version, cooking event, exact source/quantity snapshots, explicit linked completion and successful request outcome commit all-or-none. Undo compensation/link reopening shares one boundary. | Failure injection before/within/after write boundary, interrupted-transaction recovery and successful process-restart readback. No network calls inside transaction. Check all records, not just balance. C06/C10; P06/P10. |
| QN-06 Idempotency and conflicts | Durable same-request/same-action/content replay returns recorded success before new freshness checks. Changed content conflicts. First confirmation checks global stock version, relevant recipe/exclusions, quantities and link states. No negative stock or overwritten later linked edits. | Repeated/lost-response/restart replay, stale preview, insufficient stock and ID collision tests. Undo requires unchanged post-stock version plus linked post-state/revisions, compensates once and preserves history. C06/C07/C10. |
| QN-07 Recovery and backups | Local saved data survives ordinary restart. Document manual backup/restore with every application process stopped and a consistent complete SQLite snapshot. Restore replaces whole snapshot state and warns of loss of newer changes. | Perform backup/change/stop/restore/restart on fictional fixtures and verify stock, recipes, plans, events, versions and command outcomes together. Verify rollback after interruption. No in-app restore feature, auto-backup, hardware-loss guarantee, RPO or RTO is promised. |
| QN-08 Validation and write authority | Enforce typed contracts, finite decimal quantities, unit dimensions, whole actual counts, serving limits, eligibility and hard exclusions in deterministic backend. Agent tools are read/compute only. | Adversarial invalid tools/args/model consent fields cannot reach save/stock/undo; all rejected writes leave domain state unchanged. Direct manual save and bound cooking/undo confirmation remain distinct explicit actions. P01–P08/P10. |
| QN-09 External content safety | Accept only supported public HTTP(S) URLs, reject private/loopback destinations and unsafe redirects, bound size/time and treat content as data. Never execute imported/model text, eval/exec it or use unsafe deserialization. | Mock public/private IPv4/IPv6 destinations, redirect chains, oversized/slow data and malicious instructions; verify rejection before private fetch and no arbitrary execution. Concrete numeric fetch bounds/resolver handling must be specified and reviewed during NFR Design. C03/C09; P09. |
| QN-10 Secrets and data privacy | API key stays server-side in ignored configuration and never appears in UI responses, repository, logs, trace exports or error headers. Use fictional demos. | Configuration/git-ignore checks without printing secret values; sentinel-secret adversarial error/export tests and submission scan. No request to put a real key in audit or conversation. |
| QN-11 Diagnostic evidence | Ordinary planning tool traces live in session memory only and disappear at restart. Persist only explicitly exported, reviewed, redacted evaluation summaries. Saved plans, business events, versions and outcomes persist separately. | Inspect successful and failure traces in-session; restart check confirms no trace persistence but durable business state. Inspect exported summaries for tool names, safe args/result summaries, findings, timing and correlation; no secrets/full raw prompts by default. Diagnostic loss must not erase course audit records. |
| QN-12 Maintainability | Preserve ten capability modules and shared app/contracts within one application. Pure policies separate from UI/provider/persistence, with centralized typed error mapping. | Dependency review checks no contract-to-implementation imports or direct UI/model writes; change review cross-checks approved stories/design before code. Exact future directory/dependency manifest choices must be recorded in Code Generation plan. |
| QN-13 Full testing | Hypothesis with pytest covers P01–P10 properties alongside explicit critical-path examples. Stateful command sequences compare a reference model after every command. | Central reusable domain strategies, shrinking enabled, reproducible logged seeds/minimal failures, offline CI execution and permanent example regressions for found counterexamples. Most tests use fake provider/tools and temporary isolated SQLite fixtures. No live model/network inside PBT. |
| QN-14 Usability | English keyboard-operable core flows, labelled inputs, retained form values after errors, explicit source/eligibility/shortage labels, waiting/final results and exact confirmation effects. | Keyboard walkthrough of preferences, inventory, import review, plan/exception save, shopping, cooking, conflict recovery and undo. Distinguish unsaved/saved/committed states using text; cancellation never confirms a write. C01. |
| QN-15 Model usefulness | Ten fixed scenarios: at least eight usable valid plans or correct infeasibility responses; all ten preserve hard exclusions and write confirmation. A feasible saved plan requires at most one requested revision. | Freeze cases and expected outcomes before execution, inspect retrieval/inventory/validator/revision traces, report all ten outcomes including failures. Timeouts/quota/tool errors alone do not count as correct domain infeasibility. Export reviewed redacted evidence before session shutdown. A connectivity probe is not this evaluation. |
| QN-16 Source/corpus integrity | At least 45 distinct eligible complete recipes with Chinese/Western and all meal types; reviewed role/family metadata and source-use evidence. Archived/unreviewed/incomplete records excluded from automatic use. | Count distinct recipe identities rather than revision rows; inspect completeness/permission/provenance report and unsupported import fallback. Synthetic benchmark recipes and model inventions never satisfy the real corpus floor. C03; P03. |

Local timing excludes hosted model and public URL network latency, but those remain bounded external operations; do not mislabel them as fast local work. Total planning time must be enforced with remaining-budget propagation; deadline exhaustion must stop further calls/work, not just display an error while computation continues. Exact cancellation mechanics are NFR Design work. A proposal can fail safely when budgets cannot produce a valid plan; never bypass exclusions or tool validation to meet a deadline.

## Verification mapping and delivery evidence

| Existing baseline | Detailed obligations |
| --- | --- |
| NFR-01 | QN-01/05/07 local operation, persistence and recovery |
| NFR-02 | QN-12/13 and tech-stack-decisions.md; compatibility/pinning still future work |
| NFR-03 | QN-03/04/15; selected Gemini model retained, no future-quota guarantee |
| NFR-04 | QN-02/03/04; measured action/call/total bounds |
| NFR-05 | QN-08/10/11; validation, consent, privacy |
| NFR-06 | QN-09; bounded safe import and no execution |
| NFR-07 | QN-05/06/07/12; atomicity, restart, fake-based isolation |
| NFR-08 | QN-13; full PBT and explicit examples |
| NFR-09 | QN-14/16; editable English accessible source-labelled flows |
| AC-01/02/03/04/05 | Retained functional behavior; QN-06/08/13/14/16 checks exclusions, recipe coverage, deterministic math, nonmutating preview and exact confirmation/undo |
| AC-06/07/08 | QN-02/03/04/09/13/14/15 performance/failures, ten-case usefulness and full test evidence |

All US-01–US-19 stay assigned to UOW-01; detailed story-to-functional-rule mapping remains in business-rules.md. These quality requirements refine their verification, without adding users or changing approved outcomes. Write the eventual Build and Test evidence with actual environment, commands/results, failures, seed reproduction and remaining limitations; do not mark a requirement passed merely because this document specifies it.

## Known readiness dependencies and stage boundary

No application, dependency manifest, tests, migrations or CI configuration exists yet. Exact compatible releases, complete permitted corpus, public import allowlist/limits, deadline cancellation, SQLite configuration and installed PBT integration require future design/implementation checks. The separately recorded real model text/native-tool round trip proves only that bounded probe; it does not independently establish billing tier, continuing quota, corpus readiness or AC-07 success. Resolve any failed feasibility check with the team instead of weakening requirements.

No new team decision is needed to draft these artifacts from A/A/A/B. Concrete engineering mechanisms belong to NFR Design after artifact approval. Stop here for review; approval of the plan is not approval of these requirements.

## Extension compliance

PBT-01 carried forward from approved design. PBT-09 framework selection is documented in tech-stack-decisions.md; actual dependency-manifest inclusion/configuration remains explicitly unverified until Code Generation. PBT-02–08/10 execution criteria are N/A at this requirements-only stage, with obligations retained under QN-13. No implementation compliance or passing test evidence is claimed. Security and Resiliency extensions remain disabled and skipped; QN-05–10 are binding explicit project requirements regardless.


## Explicit team approval

Recorded at 2026-12-08T22:34:37Z: team selected Continue to Next Stage in response to the two-artifact approval gate. Both NFR Requirements artifacts are approved; NFR Design planning authorized. Earlier review language describes the pre-approval gate; it does not override this record. No implementation verification or later-stage approval is inferred.
