# Pantry Custom Ingredient Correction

User explicitly requested the identified first-submit defect fix. Scope: frontend design, app/ui.py, UI regression tests, and truthful test/status documentation. No model call, human acceptance sign-off, commit or push.

- [x] Document reactive selector and explicit-submit behavior in frontend design; FR-06 / US-02 outcomes unchanged.
- [x] Add a regression that exposes the original deferred selector behavior.
- [x] Move ingredient selection outside the form; preserve explicit write boundary.
- [x] Verify custom first-save, invalid-name recovery and catalogue selection; run full offline suite.
- [x] Update current evidence and mark the earlier finding resolved by automated verification only.

Verified 2026-12-09T06:10:25Z against 8414f4d: actual code contains the reactive selector outside the form and both first-save/catalogue-switching and blank-name recovery regressions. Full seeded suite: 86 passed in 6.34s, JUnit refreshed. This closes the automated defect finding only, not human acceptance or final stage approval.
