> Current status and implementation: [current baseline](../../build-and-test/current-baseline.md). Earlier dated approval-pending, future-test and publication statements below are historical snapshots, superseded by that baseline where they differ. Core human results are recorded; final team approval remains pending.

> Current acceptance scope (confirmed 2026-12-09T03:26:56.898740+00:00): Human functional acceptance is required. Dedicated keyboard testing, including a mandatory core-keyboard check within that pass, is not a release gate for this submission. Existing keyboard support is retained but not specifically verified; no keyboard-accessibility pass or certification is claimed. This supersedes earlier mandatory keyboard-acceptance wording, without rewriting historical answers or approvals. Five laptop runs and one fresh setup are team-confirmed; final team approval remains pending.

# Frontend Generation Summary

Historical generation-time status: revised code awaited review before Build and Test. UI uses the local API only; no direct database, gateway, credential or provider SDK access.

## Authorized UX revision

Discover is now the recipe-first entry point: responsive bento inspiration/plan/pantry tiles, searchable/filterable image cards and View/Add/Cook actions. Primary rail destinations are Discover, My plan and Pantry; History, Manage recipes and Preferences remain accessible as secondary icons, with keyboard labels/tooltips and selected/hover/press/focus states. Rail width is 82px on desktop and 66px at the narrow breakpoint; main content uses the remainder.

My plan supports a visible five-day manual draft as well as optional AI assistance. An empty slot is not an implicit skip: save validation requires chosen dishes or explicit skip. Agent validation still requires fifteen nonempty generated slots. Selected draft demand can be previewed without saving. Actual cooking/undo confirmation and atomic stock/event/link/idempotency boundaries remain intact.

Each of the 45 approved recipes now has its own independently generated illustration, mapped by recipe ID; no shared category imagery is used. Old atlas files are historical only. Images remain labelled AI illustration, never represented as source photography. Only assets/food is served by the local API static mount. Source catalogue amounts/approvals are unchanged. Fixed first-party presentation code scrolls to the top on view changes; no imported/model/user JavaScript is executed.

Proposal/import requests show structural shimmer skeletons with reduced-motion support. Successful actions show rounded black/white native toasts; errors and consent findings remain persistent. Native controls retain stable widget keys and accessible labels.

Actual generation verification: 68 seeded tests passed; browser checks covered desktop/narrow layout, image delivery, raised selected rail, toast colors/corners, and skeleton visibility during a real model request. The resulting proposal stayed unsaved; temporary test draft cleared. Formal ten-case evaluation, performance and fresh-machine evidence remain future Build and Test work. Revised code approval remains pending.

Planning activity displays ordered, readable preference/pantry/recipe/validation step summaries rather than raw tool names and dictionaries. Findings remain visible in words. Reviewed exports are plain-text summaries; raw object dumps are not shown. Recipe cards keep short ingredient-grounded food descriptions; all page headings/subtitles are concise.

## Historical approval and verification checkpoint

Current implementation explicitly approved, superseding older pending-code-review notes above. Build and Test automated gates passed (71 tests, service benchmark, latest full agent run 9/10 planning and 10/10 protected). Human keyboard/five-laptop acceptance and team results approval remain pending; see construction/build-and-test/build-and-test-summary.md. No Operations or commit/push.


## Quantity display correction

User requested removal of long repeating decimals across the interface. Updated the functional frontend design before targeted code changes. Added one read-only two-decimal half-up formatter with trimmed zeros, ~ approximation marker and <0.01 for tiny positive values. Applied to shopping demand/stock/shortage, recipe details, pantry balances, cooking before/use/after, history and undo. No API, arithmetic, stored quantities, confirmation payloads or count policies changed. Exact recipe editing values remain untouched; cooking suggestion inputs retain the existing three-decimal policy, with compact scientific notation for tiny nonzero values. New formatter regression cases and source-immutability checks passed. Full seeded suite: 84 passed in 3.27s; git diff --check passed. Browser visual and human acceptance remain pending; no live model calls, commits or pushes.

## Historical first-save correction verification

Pantry custom selector is outside the form and first-save/catalogue-switching/blank-name recovery pass. Full seeded suite: 86 passed in 6.34s; JUnit updated. Earlier 84-test notes are historical. Latest patches still need actual human review and final team results approval.

## Current delivery and UI correction status

Core human functional walkthrough and the personal plan-save retest passed on 2026-12-09 (Danying, member-reported). Five personal laptop runs and Yuyi Long’s fresh-laptop README setup are team-confirmed. Coverage limits are retained in reports/team-acceptance.md. Final team Build and Test approval, final publication and external course delivery remain pending. Operations is not started. Dedicated keyboard testing is not required; no accessibility certification is claimed. Latest offline verification: 89 tests passed in 4.66 seconds; refreshed reports/test-results.xml. Pantry row deletion uses explicit Cancel/Delete confirmation and captured inventory version; archive success is named and shown after rerun. Existing backend contracts and domain scope are unchanged. See the current build/test baseline for authoritative status.
