# Example and Property Test Execution

From the activated Python 3.12 environment:

```sh
python -m pytest tests/examples tests/properties --hypothesis-seed=594014 -q
python -m pytest tests --hypothesis-seed=594014 --junitxml=reports/test-results.xml -q
```

The current full run passed 86 tests in 6.34 seconds (seed 594014); reports/test-results.xml was refreshed. The earlier 71-test run in 4.46 seconds (23 examples, 19 property/stateful and 29 integration tests) is historical, before the quantity-display and Pantry regression cases. These are test functions/items, not the number of generated Hypothesis cases. No coverage percentage was measured. JUnit evidence: reports/test-results.xml. Tests use temporary SQLite state and fictional examples; no live provider inside PBT.

Hypothesis shrinking remains enabled; central strategies and stateful reference-model assertions cover P01–P10, quantity/unit/eligibility constraints, round trips, no-write proposals, explicit save/cooking/undo, idempotency and atomic failure recovery. Preserve seed and any minimal failure/example when repairing defects; rerun the affected group then the full suite when warranted. A passing suite is not proof of live model success, full keyboard accessibility or fresh-machine setup.
