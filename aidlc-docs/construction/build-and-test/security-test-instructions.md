# Security and Integrity Verification

```sh
python -m pytest tests/integration/test_safe_fetch.py tests/integration/test_dependencies.py tests/integration/test_atomic_recovery.py tests/integration/test_provider_budget.py tests/properties/test_tool_boundaries.py --hypothesis-seed=594014 -q
```

These tests are included in the full passing suite. Verify typed input/URL rejection, read-only model tools, centralized write authority, explicit intent-bound confirmation, rollback/idempotency, safe error/trace handling and disabled hidden provider retries. `.env`, runtime databases and environment dependencies remain ignored; inspect intended Git content for credential matches without printing credentials.

Backend/UI are localhost-only, not a public authenticated multi-user service. Only assets/food is exposed as static media. No paid fallback or billing change. Security/Resiliency extensions were explicitly disabled; approved application integrity/privacy requirements remain binding. Dependency version consistency was checked; an external vulnerability-advisory audit and penetration test were not performed and must not be claimed. No secrets, raw provider prompts/headers or private runtime state belong in submitted evidence.
