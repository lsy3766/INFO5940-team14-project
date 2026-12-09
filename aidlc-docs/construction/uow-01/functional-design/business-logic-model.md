> Current status and implementation: [current baseline](../../build-and-test/current-baseline.md). Earlier dated approval-pending, future-test and publication statements below are historical snapshots, superseded by that baseline where they differ. Final human acceptance and team approval are still pending.

> Current acceptance scope (confirmed 2026-12-09T03:26:56.898740+00:00): Human functional acceptance is required. Dedicated keyboard testing, including a mandatory core-keyboard check within that pass, is not a release gate for this submission. Existing keyboard support is retained but not specifically verified; no keyboard-accessibility pass or certification is claimed. This supersedes earlier mandatory keyboard-acceptance wording, without rewriting historical answers or approvals. Five individual laptop runs, at least one fresh-laptop README setup verification, and actual team approval of Build and Test remain required and pending.

# UOW-01 Business Logic Model

Status: Explicitly approved by the team; approval recorded at 2026-12-08T22:21:02Z. This is an approved design contract, not implemented behavior or passing test evidence.

## Baseline and responsibility

Read this together with [business rules](business-rules.md), [entities](domain-entities.md) and [frontend](frontend-components.md). The generation baseline is the approved Inception artifacts plus nine Functional Design choices B/B/A/A/A/B/A/A/A and clarification A. The plan approval authorizes generation; it does not automatically approve these artifacts or their explicit upstream refinements.

One local application, one profile, one inventory and one UOW. C01/M06 owns user interactions; C02/M01 preferences; C03/M02 recipes; C04/M03 stock; C05/M04 planning/shopping; C06/M05 cooking; C07/M07 deterministic policies; C08/M08 agent coordination; C09/M09 external adapters; C10/M10 persistence. Shared contracts belong in future app/contracts. No independently deployed module, account system or background job is introduced.

Business dependencies remain those approved in unit-of-work-dependency.md. Services call the gateway; the gateway may use pure C07 validators and never calls services or the model. C08 receives read/compute interfaces only. All domain writes originate from an explicit backend user action. A model field claiming consent cannot confer authority.

## 1. Preferences, identity and quantities

Validate diner count as an integer from 1 to 10. A meal override supersedes the profile value for that meal only. Exclusions are ingredient identities and never soft preferences. Profile edits increment a revision; previews record the relevant exclusions fingerprint/revision.

Normalize ingredient names using Unicode NFKC, case folding, trim and collapse whitespace; normalization is idempotent. Stable IDs are authoritative. Do not stem, translate, infer synonyms or equate raw and cooked forms. An unresolved imported name must be reconciled explicitly to an existing identity or created as a separate ingredient; there is no MVP alias table.

Quantities are finite decimals, never binary floating arithmetic. Normalize kg to g and l to ml by 1000; count stays count. Reject incompatible dimensions and unreviewed household units. Manual mass/volume values must be exactly representable at 0.001 normalized unit; reject excess precision rather than truncate. Recipe scaling multiplies each base amount by target/base servings. The proposed arithmetic convention is decimal round-half-up to 0.001 g/ml at the displayed review boundary, with the unrounded value/difference disclosed when applicable. This convention is part of artifact review, not a previously answered team choice. A positive requirement below representable precision is a validation issue rather than silently zero consumption.

Scaled count quantities may be fractional in a requirement estimate. Show the fraction and require an explicit whole-count actual-use correction before cooking confirmation; never round silently. Shopping displays exact count requirements/shortages with a correction warning, not a fabricated whole purchase amount. Inventory/confirmed actual count amounts are whole, nonnegative numbers. Base recipe amounts remain faithful to reviewed sources; actual-use corrections do not rewrite recipes.

## 2. Recipe lifecycle and retrieval

URL or pasted text becomes an untrusted import preview. For URLs, C09 verifies supported public HTTP(S) destination, redirects and size/time bounds before parsing Recipe JSON-LD. Pasted text preserves user-supplied provenance and does not imply permission. C03 lists missing fields and use-eligibility findings. Explicit review/save creates an immutable revision. Changes create another revision; archive hides the record from automatic use without erasing history.

Eligibility requires reviewed source-use permission, complete ingredients/units/base servings/instructions/time/meal/cuisine tags, reviewed dish role and main-dish family metadata, and resolved ingredient identities. Do not fabricate missing data or cite model knowledge as a source. Revisions keep distinct source and reviewed classification fields. Variants require explicit approval, full validation, lineage to their base and the same main-dish family where appropriate.

Local retrieval filters eligible records by meal tags, ingredients and exclusions before keyword ranking; deterministic tie-breaking uses stable recipe identity. Return attributed results and coverage deficits. Count distinct recipes rather than immutable revision rows toward the 45-recipe floor; report Chinese/Western and breakfast/lunch/dinner coverage separately. No general live search or original recipe generator is added.

## 3. Agent proposal and deterministic plan validation

1. Read current preferences, inventory, eligible retrieval results and the requested start date/meal overrides. Construct five consecutive days with breakfast/lunch/dinner, 15 unique slots. Dish instances model shared dishes, not one dish per diner.
2. The coordinator calls read_preferences, read_inventory and retrieve_recipes before the model request. Tools.schemas() declares those three operations plus validate_plan. The Gemini adapter restricts native model calls to validate_plan: the model selects recipe IDs and servings, submits the full 15-slot proposal, and uses deterministic feedback for at most one requested revision. Scaling and shopping aggregation are deterministic application services, not separately exposed native model tools. Optional day/meal candidate pools respect individual time budgets and separate adjacent-day main families when complete coverage exists; they are guidance, not a replacement for validation. No model tool saves plans, edits inventory, confirms cooking, imports records or undoes events.
3. Candidate dishes reference eligible immutable recipe revisions. C07 verifies structure, servings, units, exclusions and metadata. Meal time is the sum of dish times, with no parallel-cooking assumption. Compare main-family sets across all meals on adjacent days, not only matching meal types.
4. Hard violations cannot be accepted. A time/repetition violation requires an explicit exception identifying its exact violation, slots and draft revision. Editing that revision invalidates its permissions; present any required new permission. Saved exceptions remain recorded, never alter profile defaults.
5. A bounded revision may use validator results. If no valid candidate exists, return clear infeasibility/coverage findings, not a success claim. The eventual 10-case evaluation permits at most one requested revision for a feasible saved plan; loop bounds and timing implementation belong in NFR design.
6. Return a waiting-then-final proposal with redacted tool trace. Only a separate explicit Save/Confirm persists the reviewed validated draft. Revalidate against current profile/catalog and expected plan revision. Saving or generating never consumes stock.

Model timeout/access/quota/tool errors return a recoverable typed error with no hidden paid fallback. Retain user inputs for an explicit retry. A local read-only view remains usable without provider access; hosted generation is not promised offline.

## 4. Plan changes and shopping

Replace, skip, change servings or annotate takeout/leftovers in a new draft. Saving is an explicit action; a stale plan revision requires reload/reapply rather than overwriting. Archived/ineligible referenced recipes are flagged for explicit replacement/resolution before automatic use; immutable historic snapshots do not become the latest revision automatically.

Shopping selects outstanding dish instances only. Completed, skipped and annotation-resolved instances contribute zero. For each ingredient/dimension sum scaled requirements, then subtract available stock once and clamp the shortage to zero. Do not subtract stock separately for each dish. Unknown/incompatible quantities are unresolved lines, never zero shortages. Show stock version and plan/draft revision used. Changing a dish or stock invalidates the displayed calculation. A meal is resolved only when every dish is completed or explicitly skipped/annotation-resolved; partial cooking leaves other dishes outstanding.

Example: two remaining dishes need 200 g and 300 g rice, with 250 g in stock; total 500 g, shortage 250 g. If the first is explicitly completed, the next calculation includes only the second requirement against the new current stock.

## 5. Cooking preview and first confirmation

Select an eligible library recipe or explicit outstanding planned dish instance; show servings, source, proposed quantities and optional dish links. The preview binds exact recipe revision, actual-use quantities, current global stock version, relevant exclusions and expected linked-dish state/revisions. Edits produce a new preview. Reading/storing technical previews creates no cooking event, stock change or completion update. There is no clock expiry; relevant state change still invalidates a first confirmation.

For multiple links, each must describe the same selected recipe revision and explicitly selected cooked instances; the displayed event allocation must agree with the linked serving amounts. A multi-recipe meal uses separate dish events, never marks unrelated recipes complete. Users may leave cooking unlinked, which changes stock only. Partial consumption is reflected in actual amounts; do not infer leftover portion accounts.

On explicit confirmation, C06 supplies a request ID and backend-derived authorized command to C10:

1. Within the command boundary, look up the request ID. An identical previously successful command returns its recorded outcome before freshness checks; reuse with another action/payload is a conflict. Stable comparison uses the original confirmed preview/action fingerprint, not the changed current stock.
2. For a new command, recheck confirmation binding, authoritative stock version, selected revision/active eligibility, relevant exclusions, exact quantities and linked instance versions/states. Count corrections must be whole; all amounts finite/nonnegative; stock must suffice for every line.
3. In one transaction, deduct all amounts, increment global stock version, append the cooking event and exact snapshots, complete only linked instances with new revisions, and store the request outcome. No remote calls inside this transaction.
4. Any failure rolls back the entire write set. A lost final response is recovered by replaying the same request ID/payload. A new preview requires a new command ID. Display a committed result only from a recorded success.

Stale state requires reload, explicit correction/restocking and a fresh preview. Insufficient stock does not auto-restock or accept a negative balance. Cancellation and rejected commands leave stock, event history and plan completion unchanged.

## 6. Undo and remaining-plan revision

Undo is a distinct preview and confirmation, not deletion of an event. Exact successful request replay is handled first as above. For a new undo, require an existing cooking event, no prior compensation, global stock version equal to that event's post-cooking version, and every linked dish still equal to the recorded post-cooking relevant state/revision. Thus even a non-stock replacement/skip of a linked dish blocks undo. Unrelated plan edits do not block solely because the global plan revision changed.

If all guards pass, one transaction restores exact original quantities, increments stock version, appends one compensating event/outcome, marks the original compensated and reopens only unchanged linked instances to their recorded pre-cooking state. Preserve both events. Failure changes neither stock nor plan. A later stock operation, including another compensation, blocks the older event under this conservative global policy. Offer separately confirmed manual correction without relabelling it an undo.

Recheck remaining outstanding dishes using current inventory and propose adjustments; neither confirmation nor undo auto-saves revised meals. Takeout/leftovers annotations do not create stock writes or repeat raw-ingredient deductions.

## Testable Properties

Every C01–C10 component is assessed below. Property IDs must be copied into Code Generation planning; this document does not contain runnable tests.

| Property / component | Category | Required universal assertion / domain |
| --- | --- | --- |
| P01 C01 interface state | Invariant | Every generated preview/cancel/error interaction leaves domain stock/events/completion unchanged; responses claiming commits have a recorded outcome. Pure layout has No PBT properties identified: use keyboard/example checks. |
| P02 C02 preferences | Round-trip, invariant | Valid profiles survive contract storage round-trip; diners outside integer 1–10 fail; meal overrides do not change defaults; exclusions never become soft exceptions. |
| P03 C03 recipes | Invariant, idempotence | Only eligible complete distinct identities count/retrieve; archive preserves historic revision snapshots; repeat normalization yields the same identity key; unreviewed variants never enter automatic use. |
| P04 C04 inventory | Invariant, oracle | Generated valid manual edits agree with a simple balance model; nonfinite, negative and fractional-count inputs are rejected with no partial edit. |
| P05 C05 planning | Oracle, commutativity | Shopping equals independent sum-then-subtract reference, never per-dish stock credit; permutation of identical outstanding requirements preserves results. Completed/skipped/annotated instances add no demand. |
| P06 C06 cooking | Invariant, idempotence | Duplicate exact successful commands affect stock/events/completion once; altered payload under same ID conflicts; stale/short-stock confirmation changes no domain state. |
| P07 C07 policies | Round-trip, invariant, oracle | Exact compatible conversions round-trip; scaled mass/volume matches decimal reference at disclosed precision; excluded ingredients never survive validation; adjacent-day family violation is detected across all meal pairings; only revision-bound permission admits soft exceptions. |
| P08 C08 orchestration | Invariant, easy verification | Every accepted proposal independently satisfies C07; generated tool sequences cannot reach writes; unknown calls/failure/loop exhaustion leave domain state unchanged and do not claim success. |
| P09 C09 adapters | Invariant, round-trip | Valid tool payloads preserve contract meaning on parse/serialize; adversarial URL/redirect inputs cannot produce a private-destination fetch; untrusted text cannot add a tool. Pure network transport has No PBT properties identified: use bounded mocked examples plus explicit live evaluation. |
| P10 C10 gateway | Oracle, invariant, idempotence | A state-machine reference agrees after each manual edit/confirm/replay/plan edit/undo. Atomic failure preserves all business rows; balances nonnegative; at most one compensation/event; no linked edits overwritten. |

P07 conversion round-trip applies to exactly representable normalized inputs, not arbitrary lossy formatting. Compare disclosed quantization to an independent decimal oracle; sum unrounded demands before the displayed boundary so ingredient ordering cannot change totals. Induction is N/A: no recursive business algorithm is introduced. Commutativity does not apply to stock command order or version checks, only pure aggregation. Undo round-trip restores balances/linked state when guarded, not the entire database: history and versions must grow.

Future stateful generators include valid/invalid previews, stale stock, recipe archive, exclusions change, plan replacement/skip, uncertain response replay, repeated undo, unrelated and linked plan edits, empty command sequences and boundary servings. Check a reference model after every command. Centralize reusable recipes/quantities/plans/command strategies with valid dimensions and intentional invalid partitions; preserve shrinking and logged reproducible seeds in CI. Hypothesis with pytest complements named Given/When/Then examples. No network inside PBT.

## Extension compliance and review

PBT-01: compliant, all ten components assessed with categories and exceptions. PBT-02–PBT-10: N/A for execution verification in Functional Design per stage applicability; obligations above carry forward (PBT-09 framework/dependency verification at NFR Requirements). Security/Resiliency extensions disabled, skipped; explicit NFR safeguards remain binding. No applicable extension blocking findings. No tests, package installations or live connections were performed for these artifacts. Functional artifact approval explicitly received; later stages require separate approval.


## Explicit approval record

The team approved the four Functional Design artifacts and their explicit refinement amendments by replying to the artifact approval request. Recorded at 2026-12-08T22:21:02Z. Earlier generation/review descriptions above describe the process before this approval. No implementation or later-stage approval is inferred.

## Build and Test implementation clarifications

Optional retrieval guidance uses alternating, disjoint main-family candidate pools when both cover all meal types within budget. It does not create/save a plan or grant exceptions; provider chooses actual recipes and validator remains authoritative. Property regression verifies membership/time bounds and disjoint adjacent main families across catalogue permutations. Explicit UI whole-count suggestions preserve source rows and yield nonnegative integral drafts, at least one for a positive suggestion; actual confirmation remains separate. These clarify implementation of existing repetition/time/count rules rather than change them.
