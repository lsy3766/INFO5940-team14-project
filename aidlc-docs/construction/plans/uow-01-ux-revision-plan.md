# UOW-01 UX Revision 01 — Recipe-first Cooking Assistant

Status: User requested broad visual/interaction changes during generated-code review. This is an authorized change request within existing business scope; implementation/review now resumes. No previous code approval or Build and Test approval inferred.

## Problem and concrete direction

Current UI is a form inventory rather than an efficient cooking product: too many navigation destinations, no browsable visual recipe selection, long advanced review forms in the primary path and a menu editor detached from visible meals. Replace it with an editorial, warm, recipe-first experience while preserving backend confirmation and transaction invariants.

Primary navigation: Discover, My plan, Pantry; settings and history remain accessible secondary destinations. Discover uses responsive recipe cards with a local illustrative food image, title, time/cuisine/meal metadata, and direct View/Add/Cook actions. Search and quick meal/cuisine/time filters work without model access. Recipe details show readable ingredients/instructions; attribution and advanced import/variant/archive tools remain available behind explicit secondary affordances. Generated visuals must be labelled illustrative and never claimed source photography.

Selecting Add opens day/meal/diner controls and updates an unsaved manual draft immediately. A five-column day planner shows each meal and selected dish actions directly. Users can build manually or ask AI; AI generation is optional assistance, not a gate to using existing recipes. Remaining demand updates from selected dishes before all slots are filled.

Empty UI draft slots are not silently skipped or saved. Refine Slot.dishes to allow empty proposals and add skipped=false: validator rejects empty unskipped slots at save, permits explicit meal-level skip as already required by FR-09. The agent tool continues to require fifteen nonempty generated slots. Explicit Skip unplanned meals is a distinct manual action; no fabricated recipe IDs. This is a backwards-compatible representation of existing manual skip behavior, not a weaker AI acceptance standard. Inventory previews/confirmations, scope, sources, deadlines and idempotency/undo remain unchanged.

## Visual specification

Warm off-white background, dark forest green ink/primary actions, restrained orange accent, generous spacing, large readable headings, image-first cards and quiet metadata. Local generated image atlases for twelve broad dish categories, with a clear illustrative image label and media manifest. No remote photo dependency, fabricated photo credits, new paid application provider or source recipe change.

## Files and implementation tasks

- [x] Record actual user critique/change request and inspect current UI/design/test constraints.
- [x] Document concrete flow, visual hierarchy, field compatibility and invariant boundaries before changes.
- [x] Create local illustrative food atlas/media mapping and project theme; assets/food/recipe-atlas.png (or tool-native format), assets/food/manifest.json, .streamlit/config.toml.
- [x] Update app/contracts/planning.py, app/policies/plan_validation.py and app/orchestration/tools.py only as needed for explicit skip/draft compatibility; add partial/manual versus full-agent regression coverage.
- [x] Add app/ui_components.py for safe image/card/style helpers; refactor app/ui.py into direct card selection, readable recipe details, day planner and integrated cooking actions, keeping service calls via API.
- [x] Retain advanced import/variant/archive, preferences, cooking-history/undo and diagnostic review access; do not drop approved stories to simplify appearance.
- [x] Add/update tests/integration/test_ui_flows.py and tests/examples/test_story_workflows.py for cards/add/empty-slot/skip/save/confirmation safety; run relevant then full generation checks.
- [x] Inspect actual desktop UI in browser; check responsive presentation and direct action flow without mutating existing user state unintentionally.
- [x] Update frontend design/code summary, README, plan/state/audit; stop at revised-code approval, no commit/push or Build and Test.

## Acceptance for this revision

A user can browse/filter existing recipes and add one to a visible day/meal without generating a model plan or manually entering recipe IDs. Cards have locally available images and functional selection buttons. Partial draft demand is viewable; saving missing meals requires filling them or explicitly skipping them. Selected meal can launch actual cooking review with an optional explicit saved-dish link. Advanced source review is secondary, not the first content on the library screen. Keyboard-labelled native controls/stable keys remain testable. Adding/viewing/cancelling never deducts stock; actual cooking/undo still require separate explicit confirmations.

Images illustrate broad food categories, not exact photos of approved source recipes. No claims that an illustration proves ingredient content or safe exclusions. Business policy/corpus approvals remain untouched. User review of revised implementation is the next approval gate.


## Additional explicit visual direction

- Narrow icon-only navigation rail, selected icon on a raised color tile, hover/press/focus feedback and labels via accessible names/tooltips; main content fills the remaining width.
- Bento feature area: large recipe inspiration tile, smaller plan/pantry tiles, consistent corners/gaps; standard recipe gallery remains directly selectable.
- Animated structural skeletons during proposal/import requests with reduced-motion handling, not blank waits.
- Completed actions use rounded black/white toast notifications; errors and consent findings remain persistent near the relevant control.

These are actual user requests, not inferred approvals of the revised code.

## Actual verification and review gate

68 seeded tests passed, including manual partial draft rejection, explicit skip/save, card selection and cancelled cooking safety. Browser checked desktop and narrow layouts, local images, raised selected rail, black/white toast and structural skeleton during a real model proposal. Proposal returned a reviewable draft; it was not saved, and the temporary test draft was cleared. No cooking confirmation or inventory mutation was performed in browser. First UI test run exposed an invalid toast icon; replaced with the supported Material icon and reran successfully.

- [x] Team explicitly approves revised generated code before Build and Test.

## Copy simplification follow-up

- [x] Remove decorative Discover eyebrow/intro; use Recipes as its functional heading. Shorten feature tiles to Featured, Meal plan and Pantry with essential counts/timing only. Preserve actions and business behavior.
- [x] Compile updated UI and check wording/whitespace; revised code approval remains pending.

## Copy balance correction

- [x] Restore short ingredient-grounded food descriptions in featured/gallery cards; keep each to one visual line.
- [x] Use concise functional headings and one-sentence subtitles across Discover, My plan, Pantry, Cook, History, Manage recipes and Preferences; preserve transaction warnings and review details.
- [x] Validate syntax and existing UI flows; revised-code approval remains pending.

## Recipe-specific imagery and readable activity

- [x] Generate one distinct standalone image for each of 45 approved recipes and map by immutable recipe ID; retain illustrative labeling, no recipe/source-policy changes.
- [x] Replace raw Planning activity dictionaries with readable ordered step summaries and a reviewed plain-text export.
- [x] Validate unique asset coverage and UI flows, update state/audit, stop at revised-code review.

## Readability and placeholder follow-up

- [x] Remove decorative star placeholder; do not imply a team-approved logo.
- [x] Increase secondary text contrast and sizes across cards, planner, captions, labels, image badges and loading states while keeping icon-only navigation.
- [x] Validate syntax, contrast calculations and UI flow checks; remain at revised-code review.

## Counted ingredient usability

- [x] Display compact quantities with up to three decimal places; remove trailing zeros and long warning decimals.
- [x] Offer explicit nearest-whole suggestions for fractional count estimates (half-up, positive suggestions at least one). Applying suggestions changes only editable actual-use draft; confirmation remains separate.
- [x] Check rounding boundaries and existing UI safety flows; source recipe, precise scaling and stock gateway policies unchanged.

Current revised implementation explicitly approved; Build and Test authorized at 2026-12-09T01:44:05Z. Earlier pending-review statements are historical checkpoints.

## AI popover button contrast correction

- [x] Inspect actual computed styles: popover primary label inherited dark paragraph color on green background because existing white-label rule covered main/dialog only.
- [x] Apply popover primary states: white label on dark green, darker hover/active, visible focus; disabled state distinct and legible.
- [x] Verify actual browser colors without starting a model request; update record/state.
