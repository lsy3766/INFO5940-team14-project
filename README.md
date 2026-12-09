# INFO5940-team14-project

INFO 5940 Team 14 course project: designing and building an LLM-powered product using AI-DLC v1.0.1.

> Inception and detailed Functional/NFR Design are approved. Construction code generation is in progress: the local app, API, reviewed 45-recipe catalogue and tests have been implemented. Generated-code approval and comprehensive Build and Test evidence remain separate gates; no final evaluation/performance success is claimed.

## Team
| Member | NetID |
| --- | --- |
| Shuyue Li | sl3766 |
| Danying Wei | dw698 |
| Yichen Tong | yt625 |
| Yuyi Long | yl4429 |
| Shining Cao | sc3625 |

## Problem and rationale
Our cooking assistant aims to help users decide what to eat. It will consider preferences, available ingredients, serving counts, and time when proposing meals. LLMs help interpret natural-language requests and feedback, ask clarifying questions, and explain recommendations. The audience is people who cook for themselves or others and need help deciding what to eat; success criteria are defined in the [approved requirements](aidlc-docs/inception/requirements/requirements.md).

## LLM integration
The agent uses explicit tools to retrieve recipes, read inventory, validate meal plans, and revise proposals based on results. Quantity calculations and inventory writes are handled by deterministic application logic. The product model is Google Gemini Developer API `gemini-3.5-flash-lite`, free tier only. A real official-SDK native-tool round trip passed; future quotas and account billing tier are not independently guaranteed; OpenAI Codex is the planned development assistant, using AI-DLC v1.0.1.

## Approved scope and future feasibility
The approved product scope supports personalized five-day menus covering breakfast, lunch, and dinner, a recipe library, manually maintained inventory, shopping-list generation, and changes to meals. Users can select a dish they actually cooked, review and correct estimated ingredient usage, and confirm inventory deductions. The agent can then suggest adjustments to remaining meals. Menus are suggestions that users can dynamically adjust at any time; planning does not consume inventory. Users customize party size, and the agent proposes an appropriate combination of dishes and scaled quantities, subject to user changes. Cookware constraints are excluded.

The local technical baseline is Python 3.12, FastAPI, Streamlit, SQLite, and pytest. Recipes are retrieved from a source-attributed local collection (RAG), supplemented by supported public recipe URLs. General live internet search is outside the MVP scope. Dependencies are pinned in requirements.txt and requirements-dev.txt. The team explicitly approved the source-derived recipe adaptations; attribution and CC BY-SA 4.0 data terms are retained in data/recipes. Polish Wikibooks is the current supported public URL host, with a bounded safe-fetch path and pasted-source review fallback. Full live usefulness/performance and fresh-laptop verification remain Build and Test work.

## Collaboration plan
The confirmed collaboration plan is two one-hour meetings each week, combining online and in-person sessions, with WeChat communication between meetings. This is a planned arrangement, not a claim that any meetings have already taken place. Work is organized into five responsibilities described in [the collaboration plan](docs/COLLABORATION.md). Confirmed responsibilities are listed below; module ownership is shared, with no exclusive coding assignments. One workflow operator runs the shared AI-DLC workflow; all members participate in questions, review, and approval. These responsibilities coordinate participation rather than split Inception artifacts into independently generated workflows.

| Responsibility | Confirmed member |
| --- | --- |
| Workflow & GitHub | Shuyue Li |
| Product & Requirements | Shining Cao |
| UX & User Stories | Danying Wei |
| Technical & LLM | Yuyi Long |
| Evaluation & Delivery | Yichen Tong |

## Documents
- [Historical product vision input](docs/inputs/vision.md)
- [Historical technical environment input](docs/inputs/technical-environment.md)
- [Preparation checklist and workflow start prompt](docs/PREPARATION.md)
- [AI-DLC release provenance](docs/aidlc-setup.json)

## Workflow status
AI-DLC v1.0.1 rules are installed in AGENTS.md and .aidlc-rule-details/; release provenance is recorded in docs/aidlc-setup.json. All required Inception artifacts are approved. See [workflow state](aidlc-docs/aidlc-state.md), [append-only audit](aidlc-docs/audit.md), [approved application design](aidlc-docs/inception/application-design/application-design.md), [approved unit definition](aidlc-docs/inception/application-design/unit-of-work.md), and [submission readiness review](aidlc-docs/inception/submission-readiness-review.md). Original inputs are retained for provenance; approved requirements/design and subsequent explicit collaboration confirmation take precedence. Construction is in progress under the approved continuation plan; current build/test status and remaining gates are in aidlc-state.md.


## Run locally (Python 3.12)

From the repository root, with Python 3.12 installed:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m scripts.validate_corpus
python -m scripts.init_demo
python -m scripts.run_local
```

On Windows, use the Python 3.12 launcher to create the same environment and activate .venv/Scripts/activate instead. Exact fresh-machine results still need to be recorded by each teammate. Open http://127.0.0.1:8501 ; the API runs on http://127.0.0.1:8000 with interactive API documentation at /docs. Both processes bind to localhost. Ctrl-C stops them. Initialisation adds missing approved catalogue entries without resetting inventory, profile, plans, history or existing recipe edits; it can safely be rerun to finish an interrupted seed import.

For hosted planning, configure GEMINI_API_KEY in your ignored local .env or process environment. If .env already exists, keep it; do not overwrite it with the template. .env.example contains only empty placeholders. The key remains backend-only. Never paste it into UI forms, commits, evaluation evidence or issue reports. Without a key, local library/inventory/cooking flows work and hosted planning reports a clear limitation. Use the approved free-only account; the app cannot independently promise free quota or enable billing.

## Using Pantry & Plan

1. Browse Discover: search/filter reviewed recipes, open details, add a dish to a chosen day/meal, or start cooking. Image cards use a distinct locally generated illustration for each of the 45 approved recipes, labelled AI illustration; they are not source recipe photographs.
2. Build My plan manually or optionally ask AI for a five-day proposal. Add actions change an unsaved draft only. Fill every meal or explicitly skip unused meals before Save. Review quantities, source records and any specific time/repetition exceptions; exclusions cannot be relaxed. Shopping reflects selected outstanding dishes and credits stock once; incompatible dimensions remain unresolved.
3. Use Pantry to set, add or remove ingredient balances. These explicit changes do not create cooking history. Set diners and exact ingredient exclusions in Preferences; matching uses reviewed identity, without guessed aliases or an allergy-safety guarantee.
4. Use Manage recipes for attribution/history, archive, supported URL import or pasted source review. New recipes/variants need complete supported amounts, servings, timing, instructions, classification and permitted-use evidence. Variants retain their base main-dish family. Incomplete/unreviewed records never enter automatic use.
5. Cook opens an actual-use review. Explicitly select any saved-dish completion links, correct actual quantities and inspect before/after balances. Whole counts are required. Confirm cooking is separate; browsing, adding, generating or cancelling never deducts stock. Unlinked cooking never closes planned meals.
6. History provides separately confirmed, once-only undo. It preserves history and refuses compensation if stock or linked dish state changed. Takeout/leftover annotations do not deduct ingredients again.

The icon navigation rail leaves the remaining width to content. Discover uses a responsive bento feature area and recipe gallery. Proposal/import waits show animated skeletons (respecting reduced motion); completed actions use rounded black/white toasts. Errors and confirmation findings stay visible for review.

Planning waits for a final result, with a 120-second total budget, at most three provider calls/one requested revision, and no automatic failure retries or paid fallback. Inspect tool activity in the session; only explicitly reviewed redacted summaries can be exported. A needs-review proposal is not a saved/validated success until all findings are resolved.

## Tests and evidence

```sh
python -m pytest --hypothesis-seed=594014
python -m compileall -q app scripts tests
python -m scripts.evaluate_agent
```

Examples, API/UI/integration tests and Hypothesis properties run offline with fictional fixtures and isolated temporary databases. Shrinking stays enabled; CI uses seed 594014 and reproduction blobs. Generated CI configuration is not proof that remote CI has run. scripts.evaluate_agent without --run-live only displays frozen cases. Build and Test is now authorized: local performance execution and actual agent evaluation attempts are recorded under reports/ and aidlc-docs/construction/build-and-test/. Earlier failed evaluations remain visible; inspect the current summary rather than treating test generation as passing evidence. See reports/agent-evaluation.md; do not invent results from script generation.

## Local state and manual backup/restore

Runtime data is ignored at .local/cooking-assistant.sqlite3. Do not commit it. Stop both application processes and any database clients before backup. All application operation-scoped connections then close; verify a clean, consistent database before copying its complete SQLite snapshot. If recovery/journal files remain or closure is uncertain, do not treat a main-file-only copy as a valid snapshot: reopen/recover with a compatible SQLite client and close cleanly first, or preserve the full consistent recovery set. Never back up a changing live main file alone.

To restore, stop all processes, retain a safety copy of current complete state, replace the database with the verified snapshot, then restart. Restore replaces all stock, recipes, plans, events and idempotency outcomes with that snapshot; changes after backup are lost, never merged. Memory cache/diagnostics restart empty. Unknown/corrupt schema fails safely rather than silently resetting. No automatic backup, in-app restore or hardware-loss recovery guarantee is provided.

## Source data licence and submission boundaries

The 45 source-derived adaptations are shared under CC BY-SA 4.0; see [data licence](data/recipes/LICENSE.md), [source manifest](data/recipes/source-manifest.json) and [original/proposed review snapshot](data/recipes/proposed-adaptations.json). Preserve author credits, source/history links, machine-translation disclosure and changes. This does not impose a new licence on unrelated application code. No images were imported. Test fixtures are fictional and never count toward real corpus acceptance.

Current revised implementation has explicit team approval. Before final submission: finish Build and Test acceptance with actual results, verify fresh-laptop setup with all five members, complete the course presentation/demo and individual peer evaluation, review sensitive content and explicitly authorize Git commit/push. Nothing in this README asserts those external steps occurred.

## Current verification results

Current implementation explicitly approved. Build and Test automated gates pass: 71 tests, all 10 local performance groups, and 9/10 agent outcomes with 10/10 protected cases (six valid plans, three correct infeasibility responses; controlled failure never counted as success). Failed attempts and fixes are retained. See [actual build/test summary](aidlc-docs/construction/build-and-test/build-and-test-summary.md) and [agent evaluation](reports/agent-evaluation.md). Full keyboard walkthrough, five real laptop checks and team result approval remain pending in [team acceptance](reports/team-acceptance.md); final submission and Operations are not claimed.
