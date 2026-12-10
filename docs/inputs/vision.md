# Product Vision — Current Product

Pantry & Plan helps people who cook for themselves or others decide what to eat, organize five days of breakfast/lunch/dinner, and keep shopping needs and inventory consistent as meals change.

## Product scope

- Save one local profile with exclusions, 1–10 diners and meal-time preferences; allow meal-specific overrides.
- Browse a library of 45 reviewed, source-attributed Chinese/Western recipe adaptations; manually maintain inventory.
- Build a five-day plan manually or request an AI proposal. Replace, skip or adjust dishes and servings; save explicitly.
- Calculate scaled ingredient requirements and shopping shortages using deterministic logic. Planning never deducts stock.
- Review actual cooking quantities and separately confirm an atomic, once-only stock deduction. Link completion only to explicitly selected saved dishes.
- Preserve history and support separately confirmed safe undo. Takeout/leftovers are annotations, not a separate portion inventory.
- Request changes to remaining meals after stock changes; proposals do not overwrite saved plans automatically.

## Why an LLM and how it works

The LLM interprets the planning request and chooses recipes from eligible attributed candidates. The coordinator first reads preferences/inventory and retrieves catalogue metadata. The model calls validate_plan and can revise once from deterministic feedback. It does not independently choose inventory/retrieval tools or perform authoritative arithmetic. Scaling, shopping, hard exclusions and writes belong to deterministic services; persistent changes require explicit user actions. Infeasible requests and provider errors must be reported honestly.

## Boundaries

One local user/profile; no accounts, cloud deployment, general internet search, cookware matching, purchasing/pricing, image recognition or medical nutrition advice. Supported user-initiated recipe URL import and pasted-source review are separate from AI planning; new records require provenance, permission and completeness review. Generated illustrations are not source photographs. No guarantee of allergy safety or future model quota/access.

## Current delivery state

Core human functional walkthrough and the personal plan-save retest passed on 2026-12-09 (Danying, member-reported). Five personal laptop runs and Yuyi Long’s fresh-laptop README setup are team-confirmed. Coverage limits are retained in reports/team-acceptance.md. Final team Build and Test approval, final publication and external course delivery remain pending. Operations is not started. Dedicated keyboard testing is not required; no accessibility certification is claimed.

See [requirements](../../aidlc-docs/inception/requirements/requirements.md), [current evidence](../../aidlc-docs/construction/build-and-test/current-baseline.md), [collaboration](../COLLABORATION.md), and the [historical input snapshot](history/vision-before-body-reconciliation.md). Historical questions/approvals have not been rewritten.
