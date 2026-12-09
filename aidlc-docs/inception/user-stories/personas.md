# Cooking Assistant — Personas

Status: Revision 2 explicitly approved by team answer A with rationale, recorded at 2026-12-08T21:38:20Z. Revision 1 historical approval remains unchanged. Product scope and story acceptance criteria are unchanged; proceed to Functional Design planning, not automatic artifact/code approval.

## Evidence and interpretation

These are illustrative design archetypes, not interview participants or empirical research. Their goals and constraints derive from approved requirements and team answers: a busy individual is the priority user; one local profile; party size 1–10; shared dishes without a one-dish-per-person rule; editable plans; cooking confirmation; annotation-only leftovers. The concrete situations below are hypothetical design examples proposed for review, not claims that the team or users experienced them. No names, ages, occupations or interview quotations are invented.

## P-01 — Solo cook fitting meals around a busy day

### Situation and current workaround

Primary context: deciding meals for one person while managing limited cooking time and a manually maintained pantry. Illustrative situation: the user has rice and eggs at home, wants breakfast within 15 minutes and lunch/dinner within 45 minutes, and currently compares saved recipe pages with a separate shopping note. They repeatedly check the same ingredients and mentally reconcile the shopping note when choosing a different dinner. This workaround is a design hypothesis, not research evidence.

### Trigger and desired outcome

The trigger is “I need a realistic plan for the next five days, but I may change my mind.” Success means seeing the 15 meal slots, attributable recipes, exclusions and shortages together; saving a feasible plan with at most one requested revision; and retaining control when a planned meal is skipped or replaced.

### Specific friction and behavior assumptions

- The user wants less meal-decision work, not an automatic commitment to eat every suggested meal. They need to distinguish a proposal from a saved plan and from actual cooking.
- A plausible on-hand quantity may be stale. They should be able to correct stock explicitly without pretending a cooking event occurred.
- If they cook less than the recipe estimate, an editable consumption preview is more useful than automatically deducting the recipe's default quantities.
- If model access fails, an honest error and continued access to stored recipes/inventory are preferable to a fabricated “completed” plan; offline model generation is not promised.

### Scenario and recovery example

Hypothetical acceptance illustration: the plan suggests 300 g of rice consumption from 500 g in stock. The user changes actual use to 250 g, reviews the remaining 250 g, and confirms once. A repeated confirmation must not deduct again. If the user instead orders takeout, a saved annotation changes the meal record but stock stays unchanged. These examples restate approved story criteria, not implementation results.

### Primary and supporting story links

Primary journey: US-01 preferences, US-02 inventory, US-03 eligible recipes, US-06 planning, US-09 shopping, US-10 plan changes, US-11/12 actual cooking, US-17 annotations. Recovery: US-05 import correction, US-07 permitted relaxation, US-13/14 stale/insufficient stock, US-15 undo, US-19 service failure. US-04/18 are optional recipe-import/variant paths; US-08/16 support later serving and remaining-meal changes.

### Design implications and success checks

Show current stock and recipe provenance alongside planning outcomes; label drafts and saved results; make actual-use correction and cancellation visible; never deduct while planning/previewing. English keyboard-operable core flows and clear validation/error messages remain required. Evidence of success comes from the original AC-01–AC-08 and story scenarios, not the persona narrative alone.

## P-02 — Occasional shared-meal cook adapting the same local plan

### Situation and current workaround

Alternative context within the same one-profile product: a person usually plans locally but sometimes prepares a shared meal for 2–10 diners. Illustrative situation: a dinner changes from two diners to four; two shared dishes use rice, and part of the cooked food will be eaten later. The user currently rescales ingredients separately for each dish and may subtract the same pantry stock twice when making a shopping note. This is a proposed usage hypothesis, not an observed household or a request for multiple accounts.

### Trigger and desired outcome

The trigger is a changed meal-specific diner count, not a new user joining the application. Success means correctly scaled dish combinations, one aggregate shortage calculation, reviewed actual cooking quantities, and leftover/takeout annotations that never deduct original ingredients twice.

### Specific friction and behavior assumptions

- Multiple shared dishes must not be mistaken for one dish per person. Per-meal overrides need to remain separate from defaults for the other 14 slots.
- Unsupported conversions must remain visible: “two onions” cannot silently become grams, and volume cannot become weight without a supported reviewed conversion.
- Stock can be edited between preview and confirmation even without concurrent users; a stale preview must be refreshed rather than accepted because it looked valid earlier.
- Undo corrects an erroneous recorded deduction, not the fact that someone ate leftovers. The original event stays in history and compensation cannot run twice.

### Scenario and recovery example

Hypothetical acceptance illustration: scaling a 150 g/two-serving recipe to four requires 300 g. Two selected dishes needing 300 g and 400 g share one 500 g stock balance, so the shopping shortage is 200 g, not zero or 700 g. Cooking is recorded using actual corrected use and one explicit confirmation. A later leftover meal is only an annotation; the application neither tracks leftover portions nor repeats the raw-ingredient deduction.

### Primary and supporting story links

Primary journey: US-08 serving/shared-dish adjustment, US-09 aggregate shopping, US-10 meal changes, US-11/12 preview/confirmation, US-13/14 refresh/correct stock, US-15 undo, US-16 remaining meals and US-17 annotations. Supporting setup/content: US-01–US-04 and US-18. US-05/07/19 provide import, constraint and service recovery when needed. These priorities differ from P-01 while all approved features remain accessible to either context.

### Design implications and success checks

Make meal-specific diner counts and shared-dish quantities visible; aggregate inventory credit once; show stale/shortage conflicts before commit; separate cooking confirmation, undo and meal annotation controls. Default appetite is common, not per-person. Success is measured by the same approved arithmetic, non-mutation and exactly-once criteria, without adding guest accounts or leftover inventory.

## Differentiation and scope consistency

| Dimension | P-01 | P-02 |
| --- | --- | --- |
| Primary decision | Reduce daily meal-decision effort while retaining flexibility | Adapt a particular meal's dish combination and quantities |
| Typical planning context | Usually one serving; edits/skips driven by changed plans | Meal-specific change to 2–10 diners within one profile |
| Main arithmetic risk | Estimated versus actual use and stale stock | Scaling multiple dishes and double-crediting pantry stock |
| Recovery emphasis | Cancellation, infeasibility and provider failures | Re-preview, shortage correction, undo and leftovers |
| Shared boundaries | Hard exclusions, explicit confirmation, attributed eligible recipes, no paid fallback | Same; no multi-user or independent appetite model |

No approved FR/NFR/AC value is changed. Stories retain their original acceptance criteria and both persona references; the primary/supporting links above refine review emphasis, not permissions or story assignment. The existing component and unit maps remain valid. Team answer A confirms these illustrative contexts fit the product because they make needs/priorities more concrete without changing approved requirements. This rationale was actually supplied for Revision 2, not invented for earlier decisions.

## Revision review gate

Revision 2 approval received; continue to UOW-01 Functional Design planning. No subsequent Functional Design or code is auto-approved. Actual review reasoning is preserved in the continuation plan and audit, not retroactively inserted into historical answers.
