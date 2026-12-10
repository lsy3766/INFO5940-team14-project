> Historical report: findings and test counts below describe the original review. For current status, see [team acceptance](team-acceptance.md) and [current baseline](../aidlc-docs/construction/build-and-test/current-baseline.md). Earlier pending items are not new current requirements.

# Corpus Readiness — Actual Acquisition Findings

Status: Exact 45-record adaptation batch explicitly approved in chat; catalogue validation PASSED with both cuisines and three meal tags. Earlier candidate-investigation sections below are historical evidence; fictional tests never count.

## Evidence

- open-recipe-corpus: downloaded 3,013 structured metadata records and English text to temporary files. Data licence declares CC BY-SA 4.0 with attribution/share-alike/change marking; adoption would require preserving per-record credits, source/history links, changes and the data licence. Original sources include Polish Wikibooks/public-domain cookbooks; English content is marked machine-translated. No claim that translations are independently verified.
- Mechanical prefilter found seven candidates with English text, servings 1–10, supported meal category, known prep/cook time and only quantified g/kg/ml/l/pcs ingredients. Zero of those is tagged Chinese. These seven are candidates, not accepted records: names/alignment/provenance/classification still need review. Strict prefilter IDs and download SHA are reproducible using scripts/acquire_recipes.py; source-manifest.json records hash.
- All eleven metadata records tagged Chinese include unsupported or missing quantities; examples include spoon measures, cloves/bunches, to-taste amounts or absent prep time. Did not silently equate household measures to ml/g, infer quantities, delete seasonings or turn nulls into zero.
- Copper declares CC-BY 4.0 for its downloadable summary dataset. That summary contains names/times/ingredient names/source links, but no ingredient quantities or full steps. A full-page sample includes unmeasured water/fat and no clearly identified serving value; summary licence alone is not treated as established full-page reuse permission. Not adopted.
- Open Recipe Archive index/README claim historical public-domain collections. No complete metric English/Chinese record set validated there yet. Inspection of a claim is not acceptance of all data.

## Required resolution

Retain existing bounds. A permissible route is an explicitly marked recipe-specific adaptation review: preserve attributable originals, propose exact supported quantities/time/serving/classification fields as changes, then obtain real team review before eligibility. Proposed corrections are not facts found in sources. Alternatively use a team-supplied permitted complete metric dataset. Do not lower the 45 floor, accept incomplete records or invent team approval.

See the focused question in aidlc-docs/construction/plans/uow-01-corpus-resolution-questions.md. The source issue blocks step 8 and downstream completion in the approved sequential plan, not the already tested inventory core. No source choice or recipe correction was made for the team.


## Actual route answer and review batch

At 2026-12-08T23:05:11Z, team selected A with a reason: prepare attributable amendments for review; no permitted complete team-supplied dataset available. All actual answer text retained in audit. Created 45 pending candidates (6 Chinese/39 Western), all three meal labels represented. Proposed ingredient doses, classification and source-method precedence are not source facts. Full original translated steps, numeric source quantities, attribution/history/revision, change lists and review points are retained in data/recipes/proposed-adaptations.json; data licence is in LICENSE.md. No images imported and no application code licence changed.

Batch SHA-256: 1c541d3538731a7902610d277642ca343c3b35626643ac0e8b6dff5024d21d32. Team must review aidlc-docs/construction/plans/uow-01-corpus-batch-review.md, resolve substantive per-record concerns and explicitly approve this concrete batch before any eligibility promotion. Source English is machine-translated; source-method completeness/quantity allocation and timings are review items, not independently verified culinary facts. Every candidate remains unreviewed; real accepted corpus count is still zero. No 45-floor or code-generation completion claim.


## Resolved concrete batch approval

At 2026-12-08T23:43:33Z, direct unambiguous team approval resolved the duplicated route-answer ambiguity; original snapshots/answers preserved. catalogue has 45 reviewed source-derived recipes with approved amendments and per-record attribution; validator passed. Source/batch investigation history is not rewritten into a claim that original source quantities were already complete. Formal application usefulness/performance acceptance still pending.
