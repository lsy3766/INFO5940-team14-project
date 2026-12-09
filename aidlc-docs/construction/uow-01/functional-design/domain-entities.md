# UOW-01 Domain Entities

Status: Explicitly approved by the team; approval recorded at 2026-12-08T22:21:02Z. This is an approved design contract, not implemented behavior or passing test evidence.

## Identity, values and revisions

IDs are opaque stable domain identifiers. Revisions and stock versions are monotonic integers used for equality guards, not timestamps. Names are display/search values, not foreign keys. Decimal values serialize as exact decimal strings; nonfinite values never enter valid contracts. Technical preview storage is separate from business stock/event effects.

| Entity/value | Fields and constraints | Relationships / lifecycle |
| --- | --- | --- |
| Preferences | local profile ID, revision, diners 1–10, exclusions ingredient IDs, default time budgets | One profile; meal overrides do not mutate defaults. Exclusions fingerprint enables relevant freshness checks. |
| Ingredient | ID, reviewed display name, normalized exact name, preparation state, dimension | Unique reviewed identity; no alias table. Raw/cooked materially separate. Keep referenced identities when removing an inventory entry. |
| Quantity | finite decimal amount, source unit, canonical dimension/unit, review precision | g/kg or ml/l normalize within dimension; count explicit. Nonnegative actual/stock; source quantities normally positive. Unsupported values remain findings, not usable zero. |
| Recipe | ID, archive flag, source lineage, current revision ID | One to many immutable revisions; archiving excludes automatic use without erasing references. |
| RecipeRevision | revision ID, recipe ID, title, base servings, ingredient lines, instructions, meal/cuisine tags, total minutes, reviewed role, main family ID where main, provenance, eligibility findings | Plan/event pins revision. Provenance includes source URL or pasted origin, retrieval date, use review evidence/status and corrections; no invented permission. Variants reference base revision and approval. |
| DishFamily | stable ID, reviewed label | Main variants share reviewed family. Family identity is not guessed by model/title similarity. |
| InventorySnapshot | global version, ingredient-ID balances and dimensions | Current projection for one household; each accepted stock-changing command increments version. Deleting stock entry preserves historic references. |
| Plan / PlanRevision | ID, immutable revision, start date, five-day slots, reviewed exceptions, source profile/catalog context | Saved changes append revision; previous revision/history retained. Drafts never silently become saved. |
| MealSlot | stable slot ID, date, breakfast/lunch/dinner, diner/time overrides, dish references | Exactly 15 slots for a generated plan. Derived resolved state, not an independently drifting boolean. |
| PlannedDishInstance | stable instance ID, relevant revision, recipe revision, servings, state, annotation, linked cooking event ID where completed | State outstanding/completed/skipped/annotation-resolved. Replacement revises instance even when stock unchanged. A multi-dish meal contains multiple instances. |
| SoftPermission | permission ID, violation type/details, affected slots, exact draft revision, explicit user action | Applies only to time/repetition. A changed revision requires renewed permission; saved permission retained as history. |
| PlanValidation | draft revision, hard/soft findings, eligible references, permission matches | Pure result; valid only for evaluated context; save rechecks authoritative data. |
| ShoppingList | plan/draft revision, stock version, per-ID/dimension total/available/shortage, unresolved lines | Derived read-only; demand excludes non-outstanding instances. Never persists a stock reservation. |
| ConsumptionPreview | ID, selected immutable recipe revision, servings, exact reviewed actual quantities, inventory version, relevant exclusions, eligibility context, optional link snapshots, content fingerprint | Edits make a new preview. No fixed expiry. Relevant changes invalidate first confirmation. May be technically stored without business mutation. |
| UserActionContext | action kind, source interactive request, reviewed preview/reference fingerprint | Derived/validated by backend handler. Not accepted from a model claim. No new login/token identity system implied. |
| CookingEvent | ID, request ID, original preview fingerprint, recipe/source/quantity snapshots, stock pre/post version, explicit links with pre/post states and relevant revisions, time recorded, compensation reference | Immutable historic fact. Event plus stock, linked completion and outcome commit together. Unlinked event has no plan-state effect. |
| UndoPreview | ID, original event, current version/link states, proposed exact compensation, fingerprint, findings | New explicit user confirmation required. Unsafe findings block application. |
| CompensationEvent | ID, original event ID, actual restored quantities, stock pre/post version, reopened link snapshots, request ID | Unique per original event. Append only, never erase original or later user choices. |
| RequestOutcome | unique request ID, action, original command fingerprint, recorded typed successful result | Same ID/same action+fingerprint returns exact prior result; mismatch conflicts. Transactionally durable with its business effects. |
| ToolTrace | request correlation, allowlisted tool name, safe inputs/results, timing and validator outcomes | Diagnostic evidence, redacted; not consent or verified provenance. No secret headers or raw credential values. |

## Relationship and ownership narrative

A profile owns the one local inventory and saved plans. Recipe revisions reference ingredient identities and reviewed families. Plans reference recipe revisions through dish instances, never title strings. Events reference immutable recipe/source snapshots and optionally explicit instances. Compensation references exactly one original event. Outcomes bind commands to recorded effects. This textual relationship description avoids diagram ambiguity; no schema migration or SQL is being generated.

C03 validates recipe/domain eligibility and C07 pure quantities/constraints. C05 owns plan semantics; C06 orchestrates cooking/undo. C10 is the shared transaction boundary, including linked planned-dish state. It does not call C05 from inside the transaction; a validated command carries domain values while pure guards recheck current records.

## State transitions

- Import: untrusted preview → reviewed eligible revision, or retained ineligible draft with findings. Eligibility is explicit, not a consequence of merely saving text. Archive affects future automatic use, not history.
- Plan: proposed draft → validated draft → explicitly saved revision. Edits create a new draft; cancelled drafts do not affect saved state. Profile/catalog changes require revalidation, not automatic replacement.
- Planned dish: outstanding → completed only through explicit linked cooking commit; outstanding → skipped/annotation-resolved via explicit plan save. Replacing an instance updates its relevant revision. A guarded compensating undo restores only the event's recorded pre-state. A changed link blocks the whole undo.
- Cooking: preview → confirmed event only under current guards; preview → cancelled/stale has no stock effect. Already successful exact replay returns the event/outcome without applying a transition.
- Undo: eligible original → compensated once if all guards pass; unsafe original remains unchanged. Replay does not append another compensation. A different new undo request against a compensated event fails AlreadyUndone.

No current stock is reconstructed from model statements. No shopping reservation, leftover portions, login, concurrent editing or independent service is added. Physical transaction/isolation/index choices belong to later NFR design.

## Shared contract refinements

C03 RecipeRecord/Search candidates carry revision, active eligibility, reviewed role/family, source review and unresolved identities. C07 IngredientRequirements distinguish exact estimate, reviewed canonical amount and count-correction findings. PlanValidation carries adjacent-family/time violations and revision-specific permissions. C06 ConsumptionPreview/UndoPreview carry expected stock and per-linked-instance snapshots. C10 AuthorizedCookingCommand includes only explicitly reviewed links; atomic_confirm writes their completion with stock/event/outcome. AuthorizedUndoCommand checks post-stock and post-link guards and compensates all-or-none. Request replay compares original action/content before fresh-state validation. Typed result/error conventions stay unchanged.

Future contracts belong in app/contracts with capability services importing them; contract definitions never import concrete modules. No duplicate DTO copies or direct SQL/provider access from UI/agent. These are proposed detailed amendments to the existing C03/C06/C07/C10 contracts, subject to current artifact review.


## Explicit approval record

The team approved the four Functional Design artifacts and their explicit refinement amendments by replying to the artifact approval request. Recorded at 2026-12-08T22:21:02Z. Earlier generation/review descriptions above describe the process before this approval. No implementation or later-stage approval is inferred.
