# API Generation Summary

Historical generation-time status: code review and Build and Test had not yet occurred. Statements below separate actual generation checks from future acceptance evidence.

[FastAPI application](../../../../app/api.py) is composed by [bootstrap](../../../../app/bootstrap.py); business endpoints call services, never model-controlled commit functions. Startup is lazy under the application lifecycle. Both local services bind to 127.0.0.1 under the launcher; nonlocal browser origins are rejected. No login or multi-user support is introduced. Interactive API documentation is available at http://127.0.0.1:8000/docs while running.

| Routes | Behavior |
| --- | --- |
| GET /health; GET/PUT /preferences | Local readiness and explicitly saved profile with expected revision |
| GET /inventory; POST /inventory/edits | Nonnegative manual set/add/remove with stock-version checks |
| GET /recipes; GET /recipes/coverage; GET /recipes/{id} | Eligible retrieval or explicit review listing, real corpus counts and immutable revision access |
| POST /recipe-import-previews; POST /recipes | Bounded supported-source/pasted preview, then separate reviewed save |
| POST /recipe-variant-previews; POST /recipe-variant-approvals; POST /recipes/{id}/archive | Explicit complete variant review with base role/family/exclusion checks; archive preserves history |
| POST /plan-proposals; POST /plans/{id}/remaining-proposals | Bounded source-grounded proposals only; no auto-save/deduction |
| GET /plans; GET /plans/{id}; POST /plan-change-previews; POST /plan-saves | Draft validation and explicit saved revisions; user permissions bind exact draft |
| POST /shopping-previews | Remaining-demand calculation; no stock reservation |
| POST /cooking-previews; POST /cooking-confirmations | Exact actual-use review followed by explicit bound atomic deduction |
| GET /cooking-events; GET /command-outcomes/{id} | Immutable history and uncertain-response recovery |
| POST /undo-previews; POST /undo-confirmations | Safe explicit compensation/reopening once, never event deletion |

Typed errors map centrally to safe 404/409/422/503 responses. Validation messages include safe field locations rather than raw input/credentials; unexpected failures never claim success. Provider/budget errors retain a safe session trace for inspection, not raw SDK headers or prompts. API tests use TestClient and mock safe fetch; generation smoke separately verified actual localhost health/UI health and corpus count.

## Current delivery and UI correction status

Core human functional walkthrough and the personal plan-save retest passed on 2026-12-09 (Danying, member-reported). Five personal laptop runs and Yuyi Long’s fresh-laptop README setup are team-confirmed. Coverage limits are retained in reports/team-acceptance.md. Final team Build and Test approval, final publication and external course delivery remain pending. Operations is not started. Dedicated keyboard testing is not required; no accessibility certification is claimed. Latest offline verification: 89 tests passed in 4.66 seconds; refreshed reports/test-results.xml. Pantry row deletion uses explicit Cancel/Delete confirmation and captured inventory version; archive success is named and shown after rerun. Existing backend contracts and domain scope are unchanged. See the current build/test baseline for authoritative status.
