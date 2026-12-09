# Integration and Contract Tests

One deployable unit contains multiple internal capability modules. Cross-module tests exercise actual services and SQLite through FastAPI TestClient; no external deployment is necessary.

```sh
python -m pytest tests/integration --hypothesis-seed=594014 -q
```

The full recorded run contains 29 passing integration tests. See test-results.xml for individual cases. Typed API contracts are covered here rather than a separate microservice consumer-contract suite.

## Boundaries exercised

- Preferences/inventory/recipe eligibility feed planning, exact-source quantities and shopping.
- Save permissions and revisions remain separate from read-only proposals.
- Cooking preview/confirmation coordinates stock, immutable event, linked dish completion and request outcome atomically; cancellation/replay/conflicts cannot double-write.
- Undo compensates once and refuses conflicting stock/linked state.
- Fault injection/reopen verifies rollback, uncertain-response replay and manual stopped-state backup restoration.
- Safe URL fetch rejects private/redirect targets, oversized/unsupported responses; fictional fixtures avoid uncontrolled external fetches.
- Native provider contracts, call/deadline/revision limits and dependency directions are tested with controlled fakes.
- Streamlit AppTest drives cards/manual planning/preferences/cancelled cooking against an in-process API. Activity summaries render without JSON/code widgets.

Temporary test databases are removed by fixtures. Never redirect these test commands at the user's live SQLite file. Network provider evaluation is separate and remains isolated.
