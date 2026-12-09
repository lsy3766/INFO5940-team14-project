# Build and Launch

UOW-01 is one Python application with a FastAPI backend, Streamlit UI and local SQLite store. There is no separate frontend compilation or independent module deployment.

## Prerequisites

Python 3.12 (verified here: 3.12.16), a virtual environment, network for initial package installation and optional Gemini planning. Use the pinned runtime/development manifests at repository root. Keep sufficient disk space for dependencies, SQLite and 113.7 MiB of generated recipe images. A minimum RAM requirement has not been measured.

## Setup

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m compileall -q app scripts tests
python -m scripts.run_local
```

On Windows use the Python 3.12 launcher and `.venv/Scripts/activate`. Inspect README for platform-specific launch details. If using an environment created without pip, use its package manager or create the standard venv above; do not assume pip is preinstalled in all existing environments.

Configure GEMINI_API_KEY in ignored `.env` or process environment. Preserve an existing file; `.env.example` has empty placeholders only. Never print/store the key in evidence. Use only the approved free-only account, no billing enablement/provider substitution. The app cannot independently verify quota/tier. Local recipe/pantry/cooking flows work without hosted planning.

## Verification

Open UI http://127.0.0.1:8501 and API http://127.0.0.1:8000/docs. Both bind localhost. The catalogue contains 45 approved real-source adaptations; all have individually generated, labelled AI illustrations. Startup seeds missing records without resetting existing data. Stop with Ctrl-C. For stopped-application whole-state backup/restore follow README; never copy an active SQLite store without a consistent snapshot.

Compilation passed in the existing environment. Every runtime/dev pin and active installed dependency requirement was checked via importlib.metadata/packaging: no mismatch. `python -m pip check` could not run because the existing isolated environment has no pip; `uv` is not on PATH. No dependency reinstall was needed. This does not claim a fresh-laptop installation or remote CI run. Missing package errors require the pinned install; port conflicts require stopping the previous local instance rather than exposing another interface.
