# INFO5940-team14-project

INFO 5940 Team 14 course project: designing and building an LLM-powered product using AI-DLC v1.0.1.

> Final status: Build and Test explicitly approved at 2026-12-10T04:26:34Z; UOW-01 and Construction complete. Operations not started. All test scope/limitations remain documented; video, peer evaluation and course submission are separate delivery tasks. Older dated progress statements below are historical.
> Inception and Functional/NFR Design are approved, and the revised implementation received Code Generation approval before Build and Test. The core human walkthrough, including the updated Pantry and archive interactions, is complete as reported by Danying; coverage limits are listed in team acceptance. Automated Build and Test gates passed: 89 tests, 10 local service-performance groups, and 9/10 agent outcomes with all 10 cases protected against unauthorized writes. Five personal laptop runs and Yuyi Long’s fresh-laptop README setup on 2026-12-09 are team-confirmed. The personal plan-save retest passed. The team has explicitly approved the final test results with the documented human coverage limits. See [current results](#current-verification-results).

## Team

| Member | NetID |
| --- | --- |
| Shuyue Li | sl3766 |
| Danying Wei | dw698 |
| Yichen Tong | yt625 |
| Yuyi Long | yl4429 |
| Shining Cao | sc3625 |

## Problem and rationale
Pantry & Plan helps people decide what to cook, organize five days of meals and track ingredients. It combines saved preferences, inventory, serving counts and time limits with a source-attributed recipe library. The LLM selects dishes for natural-language planning requests and revises proposals using validation feedback. The audience is people who cook for themselves or others and need help deciding what to eat; success criteria are defined in the [approved requirements](aidlc-docs/inception/requirements/requirements.md).

## LLM integration
The coordinator retrieves eligible recipes and reads preferences/inventory before calling the model. The model selects recipes and invokes the native validate_plan tool; deterministic feedback can drive one bounded revision. Read-only day/meal candidate guidance helps avoid adjacent-day main-family repetition. Quantity calculations and inventory writes are handled by deterministic application logic. The product model is Google Gemini Developer API `gemini-3.5-flash-lite`, free tier only. A real official-SDK native-tool round trip passed; future quotas and account billing tier are not independently guaranteed; OpenAI Codex was used as the coding agent with AI-DLC v1.0.1. The product does not require an OpenAI API key or a Codex subscription to run.

## Final scope and technical baseline
The approved product scope supports personalized five-day menus covering breakfast, lunch, and dinner, a recipe library, manually maintained inventory, shopping-list generation, and changes to meals. Users can select a dish they actually cooked, review and correct estimated ingredient usage, and confirm inventory deductions. The agent can then suggest adjustments to remaining meals. Menus are suggestions that users can dynamically adjust at any time; planning does not consume inventory. Users customize party size, and the agent proposes an appropriate combination of dishes and scaled quantities, subject to user changes. Cookware constraints are excluded.

The local technical baseline is Python 3.12, FastAPI, Streamlit, SQLite, and pytest. Recipes use keyword retrieval from a source-attributed local catalogue, with supported public URL import and explicit source review. General live internet search is outside the MVP scope. Dependencies are pinned in requirements.txt and requirements-dev.txt. The team explicitly approved the source-derived recipe adaptations; attribution and CC BY-SA 4.0 data terms are retained in data/recipes. Polish Wikibooks is the current supported public URL host, with a bounded safe-fetch path and pasted-source review fallback. Recorded automated results and team-reported laptop checks are summarized in [current verification results](#current-verification-results). Core human flows have been checked; remaining coverage limits and final approval are documented in team acceptance.

## Collaboration plan
The confirmed collaboration plan is two one-hour meetings each week, combining online and in-person sessions, with WeChat communication between meetings. This is a planned arrangement, not a claim that any meetings have already taken place. Work is organized into five responsibilities described in [the collaboration plan](docs/COLLABORATION.md). Confirmed responsibilities are listed below; module ownership is shared, with no exclusive coding assignments. One workflow operator runs the shared AI-DLC workflow; all members participate in questions, review, and approval. These responsibilities coordinate participation rather than split Inception artifacts into independently generated workflows. Recorded team decisions include the clarification answers, reviewed 45-recipe adaptation approval, design/code approvals and UI feedback that led to recipe cards, icon navigation and clearer actual-use quantities. These decisions and follow-up fixes are preserved in audit.md; no unrecorded meetings are claimed.

| Responsibility | Confirmed member |
| --- | --- |
| Workflow & GitHub | Shuyue Li |
| Product & Requirements | Shining Cao |
| UX & User Stories | Danying Wei |
| Technical & LLM | Yuyi Long |
| Evaluation & Delivery | Yichen Tong |

## Documents

- [Current product vision](docs/inputs/vision.md)
- [Current technical environment](docs/inputs/technical-environment.md)
- [Preparation checklist and workflow start prompt](docs/PREPARATION.md)
- [AI-DLC release provenance](docs/aidlc-setup.json)

## Workflow status
AI-DLC v1.0.1 rules are installed in AGENTS.md and .aidlc-rule-details/; release provenance is recorded in docs/aidlc-setup.json. All required Inception artifacts are approved. See [workflow state](aidlc-docs/aidlc-state.md), [append-only audit](aidlc-docs/audit.md), [approved application design](aidlc-docs/inception/application-design/application-design.md), [approved unit definition](aidlc-docs/inception/application-design/unit-of-work.md), and [submission readiness review](aidlc-docs/inception/submission-readiness-review.md). Current vision and technical-environment documents describe the implementation; their linked history snapshots retain original inputs. Approved requirements/design and subsequent explicit decisions govern scope. Construction is in progress under the approved continuation plan; current build/test status and remaining gates are in aidlc-state.md.


## Run locally (Python 3.12)

Install [Python 3.12](https://www.python.org/downloads/) and Git. Clone the repository if you do not already have a checkout:

```sh
git clone https://github.com/lsy3766/INFO5940-team14-project.git
cd INFO5940-team14-project
```

Run all following commands from the repository root (the folder containing README.md, app/ and .env.example).

### 1. Install dependencies

macOS / Linux:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` in place of `python` for the remaining commands; changing execution policy is not required. Python must be 3.12; the project pins runtime and test dependencies. A virtual environment without pip can be recreated with the standard venv commands above, or use its existing environment manager. Do not mix system Python packages with the project environment.

### 2. Obtain your own Gemini API key

The product uses **Google Gemini Developer API**, model **`gemini-3.5-flash-lite`** (configured in app/config.py). A key is needed for AI planning, not for browsing recipes, manual planning, Pantry, shopping or recording cooking. The public repository does not include the team's key.

Open [Google AI Studio's API Keys page](https://aistudio.google.com/apikey), sign in, select/create the appropriate project and create a key. Follow Google's [official key setup instructions](https://aistudio.google.com/docs/api-key) if project import or permissions are needed. Check your project's model access, free-tier eligibility and remaining quota in AI Studio; a key alone does not guarantee them. Keep the approved free-only setup: do not enable billing or substitute a paid model to resolve access/quota failures.

### 3. Configure the key locally

Copy `.env.example` to a file named **`.env` in the repository root**, using your editor or file manager. If `.env` already exists, edit it rather than replacing it. Fill only your own value after the equals sign:

```dotenv
GEMINI_API_KEY=YOUR_OWN_GEMINI_API_KEY
```

`YOUR_OWN_GEMINI_API_KEY` is an example placeholder, not a working key. Save the actual key only on your computer. Do not put it in README, source code, browser forms, screenshots, recorded videos, issue reports or Git. `.env` is ignored; `.env.example` must stay empty of real credentials. If a real key is exposed, revoke/replace it in AI Studio.

The application's actual loading order is:

1. A nonempty **GEMINI_API_KEY process environment variable** takes precedence.
2. Otherwise, the backend reads the **GEMINI_API_KEY line in `.env` relative to the current working directory**.

This application explicitly reads GEMINI_API_KEY; setting GOOGLE_API_KEY alone does not configure it. It reads the key at backend startup, so **stop both processes with Ctrl-C and restart after adding/changing it**. A stale process environment value overrides a corrected `.env`; clear/update that value if needed. The key is used server-side by the official Google SDK and is not a UI setting. The model is fixed in app/config.py; an arbitrary model variable in `.env` will not change it.

The optional COOKING_DB line in `.env.example` documents the default path. Unlike the key, **COOKING_DB is read only from the process environment**, not from `.env`. Leave the default `.local/cooking-assistant.sqlite3` unless you intentionally need a separate local state file.

With the virtual environment active, verify presence without printing the key:

```sh
python -c "from app.config import read_key; print('Key loaded' if read_key() else 'Key missing')"
```

This is a local configuration check, not an API request, model-access test or quota guarantee.

### 4. Initialize and start

```sh
python -m scripts.validate_corpus
python -m scripts.init_demo
python -m scripts.run_local
```

Open [Pantry & Plan](http://127.0.0.1:8501/); API documentation is at [localhost:8000/docs](http://127.0.0.1:8000/docs). Both processes bind localhost. Ctrl-C stops both. Initialization adds missing approved catalogue entries without resetting inventory, preferences, plans, history or existing recipe edits; it can safely finish an interrupted seed import. Run initialization before the first launch.

### 5. Use and verify AI planning

In **Preferences**, save your diner count, exclusions and meal-time limits. Open **My plan → Let AI plan for me**, enter a request such as “Plan varied meals within my saved preferences,” and choose **Create a five-day proposal**. Network access and valid model credentials are needed here. Review the resulting meals and readable Planning activity. A valid proposal is still an unsaved draft; **Save my plan** is explicit and never deducts stock. A needs-review response requires resolving findings or explicitly reviewing permitted soft exceptions; exclusions cannot be relaxed. Missing candidates, access/quota errors and timeouts are not successful plans.

### Setup and API troubleshooting

| Symptom | What to check |
| --- | --- |
| Key missing | Use the repository root, verify the filename is `.env` rather than `.env.txt`, and fill GEMINI_API_KEY. Run the presence-only check above. |
| Key changed but planning still fails | Restart both processes. Check whether a nonempty process variable overrides `.env`; do not print the key to diagnose it. |
| ModelUnavailable | The app deliberately groups credential, access, quota and network failures into a safe message. Check AI Studio project/key/model permissions, quota and internet connectivity; consult [Google's troubleshooting guide](https://aistudio.google.com/docs/troubleshooting). Do not assume every such error is an invalid key. |
| Quota exhausted or provider busy | Stop repeated attempts, check AI Studio usage and wait before explicitly starting another proposal. The app has no automatic failure retries or paid fallback. |
| Model access differs on another account | Verify access to the configured exact model. Do not silently replace it; any model change needs the team's workflow review. Manual features remain usable. |
| Timeout | Proposals have a 120-second overall budget, at most three calls/one requested revision and at most 60 seconds per call. No plan is saved by a timeout; review the limitation before an explicit retry. |
| Port 8000/8501 already in use | Stop the previous local launcher. The UI expects the API on 127.0.0.1:8000; changing only one port will break the connection. |
| ModuleNotFoundError | Use the activated Python 3.12 environment and install requirements-dev.txt from the repository root. |

For health checks, API `/health` and UI `/_stcore/health` should return 200, but neither checks Gemini access. All five teammates have confirmed running the app on their own laptops, and Yuyi Long completed the fresh-laptop README setup on 2026-12-09. These team-reported checks are recorded in [team acceptance](reports/team-acceptance.md); they do not imply that every feature passed functional acceptance.

## Using Pantry & Plan

1. Browse Discover: search/filter reviewed recipes, open details, add a dish to a chosen day/meal, or start cooking. Image cards use a distinct locally generated illustration for each of the 45 approved recipes, labelled AI illustration; they are not source recipe photographs.
2. Build My plan manually or optionally ask AI for a five-day proposal. Add actions change an unsaved draft only. Fill every meal or explicitly skip unused meals before Save. Review quantities, source records and any specific time/repetition exceptions; exclusions cannot be relaxed. Shopping reflects selected outstanding dishes and credits stock once; incompatible dimensions remain unresolved.
3. Use Pantry to set or add ingredient balances. Each stored ingredient has a Delete button; review the named ingredient and choose Cancel or Delete to confirm removal. These explicit changes do not create cooking history. Set diners and exact ingredient exclusions in Preferences; matching uses reviewed identity, without guessed aliases or an allergy-safety guarantee.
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

Optional performance and hosted evaluation commands:

```sh
python -m scripts.benchmark_local
python -m scripts.evaluate_agent --run-live --case-spacing-seconds 15
```

The benchmark uses isolated local data. The live evaluation sends fictional scenarios to the configured Gemini model and consumes provider quota; it is not required just to launch the app. Default evaluate_agent (without --run-live) only lists cases.

Examples, API/UI/integration tests and Hypothesis properties run offline with fictional fixtures and isolated temporary databases. Shrinking stays enabled; CI uses seed 594014 and reproduction blobs. Generated CI configuration is not proof that remote CI has run. scripts.evaluate_agent without --run-live only displays frozen cases. Build and Test is now authorized: local performance execution and actual agent evaluation attempts are recorded under reports/ and aidlc-docs/construction/build-and-test/. Earlier failed evaluations remain visible; inspect the current summary rather than treating test generation as passing evidence. See reports/agent-evaluation.md; do not invent results from script generation.

## Local state and manual backup/restore

Runtime data is ignored at .local/cooking-assistant.sqlite3. Do not commit it. Stop both application processes and any database clients before backup. All application operation-scoped connections then close; verify a clean, consistent database before copying its complete SQLite snapshot. If recovery/journal files remain or closure is uncertain, do not treat a main-file-only copy as a valid snapshot: reopen/recover with a compatible SQLite client and close cleanly first, or preserve the full consistent recovery set. Never back up a changing live main file alone.

To restore, stop all processes, retain a safety copy of current complete state, replace the database with the verified snapshot, then restart. Restore replaces all stock, recipes, plans, events and idempotency outcomes with that snapshot; changes after backup are lost, never merged. Memory cache/diagnostics restart empty. Unknown/corrupt schema fails safely rather than silently resetting. No automatic backup, in-app restore or hardware-loss recovery guarantee is provided.

## Source data licence and submission boundaries

The 45 source-derived adaptations are shared under CC BY-SA 4.0; see [data licence](data/recipes/LICENSE.md), [source manifest](data/recipes/source-manifest.json) and [original/proposed review snapshot](data/recipes/proposed-adaptations.json). Preserve author credits, source/history links, machine-translation disclosure and changes. This does not impose a new licence on unrelated application code. No source-recipe photographs were copied; the 45 separate AI-generated illustrations and their recipe mapping are documented in [the media manifest](assets/food/manifest.json). Test fixtures are fictional and never count toward real corpus acceptance.

Before final submission:

1. Review the completed core human walkthrough and its remaining coverage limits in [team acceptance](reports/team-acceptance.md). The final results are approved with the recorded coverage limits; the original manual plan-save retest has passed.
2. Completed: explicit team approval of the final Build and Test results is recorded and Construction is closed. Do not enter Operations.
3. Record one video containing the presentation (5–7 minutes) followed by the product demo (5–7 minutes). Show the main integrated features and the LLM at work. Each member completes the Canvas peer evaluation separately.
4. Check for secrets, commit and push the final work, and verify that both the repository and video links open without signing in. One member submits those two links on Canvas.

The course requires every member to run the product on their own laptop and at least one member to validate the README on a laptop where the project was not previously set up. Both are team-confirmed in the acceptance record; five separate fresh installations are not required. Final Build and Test approval is recorded. Publication of all final changes and course submission remain separate delivery actions.

## Current verification results

The prior implementation was approved; the subsequent UI corrections passed regression testing and the member-reported core walkthrough. Automated evidence includes: 89 tests, all 10 local performance groups, and 9/10 agent outcomes with 10/10 protected cases (six valid plans, three correct infeasibility responses; controlled failure never counted as success). Failed attempts and fixes are retained. See [actual build/test summary](aidlc-docs/construction/build-and-test/build-and-test-summary.md) and [agent evaluation](reports/agent-evaluation.md). Core human results, remaining coverage limits and explicit final team result approval are recorded in [team acceptance](reports/team-acceptance.md); final submission and Operations are not claimed.


### Historical quantity display regression check

Following the quantity-display and Pantry custom-ingredient corrections, the seeded offline suite passed all 86 tests (recorded full-suite run: approximately 6.34 seconds; the [JUnit file](reports/test-results.xml) now contains the latest run). Prior syntax-compilation and 45-recipe corpus checks also passed. The recorded full-suite run did not repeat live agent evaluation or performance benchmarks; their results above refer to the earlier recorded runs. Read-only quantities display at most two decimal places, with `~` indicating rounding and `<0.01` preserving tiny positive values. Internal calculations and stored amounts retain precision. Exact recipe-editor values are preserved; cooking suggestions retain their three-decimal policy. Core human results are recorded in team acceptance; final team approval has been received.

### Historical Pantry deletion regression check

The row-level Delete action and separate Cancel/Delete confirmation passed automated UI checks, including cancellation without mutation, targeted deletion, deleting the final row, rerun protection and invalidation after another inventory change. The full offline suite passed 88 tests in 4.18 seconds. That run did not refresh JUnit or repeat live-model/performance evaluation; the linked JUnit now contains the later 89-test run. Danying subsequently reported the new deletion interface working during human testing.

### Archive feedback verification

Successful archival now displays a named confirmation after the page reruns, removes the recipe from the active selection and resets the archive checkbox. Empty search results show No matching recipes. The UI regression passed, and the full offline suite passed 89 tests in 4.15 seconds. No live model/performance evaluation or JUnit report refresh was performed in this run.

### Latest offline verification

After all UI corrections, the full suite passed 89 tests in 4.66 seconds with seed 594014. [JUnit results](reports/test-results.xml) were refreshed. Earlier timings above describe historical runs. Core human results are recorded in [team acceptance](reports/team-acceptance.md); final team approval has been received.

## Final Build and Test verification

Final verification at 0b3679d passed 89 tests in 7.67s, compile/corpus/media/dependency/key-exclusion checks and ten fresh local performance groups (28.24ms worst warm-action maximum). The previous model evaluation remains separately documented unchanged-code evidence, not a new hosted run. See [final results](reports/final-build-and-test-results.json) and [Build and Test summary](aidlc-docs/construction/build-and-test/build-and-test-summary.md). Execution and explicit final team approval are complete; Construction closed, with Operations not started.
