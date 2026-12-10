> Current acceptance scope (confirmed 2026-12-09T03:26:56.898740+00:00): Human functional acceptance is required. Dedicated keyboard testing, including a mandatory core-keyboard check within that pass, is not a release gate for this submission. Existing keyboard support is retained but not specifically verified; no keyboard-accessibility pass or certification is claimed. This supersedes earlier mandatory keyboard-acceptance wording, without rewriting historical answers or approvals. Five individual laptop runs, at least one fresh-laptop README setup verification, and actual team approval of Build and Test remain required and pending.

# UOW-01 Frontend Components and Interaction Contracts

Status: Explicitly approved by the team; approval recorded at 2026-12-08T22:21:02Z. This is an approved design contract, not implemented behavior or passing test evidence.

## Hierarchy and shared state

The English keyboard-operable local interface contains an AppShell, navigation/status region and capability pages: PreferencesEditor, InventoryEditor, RecipeLibrary/ImportReview/VariantReview, PlanWorkspace, ShoppingView and CookingWorkspace/History. PlanWorkspace contains Day/Meal/Dish editors, constraint findings, exception review and explicit save. CookingWorkspace contains selection/link controls, ActualQuantityEditor, ConsumptionPreview, ConfirmationResult and UndoReview. Shared ErrorPanel/SourceLabel/WaitingStatus display typed failures/provenance and waiting/final responses. There is no streaming chat, background-job panel or account management.

AppShell stores only selection/navigation and pending request UI state. Backend returned revisions/preview IDs are authoritative. A pending flag prevents accidental repeated clicks, but durable backend idempotency remains necessary after refresh/retry. Unsaved form values/drafts are distinguished visibly from saved data. No page owns a direct SQLite handle, provider SDK or credential.

| Component | Inputs / local editable state | Validation and output |
| --- | --- | --- |
| PreferencesEditor | current profile/revision; diners, exclusions, default/meal constraints | Field errors for bounds/invalid values; Save confirms exact manual edit. Relevant exclusion edits invalidate cooking previews. |
| InventoryEditor | stock/version; ID/name, unit and amount form | Exact names/explicit reconciliation, finite nonnegative amounts, whole count. Add/Edit/Delete is explicit manual confirmation; refresh dependent shopping/previews. |
| RecipeLibrary | query/tags, attributed results and coverage | Show revision/eligibility/role/family/missing findings; exclude unreviewed records from automatic selection. Archive is explicit; history remains visible. |
| ImportReview | supported URL or pasted source; corrections, provenance/use review, role/family | Preview first; explicit reviewed save/variant approval; no default permission claim. Import failure offers pasted text with honest origin. |
| PlanWorkspace | start date, 15 slots, draft/saved revisions, dish IDs/servings, findings | Proposed, saved and changed states distinct. Replace/skip/edit never deduct. Missing metadata/archived references need resolution. |
| ExceptionReview | exact draft revision/violations/slots, unchecked consent controls | Exclusions have no relaxation control. Each soft exception explicitly accepted; changed draft clears permissions. Save shows retained exceptions. |
| ShoppingView | exact plan/draft reference, stock version, aggregate totals/shortages | Label unresolved lines and fractional count estimates; refresh after changes; no purchase/stock mutation action. |
| CookingSelection | eligible library selection or explicit outstanding instances, servings and optional links | Show exactly which dishes will complete. Unlinked selection explicitly leaves plans unchanged. Distinct recipes require distinct events. |
| ActualQuantityEditor | estimated canonical amounts and edited actual amounts | Explain disclosed precision; whole-count correction required; changes create new preview. No hidden round-up or stock write. |
| ConsumptionPreview | bound preview ID, source, amounts, stock version and links | Before/after balances and completion changes visible. Confirm is a separate explicit action; Cancel changes no domain state. |
| History / UndoReview | recorded events and safe-undo preview | Preserve original/compensation evidence; list stock/link conflicts. Explicit Confirm Undo; blocked undo offers separately confirmed manual edit. |
| ErrorPanel / WaitingStatus | typed code, safe message, affected fields, request status | Non-streaming waiting/final result; actionable retry/reload/correct controls. No success claim without server outcome. |

## Proposed API interaction catalog

Names below are design proposals, not implemented endpoints. Each request carries validated contracts and correlation; write preconditions include expected revisions. C01 routes to application services, not directly to model/DB. Read/preview verbs do not change business stock/events/completion. Technical preview storage is permitted.

| Page / interaction | Proposed request | Service / typed result |
| --- | --- | --- |
| Preferences read/save | GET /preferences; PUT /preferences | C02 Preferences / InvalidInput or RevisionConflict |
| Inventory view/manual edit | GET /inventory; POST /inventory/edits | C04 InventorySnapshot / InvalidQuantity, UnsupportedUnit, RevisionConflict |
| Search/detail/coverage | GET /recipes; GET /recipes/{id}; GET /recipes/coverage | C03 RecipeCandidates/RecipeRecord/CoverageReport |
| Import preview/review save | POST /recipe-import-previews; POST /recipes | C03 RecipeImportPreview/RecipeRecord / ImportBlocked or IneligibleRecipe |
| Variant preview/approval | POST /recipe-variant-previews; POST /recipe-variant-approvals | C03 RecipeVariantPreview/RecipeRecord / VariantApprovalRequired |
| Archive | POST /recipes/{id}/archive | C03 reviewed catalog update / RevisionConflict; retained historic references |
| Generate/revise proposal | POST /plan-proposals; POST /plans/{id}/remaining-proposals | C08 PlanningProposal / ModelUnavailable, Timeout, InvalidPlan |
| Read/edit preview/save | GET /plans/{id}; POST /plan-change-previews; POST /plan-saves | C05 SavedPlan/PlanDraft / PermissionRequired, RevisionConflict, IneligibleRecipe |
| Shopping | POST /shopping-previews | C05 ShoppingList / unresolved lines; no domain write |
| Save annotation/skip | POST /plan-saves | C05 explicit manual resolution / SavedPlan; no stock effect |
| Cooking preview | POST /cooking-previews | C06 ConsumptionPreview / QuantityReviewRequired, IneligibleRecipe |
| Confirm cooking | POST /cooking-confirmations | C06→C10 CookingResult / StalePreview, InsufficientStock, LinkedDishConflict, IdempotencyConflict |
| History/outcome recovery | GET /cooking-events; GET /command-outcomes/{request_id} | C06/C10 safe recorded event/outcome or explicit not-found |
| Undo preview/confirm | POST /undo-previews; POST /undo-confirmations | C06→C10 UndoPreview/UndoResult / UnsafeUndo, AlreadyUndone, IdempotencyConflict |

Backend derives the action context for an interactive confirmed write and verifies preview binding; a JSON consent claim from an agent tool is insufficient. C08 has no routes/tools for write operations. Implementation details of request validation and local process boundaries belong to NFR design, without adding remote-user authentication scope.

## Essential user flows and recovery

1. Planning: edit preferences → generate while waiting → inspect source-linked 15-slot proposal/findings → explicitly permit exact soft exceptions if needed → Save reviewed revision. Replacement/skip produces a draft and a fresh validation. Cancelling preserves saved plan and stock.
2. Actual cooking: select recipe/dish and explicit links → inspect estimates → correct actual amounts/counts → create preview → inspect source, before/after balances and dish completion → Confirm once. A lost response retains the same request ID/content for retry/outcome lookup. Never rebuild a changed intent under that ID.
3. Stale/short stock: show affected ingredient or changed recipe/exclusion/link; preserve form inputs, disable stale Confirm; refresh/restock or correct explicitly → new preview and new command. Do not retry a different amount silently.
4. Undo: select recorded event → show exact restoration/reopening and guard findings → explicit Confirm Undo if safe. A changed linked dish or later stock change rejects the whole operation; manual correction is a separately saved action and does not erase the event.
5. Remaining meals: confirmed cooking/undo refreshes stock and outstanding demand; optional agent adjustments remain a proposal until saved. One completed dish does not close an unfinished multi-dish meal. Takeout/leftovers annotate only and never show a new deduction.
6. Provider/import failures: show truthful bounded failure, leave local saved data usable, offer explicit retry or pasted-source route where appropriate. Do not switch to billing/paid provider or model-invented recipes.

## Accessibility and acceptance obligations

Use visible labels, predictable keyboard order and keyboard activation for all core controls. Validation summaries identify individual fields and retain entered values. Status/source/unsaved/committed distinctions must use text, not color alone. Confirmation summaries explain exact effects, not just a generic OK button. Set focus to actionable validation summaries/results in the eventual UI where supported. Revisit long forms without losing reviewed state; navigation away never confirms a mutation.

Example UI acceptance: Given an agent proposal, when navigation is closed, then no plan is saved. Given a fractional count, when preview is submitted without correction, then identify the count field and block confirmation. Given an uncertain confirmation response, when retried unchanged, then show the original event once. Given a blocked undo, then show both unchanged stock and linked dish state with separate manual-correction navigation. These complement P01/P06/P08/P10 and future keyboard/integration tests; no UI tests have run yet.


## Explicit approval record

The team approved the four Functional Design artifacts and their explicit refinement amendments by replying to the artifact approval request. Recorded at 2026-12-08T22:21:02Z. Earlier generation/review descriptions above describe the process before this approval. No implementation or later-stage approval is inferred.

## Authorized UX revision

Discover is now the recipe-first entry point: responsive bento inspiration/plan/pantry tiles, searchable/filterable image cards and View/Add/Cook actions. Primary rail destinations are Discover, My plan and Pantry; History, Manage recipes and Preferences remain accessible as secondary icons, with keyboard labels/tooltips and selected/hover/press/focus states. Rail width is 82px on desktop and 66px at the narrow breakpoint; main content uses the remainder.

My plan supports a visible five-day manual draft as well as optional AI assistance. An empty slot is not an implicit skip: save validation requires chosen dishes or explicit skip. Agent validation still requires fifteen nonempty generated slots. Selected draft demand can be previewed without saving. Actual cooking/undo confirmation and atomic stock/event/link/idempotency boundaries remain intact.

Two locally generated six-tile food atlases provide twelve illustrative categories, never represented as source photography. Only assets/food is served by the local API static mount. Source catalogue amounts/approvals are unchanged. Fixed first-party presentation code scrolls to the top on view changes; no imported/model/user JavaScript is executed.

Proposal/import requests show structural shimmer skeletons with reduced-motion support. Successful actions show rounded black/white native toasts; errors and consent findings remain persistent. Native controls retain stable widget keys and accessible labels.

Actual generation verification: 68 seeded tests passed; browser checks covered desktop/narrow layout, image delivery, raised selected rail, toast colors/corners, and skeleton visibility during a real model request. The resulting proposal stayed unsaved; temporary test draft cleared. Formal ten-case evaluation, performance and fresh-machine evidence remain future Build and Test work. Revised code approval remains pending.

## AI planning action contrast

Popover primary actions use white labels on forest green, darker hover/active backgrounds and a visible focus outline. Disabled actions use a light neutral background with readable dark text. Streamlit popovers render outside stMain/stDialog; their labels require an explicit stPopoverBody style scope. This presentation correction adds no new model call or write behavior.


## Quantity presentation correction — user-requested

Use one presentation-only formatter across shopping, recipe details, inventory, cooking balance previews, history and undo. Round displayed quantities half-up to at most two decimal places, strip trailing zeros, and prefix approximate results with ~. Nonzero magnitudes below 0.01 display as <0.01 (or >-0.01), never zero. Keep units unchanged and do not round fractional counts to whole items in read-only views. Calculations, API values, stored balances, confirmation payloads and existing whole-count validation remain unchanged. Editable cooking suggestions retain the existing three-decimal policy; tiny nonzero inputs use compact numeric scientific notation. Recipe editing must retain original exact amounts to avoid silent write changes. No new requirements or stories are needed: this implements the existing readable-preview usability requirement.

Targeted generation plan: add app/quantity_display.py; replace read-only quantity renderers in app/ui.py; add tests/examples/test_quantity_display.py; update frontend summary and audit; run regression tests. User explicitly requested correction across all decimal displays. Final team acceptance remains pending.


## Pantry custom-ingredient form correction

The ingredient selector is outside the submission form so selecting Other ingredient triggers an immediate UI rerun and reveals New ingredient name before the first save. Name, unit, amount and change type remain inside the form; changing the selection never writes inventory. Save ingredient confirms setting or adding an amount; deletion uses the separate row confirmation described below. A blank custom name fails validation without a write and preserves editable values for correction. Switching back to a catalogue ingredient uses that selected identity, not a previous custom name. This implements FR-06 / US-02 without changing backend contracts, confirmation rules or recipe eligibility.

## Pantry row deletion

Each inventory row displays its ingredient, compact amount/unit and a Delete button. Clicking Delete opens an inline confirmation naming that ingredient, with Cancel and Delete actions. Opening or cancelling does not write inventory. Confirmation submits the selected stored line and its captured inventory version to the existing removal endpoint; changes since selection invalidate the confirmation and require a fresh selection. Success removes the row and clears confirmation state, so reruns cannot repeat the removal. The edit form offers only Set amount and Add amount. No recipe, cooking history or backend contract changes are required (FR-06 / US-02).

## Recipe archive feedback

Successful archival queues a named success message for the next render, after the archive request succeeds. The refreshed management view shows the message, excludes archived recipes and resets archive confirmation before another recipe can be selected for archival. An empty search result displays No matching recipes. Failed requests retain the existing error feedback and never show success. Historical recipe references remain preserved by the existing backend.
