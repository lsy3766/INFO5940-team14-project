# Technical Environment — Current Implementation

## Stack and local execution

Python 3.12.x, FastAPI/Pydantic v2, Streamlit, SQLite, HTTPX, Beautiful Soup 4, Google GenAI SDK, pytest and Hypothesis. Dependencies are pinned in requirements.txt and requirements-dev.txt. Install in a virtual environment using the root README. Application code is in app/, scripts in scripts/, tests in tests/; workflow artifacts remain in aidlc-docs/.

From the repository root, initialize approved recipes with `python -m scripts.init_demo`, then run `python -m scripts.run_local`. API binds 127.0.0.1:8000 and UI binds 127.0.0.1:8501. SQLite remains local. There is no cloud deployment, vector database, independent microservice deployment or agent framework dependency.

## Package management

Use Python's standard `venv` and `pip` with the project interpreter; runtime and development versions are pinned in [requirements.txt](../../requirements.txt) and [requirements-dev.txt](../../requirements-dev.txt). See [README setup](../../README.md#run-locally-python-312) for macOS/Linux and Windows commands. Create a Python 3.12 environment, activate it, then run `python -m pip install -r requirements-dev.txt`. No Node, Docker or cloud provisioning is required. The existing agent-managed environment has no pip module; dependency metadata checks were used there. That is not a requirement that end users install an additional package manager, nor evidence that a fresh-laptop install has been performed.

## Prohibited approaches and current alternatives

These preserve the existing input-safety and free-only policies; they are not a ban on every transitive package installed by the UI framework.

| Prohibited use | Reason | Current alternative |
| --- | --- | --- |
| `pickle` deserialization of imported/user data | Can execute untrusted objects | JSON with typed Pydantic validation |
| Unsafe `yaml.load` loaders on untrusted content | Arbitrary object construction | JSON; if YAML is ever approved, use safe parsing and schema validation |
| Executing model/imported text using `eval` or `exec` | Gives untrusted content code authority | Explicit typed Python functions and allowlisted model validation |
| Paid search/model fallback or automatic billing enablement | Conflicts with the approved free-only scope | Local catalogue retrieval, configured free-tier account and clear unavailability errors |

## Actual endpoint, function and test examples

**Endpoint:** [app/api.py](../../app/api.py) defines `POST /cooking-previews`, accepting the [CookingSelection contract](../../app/contracts/cooking.py). An example request using an approved catalogue identity is:

```json
{"recipe_id":"orc-plwb-11550","recipe_revision":1,"servings":1,"links":[]}
```

The preview may report shortages and does not deduct stock. `POST /cooking-confirmations` separately accepts the bound preview/request identifiers and explicit cooking intent; the server revalidates before committing. Inspect the actual OpenAPI schemas at `http://127.0.0.1:8000/docs` while the app is running. These are current routes, unlike the archived illustrative `/api/cooking-events/preview` path.

**Function:** [scaled(recipe, servings)](../../app/policies/quantities.py) computes each approved ingredient amount using Decimal arithmetic and compatible canonical units. It validates integer servings from 1 to 10 and returns ingredient lines; read-only formatting is separately implemented in [quantity_display.py](../../app/quantity_display.py). Display rounding does not alter stored/calculated quantities.

**Test:** [test_exact_shared_scaling_and_dimension_findings](../../tests/examples/test_planning_shopping.py) verifies scaling and incompatible-dimension behavior. Run its actual test function with:

```sh
python -m pytest tests/examples/test_planning_shopping.py::test_exact_shared_scaling_and_dimension_findings -q
```

[UI flow tests](../../tests/integration/test_ui_flows.py) cover the Pantry correction, manual plan/save boundaries and cancelled cooking. These examples point to implemented code, not unimplemented draft conventions.

## Product model and configuration

Configured model: Gemini Developer API `gemini-3.5-flash-lite`. Prior metadata/text/native-function probes and the frozen live evaluation are recorded; they do not guarantee future account access, quota or independently verified free-tier billing status. Preserve the free-only policy: no billing enablement, paid fallback or automatic failure retries. Ollama is not an implemented fallback.

GEMINI_API_KEY is server-side: nonempty process environment takes precedence, otherwise the backend reads the repository-root .env file. Restart after key changes. Never commit real credentials; .env is ignored and .env.example stays a template. COOKING_DB is read only from the process environment, defaulting to .local/cooking-assistant.sqlite3. See README for key acquisition and setup.

OpenAI Codex with AI-DLC v1.0.1 is the coding agent; product Gemini access is separate from the coding assistant.

## Retrieval and model tools

Source-attributed local recipes use eligibility/exclusion/meal filters and keyword ranking. The coordinator reads preferences and inventory, then retrieves eligible metadata before invoking the model. Context contains candidate IDs, titles, ingredient identities, servings, timing, meal tags, family/role and source; it does not include full source instructions. Optional day/meal pools guide variety and time without replacing validation.

The dispatcher defines read_preferences, read_inventory, retrieve_recipes and validate_plan. The current Gemini native-call allowlist contains only validate_plan. The model selects dishes and servings and may revise once using validation feedback. Scaling and shopping are application functions, not model-native tools. Models cannot save, deduct, undo or approve imported recipes.

User-triggered URL import supports pl.wikibooks.org under bounded public-fetch checks, with Recipe JSON-LD parsing where available and pasted-source review fallback. The reviewed catalogue may retain other attributed source hosts; catalogue provenance does not expand the URL-import allowlist. General live web search is outside the MVP.

## Constraints and budgets

Five days/15 meal slots, 1–10 diners, 15/45/45-minute default meal budgets and explicit meal overrides. Hard exclusions never relax; time/repetition exceptions require explicit review. Compatible g/kg and ml/l conversions plus count only; no guessed density/household equivalence. Actual count deductions require whole numbers. Decimal arithmetic/storage retain precision; read-only display is compact and indicates rounding.

A planning proposal has a 120-second total budget, at most three provider calls and one requested revision. Each provider call is capped at 60 seconds or remaining overall time. Local non-model actions target two seconds; service-only benchmark results do not establish browser latency. Imports have a 10-second deadline, at most two redirects and a 2 MiB decoded limit. No public/private-destination bypass or execution of imported/model-generated content.

## Verification and remaining acceptance

Offline pytest/Hypothesis tests cover contracts, arithmetic, exclusions, planning/shopping, atomic cooking/undo, idempotency, failures and selected UI flows, with shrinking and seed 594014. Current recorded regression: 89 passed in 4.66 seconds (36 examples, 34 integration and 19 property/stateful tests), with refreshed JUnit in reports/test-results.xml; prior 45-recipe validation passed. Prior benchmark: 10/10 service groups; prior live evaluation: 9/10 outcomes and 10/10 protected (six valid proposals, three correct infeasibility outcomes and one controlled provider failure). Neither live evaluation nor performance was rerun for this documentation edit.

Core human functional walkthrough and the personal plan-save retest passed on 2026-12-09 (Danying, member-reported). Five personal laptop runs and Yuyi Long’s fresh-laptop README setup are team-confirmed. Coverage limits are retained in reports/team-acceptance.md. Final team Build and Test approval, final publication and external course delivery remain pending. Operations is not started. Dedicated keyboard testing is not required; no accessibility certification is claimed. Custom-ingredient first save, confirmed row deletion and named archive feedback are implemented and regression-tested.

See [README](../../README.md), [current evidence](../../aidlc-docs/construction/build-and-test/current-baseline.md) and the [historical technical input](history/technical-environment-before-body-reconciliation.md).

## Environment-record correction

The AI browser trial used the project `.venv/bin/python` (Python 3.12.16), propagated through `sys.executable` to initializer, launcher, backend and UI. Its original report incorrectly stated 3.9.13 because the Markdown report generator ran under the system Python. See [corrected trial report](../../reports/agent-user-flow-test.md) and [separate interpreter verification](../../reports/user-flow-environment-verification.json). This metadata correction is not a new browser test or human sign-off.
