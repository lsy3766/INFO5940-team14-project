# UOW-01 Logical Quality Components

Status: Both NFR Design artifacts explicitly approved by team; recorded at 2026-12-08T22:45:53Z. These are approved design mechanisms, not implemented patterns or passing test evidence.

## Organization and dependency boundary

These are internal helpers within the existing ten capability modules, not new deployment/work units. [Design patterns](nfr-design-patterns.md) define their mechanisms; [quality requirements](../nfr-requirements/nfr-requirements.md) define acceptance. Shared input/output contracts belong in future app/contracts, never duplicated per module. UI calls services; services own orchestration; pure policies and the persistence gateway do not call back into UI/model/services. No new application directory or code is created by this document.

| ID / owner | Logical helper and input → output | Lifetime / dependencies / failure boundary |
| --- | --- | --- |
| LC-01 C01/M06 | UserActionBoundary: validated interactive request + reviewed preview/action → authorized intent or typed error | Request-local; calls capability service, no DB/provider handle. Closing view/model consent field does not authorize. ND-05. |
| LC-02 C01/M06 | ErrorPresenter and waiting/final view: safe typed result/error → English actionable display | UI session; retains form values/request ID for uncertain confirmed action, never synthesizes success. Sources, keyboard labels and exact effects visible. |
| LC-03 C08/M08 | PlanningBudget: monotonic start/deadline + counters → remaining allowance or exhausted error | One proposal only, max 120 seconds/three provider calls/one requested revision; passed to tools/adapters. Fake clock injectable. ND-01. |
| LC-04 C09/M09 | BoundedProviderAdapter: retrieved context + allowlisted tool schemas + remaining deadline → validated model turn/error | Request-local cancellable SDK calls; secrets private, retries off, per-call max min(60 seconds, remaining). No write service references; discard late output. ND-01/06. |
| LC-05 C08/M08 | ToolDispatcher: allowlisted name/typed args + read/compute capabilities → safe typed tool result | Proposal-local; invokes C02/C03/C04/C05 read computation and C07, never commits. Budget counts continuation calls; untrusted tool names cannot resolve arbitrary functions. |
| LC-06 C03/M02 | EligibleRecipeQuery and ResultCache: normalized filters + current revisions → attributed eligible references/findings | Process-memory LRU, max 100 entries, empty on restart/restore. Reads C10 revisions/records; no adapter or model retained in values. All effective filters/revisions keyed, fresh check at saves. ND-03. |
| LC-07 C09/M09 | PublicFetchGuard: supported public URL + remaining fetch budget → bounded untrusted bytes or safe rejection | One import, total 10 seconds/two redirects/2 MiB decoded. Resolver/validated-address transport and peer verification; no environment proxy/auto redirects. Close on cancel/failure. ND-04. |
| LC-08 C03/M02 | ImportEligibilityReview: untrusted parsed document + explicit corrections/source-use review → eligible immutable revision proposal or findings | Review-local; C07 validates quantities/identity/metadata, C10 saves only after explicit action. Retain truthful provenance; incomplete/unreviewed never automatic. |
| LC-09 C07/M07 | DeterministicGuards: typed snapshots/quantities/permissions → pure validated values/findings | Stateless, no network/SQL/UI/provider imports. Exclusions, decimal arithmetic, adjacent-family/time rules and relevant stock/link checks. Called again authoritatively by C10. |
| LC-10 C10/M10 | ConnectionBoundary: operation context → correctly configured isolated connection/snapshot | Operation-local; timeout=0, foreign keys, explicit transaction ownership. Never share an active connection across UI reruns or hold one across network wait. Lock failure maps promptly. ND-02. |
| LC-11 C10/M10 | AtomicCommandGateway and OutcomeLedger: authorized command + expected snapshot/fingerprint → recorded cooking/undo result or rollback error | One short BEGIN IMMEDIATE transaction; stock/event/version/linked state/outcome together. Unique request/compensation guards and exact Decimal persistence. Exact replay lookup precedes fresh guards. No service callbacks. ND-02. |
| LC-12 C06/M05 | CookingCoordinator: selection/actual use/links or event reference + user intent → preview or gateway result | Request-local; C03/C04 reads and C07 checks prepare nonmutating preview, then C10 authoritative commit. No network call needed in stock transaction; no plan auto-adjustment save. |
| LC-13 C05/M04 | PlanRevisionAndShopping: draft/save intent + snapshots → validated revision or remaining demand | Reads C02–C04 domain inputs through approved service dependencies and C07/C10; no stock reservation or deduction. Cache cannot authorize source eligibility; saved draft changes require revision guards. |
| LC-14 C08/M08 plus C01/M06 | SessionTraceCollector and reviewed export boundary: tool summaries/timings/findings → transient trace or explicitly reviewed redacted evidence | Session-memory; no automatic DB/file prompt logging. Export is explicit; no effect on immutable business history. Separate from LC-06 search cache. ND-06. |
| LC-15 C10/M10 plus setup documentation | StartupIntegrityAndManualRecovery: configured existing DB or stopped-app snapshot → verified startup/restore guidance | No background task/in-app restore feature. Never silently reset existing state; preserve complete snapshot semantics and clear derived memory on restart. ND-07. |
| LC-16 future test support | Clock/provider/fetch/gateway fixtures and reference models → isolated example/property/stateful evidence | Test-only isolated temporary state, no real credentials/network inside PBT. Generated only under approved Code Generation plan; seed/shrinking/CI and manifest obligations pending. ND-08. |

LC-13's domain inputs refer to preferences/recipes/inventory via approved C02–C04 service contracts, not calls to the C01 transport layer. C01 only initiates requests. This preserves the approved acyclic direction. LC-11 may read/write linked planned-instance records directly within the cohesive gateway; it does not call C05 from a transaction.

## End-to-end interaction narratives

Planning: LC-01 validates the request → LC-03 creates budget → LC-05 reads preferences/stock and uses LC-06 for eligible retrieval → LC-04 obtains model turns under allowance → LC-09 validates/revises → LC-14 exposes safe trace → LC-02 shows final proposal. An explicit separate plan save reaches LC-13/C10 after current authoritative validation. Budget/error/cancel has no domain write.

Import: LC-01 receives supported source URL → LC-07 guards resolution, connection, redirects/time/size → LC-08 parses and lists eligibility findings → explicit reviewed save through C10 creates immutable revision and increments catalog revision. LC-06 old keys cannot satisfy a later revision. Failure offers pasted source review, never bypasses permission/completeness.

Cooking: LC-12 computes preview from current eligible recipe/stock/links and LC-09 → LC-02 shows actual amounts and before/after effects → explicit LC-01 confirmation → LC-11 atomically checks/replays/commits or rolls back → LC-02 shows recorded result. A lost response reuses original command identity; stale or altered intent needs fresh preview. Only explicitly linked instances complete.

Undo: LC-12 reads original event and current stock/linked relevant revisions → preview/explicit consent → LC-11 returns exact prior result or validates unchanged post-stock/post-link state and compensates once. Conflict/lock leaves all balances and linked states unchanged; a separate manual correction cannot falsify history.

Restart/restore: LC-15 validates consistent durable state → LC-06 empty cache and LC-14 empty diagnostics → saved plans/events/outcomes read normally. Reviewed course evaluation exports remain intentionally persisted outside transient runtime traces; workflow audit remains a distinct retained record.

## Lifetime and dependency invariants

- LC-06 may retain eligible result references across searches, but never retains stock sufficiency, user consent, prompts or network clients as authority. Catalog/profile revisions are fetched from the gateway before using a key.
- LC-03/04/05 share one remaining budget; a continuation cannot create a new 120-second clock. LC-07 keeps its own stricter ten-second import deadline where used, bounded further by any enclosing deadline.
- LC-10/11 connection lifetimes end before response rendering or any provider/fetch call. No queue/worker/cache server can issue autonomous domain writes.
- Memory helpers are derived and disposable. Durable outcomes/events/revisions belong only to C10; trace eviction/reset never deletes them.
- Test helpers inject interfaces, not private credentials or production state. Performance, exact secure fetch transport and SDK cancellation remain acceptance evidence to obtain later.

## Coverage and review boundary

All QN-01–16 are mapped in nfr-design-patterns.md; LC-01–16 implement those patterns within approved owners. No FR/story/unit outcome changes. Actual endpoint/contract/schema and dependency files must be concretized in the Code Generation plan from these definitions; no implementation file or test exists because this artifact names it.

PBT-01/P01–P10 remain the property baseline, augmented by LC-06 bounds/freshness/reference properties. PBT-02–10 execution checks N/A at this design stage, with mandatory Hypothesis dependency/configuration and examples/stateful/shrinking/seed/CI checks carried forward. Disabled Security/Resiliency extension rules skipped while explicit safeguards remain. Separate artifact approval required before Code Generation planning; no Operations.


## Explicit artifact approval

Team selected Continue to Next Stage in direct response to both-artifact review gate; recorded at 2026-12-08T22:45:53Z. NFR Design COMPLETE. Code Generation planning authorized; code plan and implementation remain separately gated. Earlier review wording is historical, not an unrecorded approval.
