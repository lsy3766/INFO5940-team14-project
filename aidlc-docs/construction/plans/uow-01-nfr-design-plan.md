# UOW-01 NFR Design Plan

Status: Finalized plan explicitly approved. Both NFR Design artifacts generated for separate team review; both artifacts explicitly approved; NFR Design COMPLETE. Actual A/B/A answers preserved; no application/test code.

## Approved inputs and unchanged boundaries

Use QN-01–QN-16 and TS-01–TS-12, approved Functional Design and one UOW-01/M01–M10 structure. Retain 120-second overall planning deadline, max three provider calls/one requested revision, min(60 seconds, remaining) call timeout, no automatic provider/network retries or paid fallback, manual stopped-app backup, session-memory diagnostics, durable events/outcomes and full Hypothesis/pytest testing. No concurrent editing, cloud, login, background jobs or extra deployed services.

Planned outputs after explicit finalized-plan approval:

- construction/uow-01/nfr-design/nfr-design-patterns.md
- construction/uow-01/nfr-design/logical-components.md

These specify mechanisms rather than claiming deployed/implemented patterns. A separate artifact approval is required before Code Generation planning. Infrastructure Design remains skipped under the approved local baseline unless a new scope change justifies reassessment.

## Category assessment and targeted decisions

| Required category    | Evidence and applicability                                                                 | Open question or justified settled treatment                                                                                                                                                                                                                                                    |
| -------------------- | ------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Resilience patterns  | QN-03–07 require bounded failure, atomic rollback, durable replay and manual restore.      | Retry/deadline/backup already answered; do not ask again. Q3 resolves local database-busy handling, distinct from forbidden automatic provider retries. Design fail-closed errors and no remote calls in transactions. No circuit breaker required for a single bounded user-triggered session. |
| Scalability patterns | QN-01/02 single-user demo benchmark, no concurrent editing.                                | No distributed queues, autoscaling or replica required; those patterns are N/A for evidenced scope. Q2 clarifies caching within current local boundary.                                                                                                                                         |
| Performance patterns | QN-02–04 define workload, time targets and strict overall budget.                          | Do not reopen numerical targets. Q2 chooses cache treatment; propagate remaining time using a monotonic deadline and avoid uncancellable hidden work.                                                                                                                                           |
| Security patterns    | QN-08–11 require backend authority, safe public-fetch limits, redaction and trace privacy. | Q1 chooses concrete reviewed fetch limits; write authority, secret storage and trace retention already settled. Resolver/redirect/TLS details to be explicit in design, with real implementation verification later.                                                                            |
| Logical components   | TS-02–11 retain typed contracts, gateway, adapter, orchestrator and in-memory traces.      | Q2 determines any additional ephemeral derived cache; Q3 determines the local transaction contention/error policy. These are internal helpers, never independent services or user features.                                                                                                     |

## Plan tasks

- [x] Record explicit approval of both NFR Requirements artifacts and mark that stage complete.
- [x] Analyze approved quality requirements and all five required pattern categories.
- [x] Preserve settled policy choices and identify only three remaining bounded implementation choices.
- [x] Receive all three answers with reasons; check consistency with existing bounds/atomicity/privacy.
- [x] Check substantive ambiguity and upstream impact; none remains blocking.
- [x] Obtain explicit finalized-plan approval before artifact generation.
- [x] Generate nfr-design-patterns.md: deadline/cancellation, bounded adapter, transaction/replay/undo, safe import, privacy, local performance, recovery and test patterns with QN traceability.
- [x] Generate logical-components.md: responsibility, input/output, lifetime, dependencies and failure boundaries for each internal quality helper within C01–C10.
- [x] Carry P01–P10, PBT framework/dependency obligations and failure-injection/seed/CI evidence into design without inventing tests or installation.
- [x] Validate text/links, update state/checklists and present artifacts for separate approval.
- [x] Receive explicit NFR Design artifact approval before Code Generation plan; do not implement or start Operations.

## Question 1 — Supported public recipe fetch limits

Which bounded import policy should the design specify? These are ceilings, not promised network performance. Each redirect must be independently validated; unsupported/blocked imports retain the reviewed pasted-text fallback.

A) At most 10 seconds total per import fetch including redirects, at most two redirects, at most 2 MiB decoded response body and supported HTML/JSON content only. Reject limits safely and offer pasted source text. This favors short waits and smaller pages.

B) At most 20 seconds total, at most three redirects, at most 5 MiB decoded body with the same destination/content checks and safe pasted-text fallback. This tolerates larger/slower supported pages while remaining bounded.

X) Other (state total deadline, redirect ceiling, decoded-body size ceiling and failure behavior; no private destinations or unbounded imports).

[Answer]: A — 10-second fetch limit. Reason: A short, strict limit keeps recipe imports responsive and bounds exposure to slow or unexpectedly large pages. If an import is blocked or exceeds the limit, the user still has the reviewed pasted-text fallback.

## Question 2 — Local derived-data caching

How should read performance be supported without making stale recipe/stock/consent state authoritative?

A) Start without application-level caches: query the local database and compute derived results per request, using appropriate indexes. Optimize only when measured evidence identifies a target miss. No external cache, vector store or hidden retained prompts.

B) Add a bounded in-memory eligible-recipe search-result cache of at most 100 entries, keyed by normalized query, catalog revision and relevant preference/exclusion revision. Never cache stock/confirmation decisions, prompts or tool traces; discard on restart and recheck authoritative recipe eligibility at save/confirmation. Document invalidation and test it.

X) Other (state exactly what is cached, bound, revision/invalidation rule and why; stock/consent checks must remain authoritative).

[Answer]: B — Bounded in-memory eligible-recipe cache. Reason: Caching up to 100 search results can improve repeated local searches while catalog and preference revisions make invalidation explicit. Rechecking authoritative eligibility before saving or confirming prevents stale cached results from becoming authoritative.

## Question 3 — Local database busy/conflict handling

Even without concurrent editing, a stale UI rerun or external database lock can interrupt a write. How should the application respond? This does not add multi-user support or alter stock/version/linked-state guards.

A) Fail promptly with a clear DatabaseBusy/Conflict response, roll back the entire write, preserve the reviewed UI inputs and offer explicit retry/reload. A retry of an uncertain previously confirmed action keeps its original request ID/content; a changed intent gets a new preview/ID. No automatic command replay.

B) Allow up to 500 ms for database lock acquisition within the existing two-second local-action target, then return the same safe error/recovery. Never rerun the whole write command automatically; lock wait does not bypass guards or start remote calls inside a transaction.

X) Other (state bounded lock waiting and failure/retry policy; keep atomicity, idempotency and performance requirements).

[Answer]: A — Fail promptly on database busy/conflict. Reason: Rolling back the entire write and preserving reviewed inputs prevents partial changes. An explicit retry or reload keeps the user in control, while reusing the original request ID for an uncertain confirmed action preserves idempotency.

## Extension and validation obligations

PBT-01 property inventory is inherited. PBT-02–PBT-10 execution verification is N/A at NFR Design according to the stage table; carry all applicable implementation obligations forward, including actual dependency-manifest inclusion/configuration, shrinking/seed/CI and examples alongside stateful properties. Hypothesis selection is unchanged; no installed PBT compliance is claimed. Security/Resiliency extensions disabled and skipped; explicit QN safety/reliability controls still binding.

All three answers require an option and short reason. Answer submission is not finalized-plan or artifact approval. No source/tests/dependencies/live service checks are created at this planning gate.


## Validated decisions and design specification

| Question | Actual answer | Design commitment |
| --- | --- | --- |
| Q1 | A | Total supported-page fetch deadline 10 seconds, at most two redirects and 2 MiB decoded body; supported HTML/JSON only. Validate each destination/redirect independently. Reject safely with reviewed pasted-source fallback. |
| Q2 | B | At most 100 eligible-recipe search-result cache entries in process memory, keyed by normalized query, catalog revision and relevant preferences/exclusions revision. Recheck authoritative eligibility at save/confirmation. No stock/consent decisions, raw prompts or tool traces in this cache. |
| Q3 | A | Fail promptly on database-busy/conflict, roll back all effects, preserve reviewed UI inputs, offer explicit reload/retry. No automatic write-command replay or deliberate lock wait; uncertain confirmed intent retains original ID/content. Changed intent requires new preview/ID. |

All three actual answer fields contain one valid option, label and concrete reason. No substantive conflict with approved QN-01–16, TS-01–12 or Functional Design. No repeat question or new team selection is needed. The complete selected option applies together with its reason, not only the short answer label.

Q1 refines QN-09/TS-07 into concrete reviewed bounds. The ten-second deadline includes redirects and download work, not ten seconds per hop; bound decoded bytes to prevent compressed-size bypass. Destination validation must cover DNS resolution and the actual connected address so a second unvalidated lookup cannot bypass the public-address rule. Connection verification/TLS and remaining-time mechanics must be explicit in the generated design; unsupported destinations fail closed. When fetch is part of a bounded workflow, use the smaller remaining applicable deadline. Network import is not included in the two-second local-computation benchmark.

Q2 means 100 query-result entries, not 100 individual recipes in the library and not a new corpus limit. Preserve at least 45 real eligible distinct recipes separately. Include all effective retrieval filters in cache keys; when role/family/recipe eligibility metadata changes, increment catalog revision. Do not reuse stale results simply because an old cache entry is still in memory. Cache values are non-authoritative derived references/metadata, not conversation logs. Specify deterministic bounded eviction and test insertion/eviction, revision separation and fresh authoritative checks as engineering mechanisms subject to artifact review. This narrow cache is consistent with Q4 B from NFR Requirements: session diagnostic traces remain memory-only, with reviewed explicit evaluation exports.

Q3 distinguishes a successful exact replay from an unknown/uncommitted request. Only a durably recorded success can return success; database-busy or absent outcome must never be interpreted as a successful write. Prompt failure means no intentionally configured 500 ms lock wait; specify actual driver settings and rollback mapping in the generated design. Existing global stock/link guards still reject stale user actions, independently of database contention. No multi-user support or provider retries are introduced.

## Upstream impact and artifact scope

The cache is a bounded internal helper within existing recipe retrieval/persistence read paths, not an independent service. Add its ownership, dependency, revision/invalidation, memory lifetime and error behavior to logical-components.md. Carry cache freshness/bound properties into P03/P09/P10-related test planning where applicable without claiming tests exist. No user story outcome or application-unit boundary changes.

The two artifacts must map quality requirements to explicit deadline propagation/cancellation, typed error handling, public-fetch guard, authoritative transaction/replay/undo, derived cache, diagnostic separation, restart/manual recovery, test isolation and CI/seed obligations. Actual SDK/version compatibility, manifest inclusion, corpus acquisition and measured results remain future implementation verification. No historic answer/approval text is rewritten.

- [x] Preserve actual A/B/A answers and reasons unchanged.
- [x] Validate completeness, consistency, scope and quality traceability.
- [x] Finalize the plan and record the explicit plan approval request.
- [x] Receive explicit finalized NFR Design plan approval.
- [x] Generate nfr-design-patterns.md and logical-components.md after that approval.
- [x] Receive separate artifact approval before Code Generation planning; Infrastructure Design remains skipped under unchanged approved local scope.

Current gate: request changes, or explicitly approve this finalized NFR Design plan to authorize the two English design artifacts. Answer submission is not plan or artifact approval. No application/test code or live service call has been generated at this gate.


## Generation result and current gate

Plan explicitly approved at 2026-12-08T22:42:50Z. Both artifacts generated and statically validated; ND-01–08 map QN-01–16 and LC-01–16 stay within approved C01–C10. SQLite/HTTPX primary documentation reviewed; no installed compatibility or measured test claim. Review both artifacts; Request Changes or Continue to Next Stage to explicitly approve NFR Design and proceed to Code Generation planning. Infrastructure Design remains skipped under approved local scope.


## Artifact approval received

Recorded at 2026-12-08T22:45:53Z: both design artifacts explicitly approved. Infrastructure Design skip retained under unchanged local scope; proceed to Code Generation Part 1 plan only.
