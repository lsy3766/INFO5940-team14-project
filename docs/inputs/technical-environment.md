# Technical Environment — Current Implementation

## Stack and local execution

Python 3.12.x, FastAPI/Pydantic v2, Streamlit, SQLite, HTTPX, Beautiful Soup 4, Google GenAI SDK, pytest and Hypothesis. Dependencies are pinned in requirements.txt and requirements-dev.txt. Install in a virtual environment using the root README. Application code is in app/, scripts in scripts/, tests in tests/; workflow artifacts remain in aidlc-docs/.

From the repository root, initialize approved recipes with `python -m scripts.init_demo`, then run `python -m scripts.run_local`. API binds 127.0.0.1:8000 and UI binds 127.0.0.1:8501. SQLite remains local. There is no cloud deployment, vector database, independent microservice deployment or agent framework dependency.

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

Offline pytest/Hypothesis tests cover contracts, arithmetic, exclusions, planning/shopping, atomic cooking/undo, idempotency, failures and selected UI flows, with shrinking and seed 594014. Current recorded regression: 84 passed in 2.84 seconds; 45 eligible recipes validated. Prior benchmark: 10/10 service groups; prior live evaluation: 9/10 outcomes and 10/10 protected (six valid proposals, three correct infeasibility outcomes and one controlled provider failure). Neither live evaluation nor performance was rerun for this documentation edit.

Human functional acceptance, five individual laptop runs, one fresh-laptop README validation and final team approval remain pending. Keyboard support is retained but not specifically verified; no keyboard test is required for this acceptance scope. The known custom-ingredient Pantry form issue remains open for a separate code correction. No Operations or final submission is claimed.

See [README](../../README.md), [current evidence](../../aidlc-docs/construction/build-and-test/current-baseline.md) and the [historical technical input](history/technical-environment-before-body-reconciliation.md).
