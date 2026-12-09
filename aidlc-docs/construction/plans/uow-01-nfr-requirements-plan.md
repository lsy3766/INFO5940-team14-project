# UOW-01 NFR Requirements Plan

Status: Plan explicitly approved; both NFR artifacts generated for separate team review. Actual answers A/A/A/B preserved. Both NFR artifacts explicitly approved; NFR Requirements COMPLETE.

## Confirmed baseline — do not re-answer

One local profile, no concurrent editing, localhost UI/API, SQLite persistence, Python 3.12, venv/pip, FastAPI/Pydantic v2/Streamlit/sqlite3/HTTPX/Beautiful Soup 4/pytest/TestClient and a direct provider SDK. Hypothesis with pytest is already selected. Dependency compatibility and exact releases must be verified before pinning; this plan does not claim installed packages. Gemini Developer API gemini-3.5-flash-lite remains the free-only model; basic read-only text/native-tool connectivity passed separately, but future quotas/billing tier and full application evaluation are not independently proved. No silent paid fallback.

Retain local-action 2-second target, per-model-call 60-second timeout, at least 45 eligible complete distinct recipes, all 19 stories, ten fixed agent evaluation cases with at least 8 usable results/correct infeasibilities, and all ten protecting hard exclusions and confirmation. Full PBT, reviewed source permissions, finite decimal quantities, immutable revisions, whole-count actual use, bounded public fetch and user-confirmed atomic writes are required. No new accounts, cloud deployment, independent services, general web search or leftover inventory.

## Assessment coverage

| Category            | Existing commitment                                                                                      | Remaining assessment                                                                                             |
| ------------------- | -------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Scalability         | Single user and SQLite; no concurrent editing                                                            | Answered Q2 A: acceptance/demo benchmark; larger workload timing remains informational.                                     |
| Performance         | Local 2 seconds; each model call 60 seconds                                                              | Answered Q1 A: 120-second total, three provider calls, one revision, no automatic failure retry.                                          |
| Availability        | Local data views work without hosted model; bounded failures                                             | Answered Q3 A: restart/rollback checks plus documented stopped-app manual backup/restore.                                              |
| Security            | Ignored server-side key, fictional demos, public bounded URLs, untrusted content, no arbitrary execution | Derive verifiable safety criteria; do not reopen disabled extension opt-ins.                                     |
| Tech stack          | Existing Python stack and Hypothesis/pytest                                                              | Carry PBT-09 into tech-stack-decisions.md and later dependency manifest; verify compatibility at implementation. |
| Reliability         | Atomic stock/event/link/outcome, version guards, exactly-once replay, conservative undo                  | Translate approved design into failure-injection and restart acceptance evidence.                                |
| Maintainability     | One unit/ten capability modules/shared contracts; examples plus PBT                                      | Future CI must run offline examples/properties with shrinking and seed reproduction; no code/tests now.          |
| Usability           | English, keyboard, editable previews, waiting/final result                                               | Add measurable core-flow keyboard/error recovery checks without changing product scope.                          |
| Privacy/diagnostics | No keys logged; inspectable tool evidence                                                                | Answered Q4 B: in-memory session traces; reviewed redacted evaluation exports; independent persistent business history.                                  |

## Tasks and gates

- [x] Record explicit Functional Design artifact/refinement approval and mark that stage complete.
- [x] Read Functional Design, stage rules, active extensions and continuation scope.
- [x] Assess all eight required NFR categories and avoid repeating settled decisions.
- [x] Prepare focused open questions with meaningful options, Other and blank answer fields.
- [x] Receive all answers with a short reason and validate completeness/consistency.
- [x] Check all answers against approved design; no substantive ambiguity or conflicting requirement remains.
- [x] Obtain explicit plan approval before generation under this project's established plan gates.
- [x] Generate construction/uow-01/nfr-requirements/nfr-requirements.md with measurable requirements and verification evidence definitions.
- [x] Generate construction/uow-01/nfr-requirements/tech-stack-decisions.md, including PBT-09 selection and dependency-verification obligations.
- [x] Check upstream consistency, PBT applicability, Markdown and plan/state tracking.
- [x] Present both artifacts with a separate approval request.
- [x] Receive explicit artifact approval before NFR Design; no automatic approval or code generation.

## Question 1 — End-to-end agent waiting budget

The existing 60-second timeout applies to each model request. What overall waiting/revision policy should apply to one user-triggered planning proposal, including tools and a possible revision?

A) Total deadline 120 seconds, at most three provider calls and at most one requested proposal revision. Each call uses the smaller of 60 seconds and remaining total time. No automatic retry after provider/network failure; explicit user retry starts a new proposal. Stop on the first exhausted budget and explain it.

B) Total deadline 180 seconds with the same three-call/one-revision cap and per-call remaining-time rule. Permit at most one transient-failure retry within both budgets; no retry for quota, permission or invalid-key errors. Show a waiting indication and allow explicit user retry after failure.

X) Other (state overall deadline, provider-call cap, proposal-revision cap and retry behavior without weakening the 60-second per-call bound).

[Answer]: A — 120-second total deadline. Reason: This sets a clear upper bound on user waiting time while allowing a limited number of model and tool steps. A single requested revision is supported, but automatic retries are avoided so failures remain predictable; the user can explicitly start a new attempt.

## Question 2 — Performance acceptance workload

On what reproducible local workload should the 2-second non-model action target be assessed? Acquisition of more than the 45-recipe floor remains optional; synthetic benchmark data does not count toward eligible corpus acceptance.

A) Use the acceptance/demo workload: at least 45 actual eligible recipes, 100 inventory lines, one active 15-slot plan and 100 fictional historic cooking events. Report the laptop/environment, cold-start time separately, and repeated warm action timings. Larger workloads are reported without promising the same target.

B) Use a larger benchmark: 500 recipe records, 500 inventory lines, one active 15-slot plan and 1,000 fictional historic events. Synthetic records may supplement benchmark volume only; retain separate real 45-recipe eligibility evidence and the same timing/reporting distinction.

X) Other (state dataset sizes and what actions/runs the target covers; no fabricated measurements).

[Answer]: A — Acceptance/demo workload. Reason: This uses the minimum real eligible recipe corpus and representative local data, making the benchmark reproducible without treating synthetic data as recipe-eligibility evidence. Reporting cold-start time separately helps distinguish startup cost from normal user actions.

## Question 3 — Local recovery and backup scope

Atomic transactions already protect against partial commits. What additional local recovery capability belongs in this course implementation? No option implies cloud availability or scheduled background jobs.

A) Verify ordinary process-restart persistence and interrupted-transaction rollback, and document a manual backup/restore procedure while the application is stopped. Restoring a backup explicitly restores all state to its snapshot, with a warning about newer changes lost. No in-app backup feature or recovery SLA.

B) In addition to restart/rollback checks, provide explicit in-app local snapshot export and restore with a confirmation warning and validated snapshot format. This adds scope requiring upstream design/story refinement before implementation; no unsafe deserialization or implicit merge of histories.

X) Other (state backup behavior, restore semantics and expected data-loss/recovery limits).

[Answer]: A — Restart checks and documented manual backup. Reason: This verifies the essential local persistence and transaction-recovery behavior while keeping recovery procedures understandable and the implementation scope bounded. Requiring the application to be stopped avoids inconsistent SQLite snapshots.

## Question 4 — Diagnostic trace persistence

Inspectable tool traces are required, but they are separate from immutable business cooking/compensation history. What diagnostic content should persist locally?

A) Persist redacted structured tool names, validated argument/result summaries, timings, validator findings and correlation IDs; retain the most recent 100 planning runs. Do not persist full raw prompts/responses by default. Preserve saved plans and business history independently. Export only explicitly reviewed redacted evaluation evidence.

B) Keep normal-session diagnostic traces in memory only, visible for inspection until restart. Persist explicitly exported, reviewed and redacted evaluation summaries for the ten required scenarios. Saved plans and immutable business history still persist normally.

X) Other (state persisted fields, retention limit, evaluation evidence and privacy safeguards; never store API keys).

[Answer]: B — In-memory diagnostic traces. Reason: This allows the team to inspect tool activity during a session without retaining prompts or traces after restart. Reviewed, redacted summaries can still provide evidence for the required evaluation scenarios, while business history remains persisted independently.

## Review and extension status

All four fields need a selected option plus a short reason; answers are not approval of this plan or future artifacts. Once validated, finalize the plan for explicit approval, generate the two artifacts only after that approval, then stop for artifact approval.

PBT-01: existing approved property inventory P01–P10 carried forward. PBT-09 applies to eventual NFR Requirements completion: Hypothesis/pytest selection is settled and must be documented, with concrete manifest inclusion/compatibility verification tracked for Code Generation. No dependency installation or stage-completion compliance claim now. PBT-02–08/10 execution checks are N/A during this question step and remain mandatory later. Disabled Security/Resiliency extensions are skipped; explicit security/integrity requirements remain binding.


## Validated decisions and generation specification

| Question | Actual selection | Requirement to carry into artifacts |
| --- | --- | --- |
| Q1 | A | Overall planning deadline 120 seconds, including tools/revision; at most three provider calls total and one requested revision. Per-call timeout is min(60 seconds, remaining total budget). No automatic network/provider-failure retry; explicit user retry creates a new proposal. |
| Q2 | A | Benchmark at least 45 actual eligible complete recipes, 100 inventory lines, one active 15-slot plan and 100 fictional historic cooking events. Record machine/environment, cold startup separately and repeated warm local-action timings; synthetic volume cannot satisfy real recipe eligibility. |
| Q3 | A | Test restart persistence/interrupted-transaction rollback. Document manual stopped-application backup/restore, including whole-state snapshot restore and loss of changes after that snapshot. No in-app export/restore feature, automatic job or recovery SLA. |
| Q4 | B | Keep normal diagnostic traces in session memory only; inspect before restart. Persist only explicitly exported, reviewed redacted evaluation summaries. Saved plans, business events, versions and idempotency outcomes remain durably persisted independently. |

All four answers contain a valid option, descriptive label and reason. No blank/ambiguous answer remains. Q1 retains the existing 60-second per-model-call ceiling and one-revision evaluation constraint; its three-call budget includes every provider invocation, not three additional retries. Tool-result return calls consume that same budget. Once a budget is exhausted, report a limitation without weakening validation or claiming success. Exact deadline cancellation and bounded network behavior are implementation obligations for NFR Design, not results already measured.

Q2 defines the performance measurement workload, not new recipe-acquisition volume or a larger functional MVP. The two-second target covers non-model local actions; external recipe fetch and hosted generation have their own bounds and must not be reported as measured local computation. Specify measurement repetition/reporting details in the artifact as reviewable verification methodology.

Q3 preserves atomicity and durability but does not promise recovery from hardware loss without a user-made backup. Backup/restore instructions must account for all SQLite snapshot state and application processes; never suggest copying an actively changing database as a consistent snapshot.

Q4 does not delete business history or successful command outcomes. Privacy treatment applies to runtime diagnostic traces, not this AI-DLC audit or required course records. Export the ten fixed evaluation summaries intentionally before a restart if evidence is needed; raw secrets/prompts are not silently saved. No scope or provider switch is introduced.

## Upstream impact and current approval gate

These choices refine existing NFR-04/05/07/08 and AC-06/07/08 verification without changing FR-01–16 or any story's business outcome. Functional Design ToolTrace remains a diagnostic contract, now session-memory-only by default; its business-history/outcome entities remain persisted. Record that implementation distinction in the NFR artifacts and later NFR Design. No historic answers/approvals are rewritten and no new functionality requires a further product decision.

- [x] Preserve all four submitted answers and reasons unchanged.
- [x] Validate A/A/A/B against approved requirements, Functional Design and PBT obligations.
- [x] Finalize the plan and record its explicit approval request.
- [x] Receive explicit team plan approval.
- [x] Generate nfr-requirements.md and tech-stack-decisions.md.
- [x] Obtain separate artifact approval before NFR Design.

Request Changes, or explicitly approve this finalized NFR Requirements plan to authorize generation of the two English artifacts. Submission of answers and a request to continue are not treated as approval of this previously unreviewed finalized plan. No application or test code is generated at this gate.


## Generation result

Explicit plan approval recorded at 2026-12-08T22:32:42Z. Generated two English artifacts with QN-01–16 and TS-01–12; actual performance/installation/evaluation remains unverified. PBT-09 framework selection is specified; actual dependency-manifest/configuration verification is a recorded mandatory Code Generation obligation, not a passed installation check. Current gate: review artifacts; request changes or approve them to proceed to NFR Design. No later-stage approval inferred.


## Artifact approval received

Team explicitly selected Continue to Next Stage; recorded at 2026-12-08T22:34:37Z. Both NFR artifacts approved, stage COMPLETE. Continue NFR Design planning only; its answers/plan/artifacts remain separately gated.
