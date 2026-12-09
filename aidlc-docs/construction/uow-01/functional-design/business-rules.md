> Current acceptance scope (confirmed 2026-12-09T03:26:56.898740+00:00): Human functional acceptance is required. Dedicated keyboard testing, including a mandatory core-keyboard check within that pass, is not a release gate for this submission. Existing keyboard support is retained but not specifically verified; no keyboard-accessibility pass or certification is claimed. This supersedes earlier mandatory keyboard-acceptance wording, without rewriting historical answers or approvals. Five individual laptop runs, at least one fresh-laptop README setup verification, and actual team approval of Build and Test remain required and pending.

# UOW-01 Business Rules and Traceability

Status: Explicitly approved by the team; approval recorded at 2026-12-08T22:21:02Z. This is an approved design contract, not implemented behavior or passing test evidence.

## Rule catalog

Each rejection uses a typed domain failure mapped centrally by C01, or by C08 for read/compute tools. Fields include stable code, safe message, affected field/slot/ingredient IDs and recovery action; never include credentials or raw provider headers. Expected domain failures are not generic success values. Transaction guards are authoritative even after pre-validation.

| ID | Policy and guard | Failure / recovery |
| --- | --- | --- |
| BR-01 | Single local profile; integer diners 1–10; explicit per-meal overrides; defaults 15/45/45 minutes. | InvalidInput: correct fields, no save. |
| BR-02 | Stable ingredient IDs; exact normalized names only, no aliases; raw/cooked distinct. | UnresolvedIngredient: explicit user reconciliation, never guessed conversion. |
| BR-03 | Finite decimal g/kg, ml/l, count; no cross-dimension/density/household conversion. | UnsupportedUnit or InvalidQuantity: correct source/actual amount. |
| BR-04 | Review-bound mass/volume precision 0.001 g/ml; disclosed round-half-up proposal for scaling; manual excess precision rejected; whole actual/inventory count. | QuantityReviewRequired for fractional scaled counts or below-precision amounts; explicit correction then new preview. |
| BR-05 | Immutable complete reviewed source-eligible recipe revisions; required role/family metadata; archive retains history. | IneligibleRecipe: review/correct/replace; no automatic use meanwhile. |
| BR-06 | At least 45 distinct eligible complete recipes, Chinese/Western and all three meal types. | CoverageShortfall: disclose gaps; no invented content/permission. |
| BR-07 | Local keyword/ingredient/tag retrieval plus supported public-URL imports or pasted source; provenance retained; untrusted content is data. | ImportBlocked/IncompleteSource: explain and permit reviewed pasted text; no general search. |
| BR-08 | Five days, three unique meal slots/day; shared dishes with valid servings and recipe references. User skips/annotations are explicit saved resolutions. | InvalidPlan: precise slots/references to fix; never claim a partial draft is a valid generated plan. |
| BR-09 | Exclusions hard for automatic plans, variants and first cooking confirmation. | ExclusionViolation: choose compatible recipe; soft permission cannot override. |
| BR-10 | Sum all dish times; compare main-family sets on adjacent dates across every meal. | SoftConstraintViolation: propose exact explicit exception or alternative; never silently relax. |
| BR-11 | Permission binds exact violation, slots and draft revision; defaults unchanged. | PermissionRequired on any new revision/violation; obtain consent again. |
| BR-12 | Draft/preview/retrieval/shopping/cancel has zero domain stock/event/completion mutation. Direct manual save confirms its exact edit; agent proposals require explicit separate confirmation. | ConfirmationRequired; closing or model text is not consent. |
| BR-13 | Sum remaining needs per ingredient/dimension, then credit current stock once, floor shortage at zero. Exclude completed/skipped/annotation-resolved instances. | UnresolvedShoppingLine rather than false zero for unsupported quantities; recalculate after stock/plan edits. |
| BR-14 | Cooking preview binds recipe revision/eligibility, quantities, stock version, exclusions and optional links; no fixed expiry. Relevant change requires new preview. | StalePreview: reload/correct/restock and review again. |
| BR-15 | Every first confirm checks sufficient stock and exact action binding; stock/event/version/outcome and explicit linked completion commit atomically. | InsufficientStock/LinkedDishConflict: reject whole command, no partial writes. |
| BR-16 | Request ID bound to action and original confirmed content. Exact successful replay returns original result before freshness checks; changed payload conflicts. | IdempotencyConflict: do not reuse ID for a changed intent; uncertain response retries original. |
| BR-17 | Undo once, explicit preview/consent, unchanged global stock version and all linked post-cooking relevant state/revisions. | UnsafeUndo/AlreadyUndone: reject all; separate manual correction must be explicitly saved and cannot falsify history. |
| BR-18 | Allowed undo restores exact amounts and linked pre-states in one compensating transaction; original event retained. | Any failure rolls back stock, reopening and compensation. |
| BR-19 | Only explicit linked cooked instances complete; unlinked cooking never closes meals. Meal closes after every dish is completed or explicitly skipped/annotated. | LinkedDishConflict: choose current outstanding instances and rebuild preview. |
| BR-20 | Remaining-meal changes proposed, not auto-saved; leftovers/takeout annotations alone never deduct stock or create portions. | Show review/save controls; no inferred second cooking event. |
| BR-21 | Substitution requires an explicitly approved complete variant; retain lineage/family identity and recheck exclusions/units. | VariantApprovalRequired; no assumed ingredient equivalence. |
| BR-22 | Allowlisted typed read/compute tools only; bounded model calls; deterministic validation and writes outside model authority. | ToolRejected/ModelUnavailable/Timeout: honest failure, explicit retry, no paid fallback or infinite retry. |
| BR-23 | Localhost SQLite, server-side ignored secrets, fictional demos; public bounded fetch, no content/code execution; keyboard English UI. | Safe actionable error; implementation/performance verification belongs to later stages. |

## Explicit upstream refinement amendments — approved with Functional Design

Original Inception bodies, answers and historical approval timestamps remain unchanged. These additions record refinements authorized for design by the approved plan, not a new historical approval. Review them with the four Functional Design artifacts. No new module/service or provider is added.

| Baseline | Proposed refinement / acceptance addition |
| --- | --- |
| FR-02/FR-04; US-03/US-06; C03 | Reviewed main/side role and main dish-family metadata become automatic-use eligibility fields. Immutable revisions and archive retain exact historic references. Missing metadata cannot be fabricated by a model. |
| FR-08; US-06/US-07 | Adjacent-day repetition compares reviewed main families across all meals. Time sums dish estimates. Each soft permission is specific to violation/slots/draft revision; a changed draft requests fresh permission. |
| FR-10; US-08/US-09; C07 | Decimal precision and explicit whole-count confirmation apply. Shopping uses outstanding instances only; fractional count estimates are flagged and never silently rounded. |
| FR-11/FR-12; US-11/US-12/US-13; C06/C10 | No time expiry; first confirmation rechecks relevant recipe/exclusions/stock/quantities/links. Optional explicit linked completion joins the gateway atomic write set. Exact successful replay precedes stale checks. |
| FR-13; US-15/US-16; C07/C10 | Safe undo requires original post-stock version and unchanged linked post-state/revisions, otherwise whole undo rejects; successful compensation reopens only its linked instances. |
| FR-14; US-10/US-17 | Explicit dish skip/annotation resolution excludes its outstanding shopping demand but never deducts stock. |

Additional acceptance examples for review: Given 0.5 egg after scaling, when confirming cooking, then require an explicitly reviewed whole amount. Given same family appears at dinner one day and lunch the next, when validating, then flag repetition. Given unchanged stock but a replaced linked dish, when undo is confirmed, then neither restore stock nor reopen the dish. Given the original successful confirmation is retried after later stock edits, then return its original outcome with zero second effect. Given one of two dishes is linked and cooked, then only that dish completes and only the other contributes remaining demand. Given a recipe is archived, then history still shows its original revision and active automatic use is blocked.

## Complete coverage register

These references allocate design coverage, not executed acceptance tests. All 19 stories remain in UOW-01.

| Story | Primary rules | Requirement / acceptance coverage |
| --- | --- | --- |
| US-01 preferences | BR-01/09/11 | FR-01/08; AC-01 |
| US-02 inventory | BR-02/03/04/12/23 | FR-06/10; NFR-05/07; AC-04 |
| US-03 search | BR-05/06/07 | FR-02/03/04/05; AC-02 |
| US-04 public import | BR-05/07/23 | FR-02/04/05; NFR-05/06; AC-02 |
| US-05 pasted fallback | BR-05/07 | FR-04/05/16; AC-02/06 |
| US-06 generate | BR-01/05/08/09/10/22 | FR-07/08/15; AC-01/07 |
| US-07 exceptions | BR-09/10/11 | FR-08; AC-01 |
| US-08 servings | BR-01/03/04/08/12 | FR-01/07/09/10; AC-01/03/04 |
| US-09 shopping | BR-03/04/13/19 | FR-10; AC-03 |
| US-10 replace/skip/save | BR-05/08/11/12/20 | FR-09; AC-04 |
| US-11 preview | BR-03/04/12/14 | FR-11; AC-04 |
| US-12 confirm | BR-09/14/15/16/19 | FR-12; NFR-07; AC-05 |
| US-13 stale | BR-14/15/16 | FR-12; AC-05 |
| US-14 insufficient stock | BR-03/15 | FR-12; AC-05 |
| US-15 undo | BR-16/17/18 | FR-13; NFR-07; AC-05 |
| US-16 remaining meals | BR-12/13/19/20/22 | FR-13/15; AC-05/07 |
| US-17 annotations | BR-19/20 | FR-14; AC-05 |
| US-18 variant | BR-05/09/21 | FR-04/08/10; AC-02/03 |
| US-19 failures | BR-07/22/23 | FR-16; NFR-03/04/05/06/09; AC-06 |

Quality coverage: NFR-01/02 local architecture and later dependency pinning are constraints on all services, not implemented here. NFR-03 retains Gemini free-only baseline and the separately recorded real read-only probe; this is not a guarantee of future quota or 10-case agent success. NFR-04 retains 2-second local and 60-second model targets for future measured validation. NFR-05/06 apply BR-02/03/07/09/22/23 and the frontend confirmation model. NFR-07 applies BR-14–19 and gateway stateful tests. NFR-08 applies P01–P10 in business-logic-model.md and future Hypothesis/pytest checks. NFR-09 applies frontend accessibility/error/source disclosure. AC-01–AC-08 are all carried; AC-07 requires 10 fixed actual agent scenarios, at least 8 successes/correct infeasibilities, all 10 respecting exclusions/confirmation and inspectable tool traces. AC-08 requires examples plus PBT, shrinking/seeds/CI. Neither evaluation is claimed completed.


## Baseline identifier index

FR: FR-01, FR-02, FR-03, FR-04, FR-05, FR-06, FR-07, FR-08, FR-09, FR-10, FR-11, FR-12, FR-13, FR-14, FR-15, FR-16
NFR: NFR-01, NFR-02, NFR-03, NFR-04, NFR-05, NFR-06, NFR-07, NFR-08, NFR-09
AC: AC-01, AC-02, AC-03, AC-04, AC-05, AC-06, AC-07, AC-08
US: US-01, US-02, US-03, US-04, US-05, US-06, US-07, US-08, US-09, US-10, US-11, US-12, US-13, US-14, US-15, US-16, US-17, US-18, US-19


## Explicit approval record

The team approved the four Functional Design artifacts and their explicit refinement amendments by replying to the artifact approval request. Recorded at 2026-12-08T22:21:02Z. Earlier generation/review descriptions above describe the process before this approval. No implementation or later-stage approval is inferred.
