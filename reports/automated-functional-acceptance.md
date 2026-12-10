> Historical report: findings and test counts below describe the original review. For current status, see [team acceptance](team-acceptance.md) and [current baseline](../aidlc-docs/construction/build-and-test/current-baseline.md). Earlier pending items are not new current requirements.

# Automated Functional Acceptance — Current Evidence

Status: Automated checks PASS; human acceptance and final team approval are not performed or implied. Commit inspected: 8414f4d. Latest full suite: 86 passed in 6.34s with seed 594014; reports/test-results.xml refreshed. No model/provider call or user database write.

| Functional area | Actual evidence |
| --- | --- |
| Discover/cards/manual plan | API-backed AppTest covers View/Add controls, unsaved draft, explicit skips and save; adding does not change stock. |
| Preferences | AppTest save persists selected diners through real in-process API. |
| Pantry custom ingredient | Selecting Other ingredient exposes the name without a failing submit; first save works. Catalogue switching does not write. |
| Pantry validation/recovery | Blank custom name rejects without stock write; amount retained and corrected retry succeeds. |
| Cooking safety | Cancelled previews do not deduct; missing stock blocks confirmation. Domain/API suites cover actual confirmation, replay and linked completion. |
| Shopping/quantities | Example/property tests cover compatible scaling/aggregation; display regressions retain underlying source precision. |
| Undo/persistence | Fault/restart/stateful/API examples cover atomicity, idempotency and conservative conflict rejection. |
| Model integration | Prior full frozen evaluation remains 9/10 outcomes, all ten protected; not rerun for current presentation/Pantry changes. |

All items above refer to automated tests, not a person using the complete application. Complete one real human functional walkthrough of the latest changes and record it in reports/team-acceptance.md; the user excluded a separate mandatory keyboard audit. The team then explicitly reviews/approves Build and Test, stopping before Operations. No team/member results are filled automatically.
