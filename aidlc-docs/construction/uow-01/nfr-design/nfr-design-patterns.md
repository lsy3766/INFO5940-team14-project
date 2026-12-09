# UOW-01 NFR Design Patterns

Status: Both NFR Design artifacts explicitly approved by team; recorded at 2026-12-08T22:45:53Z. These are approved design mechanisms, not implemented patterns or passing test evidence.

## Baseline and pattern scope

Sources: [approved plan and A/B/A answers](../../plans/uow-01-nfr-design-plan.md), [quality requirements](../nfr-requirements/nfr-requirements.md), [technology decisions](../nfr-requirements/tech-stack-decisions.md), and [functional invariants](../functional-design/business-logic-model.md). Keep one local application with M01–M10. All choices below implement existing requirements; they do not add independent services, background jobs, multi-user support or cloud operations.

## ND-01 — One propagated monotonic deadline

C08 creates an absolute monotonic deadline at proposal entry: start plus 120 seconds. The same budget follows preference/stock/retrieval tools, model continuations, validation and at most one requested revision. A call counter increments before each actual provider invocation and cannot exceed three; native tool-result continuations count too. Each call has an outer deadline min(overall deadline, call start plus 60 seconds). Remaining time is recomputed before every tool/call, not reset after each step. Exhaustion rejects further work with a typed Timeout/PlanningBudgetExceeded result and never saves a draft automatically.

Use cancellable asynchronous provider/network operations with an outer cancellation scope, not just socket inactivity timeouts. Close streams/connections on cancellation and discard late responses. Disable SDK retries and do not run blocking SDK work in an abandoned thread that could keep making calls after the visible timeout. If the selected official SDK cannot satisfy bounded cancellation without hidden retry, fail the compatibility checkpoint before implementation acceptance and report the issue; do not silently substitute a provider or relax the cap. Local deterministic loops must be finite and check remaining budget between bounded work batches. No background queue continues a timed-out proposal.

A valid tool-result continuation is not a failure retry. Network/quota/access failures terminate the current attempt with explicit retry offered; a new user-triggered proposal gets a new budget. An error is not a correct domain infeasibility response for evaluation. Deadline tests use fake monotonic time plus controlled delayed/cancelled operations and verify no further calls/commit, not only an error message.

## ND-02 — Cohesive transaction gateway and prompt contention failure

C10 opens a short-lived connection per operation, owned and closed by that operation. Proposed Python 3.12 configuration uses legacy explicit transaction control with isolation_level=None, timeout=0 and explicit SQL BEGIN IMMEDIATE / COMMIT / ROLLBACK for domain writes; do not mix this with a connection mode that already implicitly opens a transaction. Enable foreign-key checks on each connection. Use the ordinary rollback-journal baseline and full synchronization; do not require WAL for the single-user workload. Verify actual journal/synchronization/runtime settings in implementation tests. Statements use parameterized values, never model-composed SQL.

The explicit zero busy wait implements answer Q3 A; also ensure no later busy_timeout setting reintroduces waiting. On busy/locked errors at begin, statement or commit, roll back if a transaction exists, close the connection, map a safe DatabaseBusy error and preserve UI inputs. No transaction/command retry loop. A commit-busy error does not mean committed success. Unexpected connection loss with uncertain outcome requires the original request-ID lookup/replay path; absence of a known success is not proof of success.

For new confirmation/undo commands, BEGIN IMMEDIATE obtains write authority before checking and modifying business state. Inside the same transaction, inspect request outcome first: exact prior successful action/fingerprint returns the stored result; a mismatched fingerprint conflicts. Otherwise revalidate original preview binding, stock version, current recipe/eligibility/exclusions, quantities and linked dish relevant revisions/states. Update all balances, global version, event/compensation, explicit linked completion/reopening and successful outcome together, then commit. On any failed guard or statement, roll back all effects. No remote call, UI input wait or service-to-service callback inside the transaction; C10 can call pure C07 guards.

Use unique request IDs and at most one compensation per original event, foreign keys and guard predicates on expected versions/revisions. Persist exact normalized decimal quantities as canonical decimal strings with validated domain checks, not SQLite REAL arithmetic. C07 performs Decimal calculations; C10 reads/checks/writes exact values under the transaction. DDL/constraints and schema initialization belong to Code Generation planning; do not infer that this document created tables.

Undo requires global stock version equal to original post-version and every linked dish equal to its recorded post-state/revision. Any later linked replacement/skip rejects the whole undo, even when stock is unchanged. Unrelated plan edits alone do not block by global plan revision. Successful exact replay precedes new guards, preventing a replay from failing merely because later stock changed. New undo requests against compensated events fail. Append history; never delete or rewrite original events.

## ND-03 — Bounded non-authoritative recipe cache

C03 owns one process-memory LRU cache with at most 100 query-result entries. This is not a limit on corpus recipes or a persistent diagnostic store. Key: normalized query, every effective retrieval filter (meal/cuisine/ingredient exclusions and ranking/pagination options if present), catalog revision and relevant profile/exclusion revision. Value: immutable result references with revision/attribution metadata from one consistent read snapshot. Cache neither raw prompts/traces nor inventory, permissions, confirmation outcomes or mutable entity objects.

Obtain current catalog/profile revisions from C10 before lookup. Recipe import/review/variant/archive and role/family/eligibility changes increment catalog revision in their save transaction; relevant profile changes increment profile revision. Old-key entries cannot satisfy a new request even if still resident. If a mutation happens during lookup/population, discard/recompute after revision comparison, or return a clearly revision-bound read result that must be refreshed before use; never claim it passed current save/confirmation guards. Recheck authoritative references at save/confirmation regardless of hit/miss. Restart/restore empties the cache. LRU eviction uses insertion/access order with bounded replacement; failures are not cached as eligible results.

Indexes support recipe IDs/revisions, reviewed tags, ingredient references and current catalog/profile revision lookup; cache is an optimization rather than safety authority. Benchmark both miss and hit paths. Properties: bound never exceeds 100, repeated same-key queries equal uncached reference results, eviction does not change meaning, revision/filter changes cannot return the old result, and cache hits never bypass current eligibility. Add these to P03/P07/P10 test obligations, not claims of completed tests.

## ND-04 — Safe public fetch with address binding

C09 accepts only reviewed supported source hosts over public HTTP(S), with no URL credentials, local paths or unsupported schemes. Design defaults to standard HTTP/HTTPS ports for the supported-source allowlist; any source requiring a different port needs an explicit reviewed allowlist update. Parse URLs canonically and validate the target hostname, IP literals and all resolved addresses, including IPv4-mapped IPv6 and reserved/private/loopback/link-local ranges. Reject ambiguous/mixed unsafe resolution rather than guessing a safe result.

The transport must connect to a validated public address while preserving the original host for HTTP Host and HTTPS certificate/SNI verification. Validate the connected peer and prevent a second uncontrolled DNS lookup from defeating validation. Disable environment-proxy inheritance for this fetch path and automatic redirects; each manual redirect repeats source/destination/address checks with the original remaining budget. Do not forward sensitive headers to redirected hosts. If the safe transport binding cannot be verified with the chosen HTTPX transport, reject URL import until it can; pasted source text remains available. A hostname pre-check alone is insufficient.

One total monotonic fetch deadline is 10 seconds across DNS/connect/TLS/redirect/download; max two redirect hops and 2 MiB decoded bytes. Incrementally enforce decoded-size bounds, including compressed input; restrict accepted content to supported HTML/JSON, with bounded parsing and no external-resource execution. Reject unsupported encodings or decompression behavior that cannot be bounded safely. Set connect/read/write/pool timeouts no greater than remaining time and enforce an outer deadline, because inactivity limits alone are not total duration limits. Close resources on error/cancel. The body ceiling applies to decoded content, not only Content-Length. Record safe typed errors and offer reviewed pasted text; never bypass eligibility/terms/provenance.

Generated source records retain missing/permission findings until explicitly reviewed. Web/model instructions cannot extend tools, alter exclusion policy, authorize writes or execute code. No live search or universal-site support introduced. Test DNS rebinding, private redirects, excessive hops, compressed oversize, slow chunking, parser failure and malicious text using controlled fakes.

## ND-05 — Explicit user intent and centralized safe errors

C01 validates typed input and derives action-specific context from a reviewed user interaction; it binds exact preview/action content, not a generic model-supplied consent boolean. C08 receives only allowlisted read/compute interfaces and no persistence commit capability. UI reruns preserve original request IDs for uncertain confirmed actions; changing reviewed content creates a new preview/ID. Disable duplicate controls for usability, but rely on C10 for correctness across refresh/restart.

Map InvalidInput, IneligibleRecipe, PermissionRequired, StalePreview, InsufficientStock, LinkedDishConflict, IdempotencyConflict, UnsafeUndo, DatabaseBusy, ImportBlocked and model/budget errors centrally to safe code/message/affected IDs/recovery. Never return raw SQL, key/header contents or provider traceback. Errors preserve entered values, identify fields and distinguish saved/unsaved/unknown-outcome states. Exclusion safety and explicit confirmation are never waived for speed or model convenience.

## ND-06 — Separate transient diagnostics from durable business history

C08 collects redacted tool names, safe summaries, findings, correlation and timings in session memory only. Do not enable provider/HTTP debug logging that persists full requests/responses or secrets. UI can inspect traces before restart; explicit reviewed exports contain only required redacted evaluation evidence. The recipe cache contains derived search results, not diagnostics. Any diagnostic resource cap must surface truncation rather than invent a complete trace; freeze evaluation evidence before restart.

C10 independently persists saved plans, immutable recipe revisions/events, compensation, stock versions and successful request outcomes. Clearing traces/cache cannot erase those records. Keys stay in ignored server-side configuration and are not echoed to users, exports, audit or repository. Use fictional demo state; imported text is untrusted. Apply sentinel-secret tests to failure/export paths. These are project requirements despite disabled generic Security/Resiliency extensions.

## ND-07 — Local restart and consistent manual restore

On clean startup, validate database/schema compatibility before mutation; incompatible/corrupt state fails safely with recovery guidance, not auto-reset. Initialize empty demo state only through explicit documented setup, not by overwriting an existing database. Interrupted writes must recover to either the committed whole operation or no operation. After a lost response, lookup/replay returns recorded success only.

Document backup with UI/API/all database users stopped and connections closed; verify the database has no pending recovery before taking a consistent snapshot. Preserve any required SQLite recovery files together if clean checkpoint/closure cannot be established; do not copy a live main file and call it a backup. Restore a verified complete snapshot while stopped, preserve a safety copy of current state and warn that all newer plan/stock/events/outcomes are replaced rather than merged. Restart clears cache/diagnostics and verifies references/integrity. No automatic backup or hardware-loss/RPO/RTO promise. Validate using fictional backup/change/restore fixtures and whole-record comparisons.

## ND-08 — Performance, test isolation and evidence

Keep pure policies independent of I/O and use short read snapshots, bounded retrieval/results and indexed reference lookups. Do not optimize via stale stock decisions, skipped guards or silent quantity rounding. Retain benchmark of at least 45 real eligible recipes, 100 stock lines, one 15-slot plan and 100 fictional events; one warmup plus 20 timed warm runs per action with median/p95/max and all outliers, cold start separately. Actual results remain pending.

Carry P01–P10 plus cache properties into Hypothesis/pytest domain/reference/stateful tests, complementary named critical examples. Test failures at every atomic write point, lock conflict, interrupted process and uncertain response. Use temporary isolated databases, fake clocks/provider/fetch and shared bounded domain strategies; no live network inside PBT. Preserve shrinking, logged reproducible seeds, CI execution and counterexample regression examples. Add Hypothesis/pytest to the actual development manifest at approved Code Generation, and verify rather than assume installation/configuration. Ten frozen actual agent scenarios and reviewed redacted tool evidence remain separate from mocked tests and prior connectivity probe.

## Quality traceability and extension disposition

| Quality requirement | Design patterns |
| --- | --- |
| QN-01/02 | ND-02/03/08 local boundaries and benchmark |
| QN-03/04 | ND-01 bounded model, cancellation and no failure retry |
| QN-05/06 | ND-02/05 atomicity, durable replay and authoritative guards |
| QN-07 | ND-02/07 restart/backup consistency |
| QN-08 | ND-02/05 typed domain guards and user authority |
| QN-09 | ND-04 safe bounded public source transport |
| QN-10/11 | ND-05/06 keys, memory diagnostics and exports |
| QN-12/13 | ND-02/03/08 capability ownership and testing |
| QN-14 | ND-05 user-visible errors/confirmation |
| QN-15/16 | ND-01/03/04/06/08 honest agent/corpus evidence |

PBT-01 inventory retained and cache properties added. PBT-02–PBT-10 implementation/test verification is N/A in NFR Design per stage applicability, with all applicable obligations carried to Code Generation/Build and Test. Actual dependency-manifest/configuration remains unverified, never labelled passed. Security/Resiliency extensions disabled and skipped; explicit QN requirements enforced. No applicable design extension finding; no running implementation compliance asserted.

## Primary references and implementation checkpoints

Engineering proposals above were checked against [Python 3.12 sqlite3 transaction configuration](https://docs.python.org/3.12/library/sqlite3.html), [SQLite transaction semantics](https://www.sqlite.org/lang_transaction.html) and [HTTPX timeout categories](https://www.python-httpx.org/advanced/timeouts/). Their documented behavior motivates explicit transaction ownership and outer deadlines; pinned SDK/transport cancellation and secure peer binding still require implementation verification. Do not replace those checks with a claim that documentation alone proves working behavior.

Await separate artifact approval. Infrastructure Design remains skipped for unchanged local scope. Next authorized stage after approval is Code Generation planning, not immediate code generation or Operations.


## Explicit artifact approval

Team selected Continue to Next Stage in direct response to both-artifact review gate; recorded at 2026-12-08T22:45:53Z. NFR Design COMPLETE. Code Generation planning authorized; code plan and implementation remain separately gated. Earlier review wording is historical, not an unrecorded approval.
