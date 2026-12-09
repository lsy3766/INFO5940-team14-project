# UOW-01 Functional Design Plan — Local Cooking Assistant

Status: Plan explicitly approved by the team in the current interaction. All four Functional Design artifacts and explicit refinement amendments now approved. All nine initial answers B/B/A/A/A/B/A/A/A and follow-up A are preserved. No application code or tests generated.

## Baseline and scope

Use the approved requirements (FR-01–FR-16, NFR-01–NFR-09, AC-01–AC-08), stories US-01–US-19, revised personas, C01–C10 component contracts and UOW-01/M01–M10 maps. One whole-application unit with capability modules, not independent deployments. Preserve typed errors, dedicated bounded planning loop, gateway-owned atomicity and waiting/final-result UI.

Do not re-ask: single profile, 1–10 diners, 15 meal slots, at least 45 eligible complete distinct Chinese/Western recipes, local RAG plus supported URLs, no general live search, supported unit dimensions, hard exclusions, explicit user confirmation, no stock mutation during planning/preview, exactly-once deduction, annotation-only leftovers, or no paid fallback. Core algorithms and domain rules are designed here; framework/dependency/security/performance implementation patterns are later NFR stages.

## Design tasks and gates

- [x] Re-read unit scope, dependency/story mappings, approved requirements/contracts and applicable Functional Design/PBT rules.
- [x] Record actual persona approval and live model feasibility result; neither is Functional Design approval.
- [x] Evaluate business logic, domain, rules, flows, integration, errors, scenarios and frontend categories; prepare nine focused policy questions.
- [x] Collect all nine answers with reasons and check initial consistency.
- [x] Identify one remaining cross-flow involving undo and later linked-dish edits.
- [x] Receive follow-up A with reason and validate the conservative linked-dish undo guard.
- [x] Incorporate all validated policies and assess upstream requirements/story/contract refinement impact.
- [x] During generation, present explicit upstream refinement amendments with the functional artifacts; no silent historical rewrite or new scope.
- [x] Obtain explicit finalized-plan approval before generating functional artifacts.
- [x] Generate construction/uow-01/functional-design/business-logic-model.md: state transitions, quantity/plan/shopping workflows, deterministic validation and agent boundaries, including Testable Properties per component for PBT-01.
- [x] Generate construction/uow-01/functional-design/business-rules.md: numbered policies with validation/error/recovery behavior and rule-to-story/requirement traceability.
- [x] Generate construction/uow-01/functional-design/domain-entities.md: identities, relationships, revisions/versions, quantities, plan/dish states, previews, events/compensations, request outcomes and confirmation scope; no migrations or application code.
- [x] Generate construction/uow-01/functional-design/frontend-components.md: component hierarchy, inputs/state, editing/confirmation/error/navigation flows, keyboard requirements, and planned API interaction contracts. Any endpoint names are design proposals, not existing code.
- [x] Validate all 19 stories/33 requirement identifiers, dependency consistency, zero-mutation previews, hard exclusions, quantity semantics, atomic replay/undo, known failure recovery, frontend links and source eligibility.
- [x] Verify PBT-01 testable categories and future PBT obligations, document N/A with rationale, validate Markdown/diagrams before writing and update checkboxes in the same interaction.
- [x] Present functional artifacts with the required two-option review prompt.
- [x] Obtain explicit artifact approval before NFR Requirements; no auto-approval.

## Domain and workflow inventory to refine

Profile, exclusions/soft permissions, ingredient identity/aliases/preparation state, quantities, attributed recipe/revision/eligibility, inventory snapshot/version, five-day plan/meal/dish instances, draft/validated/saved changes, shopping list, consumption/undo previews, committed cooking/compensation events, request ID/outcome and redacted tool trace. UI state distinguishes proposed, reviewed and committed results; closing a view is not confirmation. Backend user-action context cannot be manufactured by the model.

## Questions — all require an answer and reason

### Question 1: Ingredient identity and preparation state

How should an ingredient be matched between recipes and stock, without inventing density or cooked/raw conversions?

A) Use stable canonical ingredient IDs with reviewed explicit aliases; keep materially different preparation states such as raw rice and cooked rice separate. Unknown names require user resolution and cannot silently match or convert.

B) Use stable IDs and exact normalized names only, without an alias table in MVP. Keep raw/cooked states separate and ask the user to reconcile unmatched entries.

X) Other (state a concrete policy and its reason after [Answer]:).

[Answer]: B — Exact normalized ingredient names. Reason: This keeps MVP matching predictable and avoids incorrect synonym matches. Unmatched names can be resolved by the user.

### Question 2: Quantity precision and count fractions

What precision should determine displayed, confirmed and stored quantities? All arithmetic remains deterministic with only compatible units.

A) Normalize mass to g and volume to ml, use decimal arithmetic, and quantize to 0.001 g/ml/count at the reviewed preview boundary. Fractional counts are allowed only as explicit measured fractions (for example 0.5 egg); do not infer size or weight. Persist exactly the reviewed amounts and reject silent precision loss on manual inputs.

B) Use the same mass/volume precision, but confirmed count quantities must be whole numbers. Fractional recipe scaling for count ingredients needs an explicit user-corrected whole-count preview; do not silently round or change the recipe.

X) Other (state a concrete policy and its reason after [Answer]:).

[Answer]: B — Whole-count confirmation. Reason: Ingredients measured by count should not be silently rounded into fractional items. The user can review and correct scaled quantities before confirmation.

### Question 3: Time for multiple dishes in one meal

How should a meal containing several dishes satisfy its time budget? The approved 15/45/45 defaults and explicit relaxation permission stay unchanged.

A) Sum the recipes' total preparation times as a conservative sequential estimate. Explain the estimate and request permission if the total exceeds the budget; no cookware modeling.

B) Use the longest recipe time only when the user explicitly marks that meal as parallel preparation; otherwise sum times. Label parallel timing as an estimate, not a guaranteed schedule; no cookware modeling.

X) Other (state a concrete policy and its reason after [Answer]:).

[Answer]: A — Sum dish preparation times. Reason: A conservative total is easier to explain and avoids assuming that multiple dishes can be prepared in parallel.

### Question 4: Main-dish identity and repetition

How should the approved no-identical-main-dish-on-consecutive-days rule recognize dishes and recipe variants?

A) Require reviewed main/side role tags; compare stable dish-family IDs across every meal on adjacent days. Variants of the same main dish share a family ID and do not evade repetition. Missing role/family metadata must be resolved before automatic planning.

B) Require reviewed main/side roles and compare each main recipe's stable base recipe ID across every meal on adjacent days. A substitution variant retains its base identity; unrelated source records are treated separately unless explicitly merged during review.

X) Other (state a concrete policy and its reason after [Answer]:).

[Answer]: A — Reviewed dish-family IDs. Reason: Variants of the same main dish should count as the same dish, so changing recipes does not bypass the consecutive-day repetition rule. Requiring reviewed role and family metadata keeps the classification explicit.

### Question 5: Scope of soft-constraint permission

How far should a user-approved time or repetition exception extend?

A) Bind permission to the specific proposed exception, affected meal slots and draft revision. Show every exception in the preview; a new unrelated violation requires new permission. Saving the plan preserves the approved exceptions but does not change profile defaults.

B) Let the user approve explicitly stated per-draft bounds (for example a maximum time or allowed repeat) for named slots across revisions of that draft. Revalidate against those visible bounds; permission does not apply to other drafts or change profile defaults.

X) Other (state a concrete policy and its reason after [Answer]:).

[Answer]: A — Permission for a specific exception. Reason: Binding approval to the affected slots and draft revision makes the exception clear and prevents it from carrying over to unrelated violations or changing profile defaults.

### Question 6: Cooking preview invalidation

Which freshness rules should apply in addition to the required inventory-version check? Confirmation remains bound to exact reviewed quantities and recipe revision.

A) A preview expires after 15 minutes and is invalidated by stock-version, selected recipe/eligibility or relevant exclusion changes. Quantity edits create a new preview. Same successful request replay returns the recorded result even if its original preview has since expired.

B) No fixed clock expiration in MVP, but the same stock/recipe/eligibility/exclusion changes invalidate it. Quantity edits create a new preview; every first confirmation revalidates authoritative state. Same successful replay returns its recorded result.

X) Other (state a concrete policy and its reason after [Answer]:).

[Answer]: B — Invalidate on relevant changes, without a fixed time limit. Reason: A preview should remain usable while its underlying data is unchanged, but changes to inventory, recipes, eligibility, exclusions, or quantities must trigger a fresh preview.

### Question 7: Safe undo after later stock changes

When should a once-only compensating undo be permitted? It always requires its own explicit confirmation and preserves history.

A) Permit undo only if no stock-changing operation has occurred since the original cooking event (global stock version still matches its post-commit version). Otherwise reject with an explanation and allow a separately confirmed manual correction, not a disguised second undo.

B) Permit undo if none of the affected ingredients has changed since that event; unrelated ingredient changes may occur. Revalidate current state and ingredient-level versions atomically, restore exact original amounts once, and reject affected-ingredient conflicts.

X) Other (state a concrete policy and its reason after [Answer]:).

[Answer]: A — Require an unchanged global inventory version. Reason: This provides a simple, conservative safety check before restoring stock. If any stock change has occurred, the user can make a separately confirmed manual correction.

### Question 8: Recipe changes and historical references

How should saved plans and cooking history behave when a recipe is revised or removed?

A) Keep immutable recipe revisions. Existing cooking history retains the exact source/quantity snapshot; removal archives the record instead of deleting history. Saved active meal revisions referencing an archived/ineligible recipe must be replaced or explicitly resolved before automatic use; no silent substitution.

B) Keep immutable snapshots for history, and prevent archiving a recipe while it is referenced by an active saved meal. The user first replaces/skips those meals; only then archive the catalog record. No physical deletion of historical references.

X) Other (state a concrete policy and its reason after [Answer]:).

[Answer]: A — Keep immutable recipe revisions and archive removed recipes. Reason: This preserves accurate cooking history while requiring active plans to be explicitly resolved before an archived or ineligible recipe is used again.

### Question 9: Completed meals and remaining shopping needs

How should a confirmed cooking event relate to a planned meal, especially when one meal has multiple dishes?

A) Allow optional explicit links to individual planned dish instances. A confirmed event atomically marks only the linked cooked instances complete alongside stock/event data, excluding them from remaining shopping requirements. Only close the meal when all its planned dishes are completed or explicitly skipped/annotated. Unlinked cooking changes stock but not plan status; undo reopens only its linked instances.

B) Keep cooking events separate from plan completion. After a stock confirmation, ask the user to explicitly update the affected planned dish/meal state through the plan workflow; warn that remaining shopping still includes unfinished instances until then. Undo does not silently change plan status.

X) Other (state a concrete policy and its reason after [Answer]:).

[Answer]: A — Link cooking events to planned dish instances. Reason: Completing only the dishes the user explicitly links keeps plan status and remaining shopping needs accurate. Keeping the stock and completion update atomic avoids partial results.

## Integration and UI decisions already settled

The provider adapter supplies native tool requests and final responses, not verified recipes or write authority. Tools remain allowlisted reads/computations. The API confirms user intent; the cooking application service calls the cohesive gateway, which rechecks authoritative state and atomically commits stock/event/version/idempotency outcomes. No network call occurs inside a stock transaction. Recipe import is bounded and source eligibility/completeness is reviewed; failed import can use pasted source text with honest provenance. Local fake/model fixtures support design/testability, but cannot satisfy the 45-real-source corpus floor.

Frontend design must cover preferences, inventory, recipe search/import/correction, plan/dish edits, soft-exception review, shopping, cooking preview, conflict recovery, undo, annotations and model errors. Presentation/layout decisions within these requirements can be proposed in the frontend artifact without adding accounts/background jobs. Questions 5/6/9 address stateful UX choices that need actual team input.

## PBT applicability during this stage

PBT-01 applies to Functional Design completion: identify testable properties per business component (round trip, invariant, idempotence, oracle, stateful model/easy verification as appropriate). Pure arithmetic, exclusion filtering, source eligibility, no-mutation previews, stock nonnegativity, request replay and once-only compensation must be analyzed. Components without properties need an explicit rationale. PBT-01 completion is not claimed at this plan/clarification step. PBT-02–PBT-10 implementation/testing checks apply in later stages; retain them rather than pretending tests exist. Hypothesis/pytest remains the selected direction. Security/Resiliency extensions stay disabled; explicit safeguards remain requirements.

## Current gate

The team explicitly approved the finalized plan and authorized generation. All four artifacts are now generated. Review the artifacts and proposed upstream refinements; request changes or explicitly approve Functional Design to proceed to NFR Requirements. No NFR approval or code-generation authorization is inferred.

## Received policy selections and upstream impact

| Question | Actual option | Design direction |
| --- | --- | --- |
| 1 | B | Exact normalized ingredient matching with stable IDs; no aliases; raw/cooked states remain separate. |
| 2 | B | Decimal mass/volume precision; confirmed count use is whole-number, with explicit corrections rather than silent rounding. |
| 3 | A | Sum dish preparation times; preserve default budgets and explicit exceptions. |
| 4 | A | Reviewed main/side roles and dish-family IDs; variants cannot evade repetition. |
| 5 | A | Permission bound to specific exception, affected slots and draft revision; no profile default change. |
| 6 | B | No fixed clock expiry; relevant stock/recipe/eligibility/exclusion/quantity changes require a new preview; successful replay returns recorded outcome. |
| 7 | A | Undo requires unchanged global stock version; otherwise explain conflict and offer separately confirmed manual correction. |
| 8 | A | Immutable recipe revisions/history; archive rather than erase; resolve active-plan invalid references explicitly. |
| 9 | A | Optional cooking links to planned dish instances, atomic stock/event/completion, completion-aware shopping and linked undo. |

All initial answers are populated with a valid single option and concrete reason. No changed provider, deployment or core MVP bound. Q2 refines count-confirmation precision, Q4 adds reviewed recipe family metadata, and Q9 adds linked planned-dish state to the gateway's atomic write set. Record these as reviewed refinements in relevant FR-02/04/08/10/12/13 and US-03/06/08/09/12/15/16 plus C03/C07/C10 contracts when finalizing/generating design; preserve historic answers/approvals and seek review for material changes. Unit responsibilities and gateway ownership stay unchanged.

The follow-up is resolved by explicit team choice A: in addition to the unchanged global stock version, undo requires every linked planned dish to retain its relevant post-cooking state/revision. If any linked instance changed, reject the entire operation without stock restoration or plan reopening and offer separately confirmed manual correction. If all guards pass, compensate stock and reopen only the linked instances atomically once. Successful identical request replay still returns the recorded outcome before applying fresh-undo checks; there is no second restoration. Finalized-plan approval explicitly received; artifact approval remains pending.

## Finalized plan review summary

Ten actual decisions (nine initial plus one follow-up) form the generation baseline. No further question is required to finalize the plan. Generate four artifacts only after explicit plan approval: business-logic-model.md, business-rules.md, domain-entities.md and frontend-components.md. Include deterministic algorithms/state transitions, normalized identities, reviewed recipe family roles, decimal/whole-count policy, scoped permissions, preview invalidation, global-stock/linked-dish undo guards, immutable recipe history, completed-dish shopping semantics and PBT-01 property inventory. Preserve all 19 stories and approved quality constraints.

Upstream refinement amendments must explicitly cover FR-02/04/08/10/12/13, relevant US-03/06/08/09/12/15/16 and C03/C07/C10 contracts, including optional planned-dish links and gateway-owned completion state. They must be labelled as new reviewed refinements and presented with generated artifacts; original inputs, raw answers and historical approval timestamps are not rewritten. Material changes beyond these confirmed decisions return to the team.

### Approval status

- [x] Record initial answers and follow-up, with reasons.
- [x] Check mutual consistency and upstream impact; no further substantive clarification needed.
- [x] Log finalized-plan review request.
- [x] Receive explicit team approval of this finalized Functional Design plan.
- [x] Generate and validate all four Functional Design artifacts for team review.
- [x] Obtain separate artifact approval before NFR Requirements.


## Generation completion

- [x] Four English functional artifacts generated and statically validated; all 19 stories and 33 requirement/acceptance identifiers covered.
- [x] PBT-01 property inventory for C01–C10 completed; later PBT checks retained.
- [x] Explicit refinement pointers appended without rewriting historic answers/approvals.
- [x] Artifact review prompt prepared and recorded.
- [x] Team explicitly approves all Functional Design artifacts and refinement amendments before NFR Requirements.


## Artifact approval received

Recorded at 2026-12-08T22:21:02Z: the team explicitly approved the four Functional Design artifacts/refinements in response to the review gate and authorized NFR Requirements. Functional Design COMPLETE; NFR artifacts not approved.
