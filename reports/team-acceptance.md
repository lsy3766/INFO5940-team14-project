# Team Acceptance Evidence

Status: Team explicitly confirmed that all five members personally ran the app on their own laptops. These are team-reported results, separate from the Codex trial below. Yuyi Long completed fresh-laptop README installation on 2026-12-09. Shared functional acceptance and final Build and Test approval remain pending.

| Member      | Own-laptop launch | OS/Python/date/commit evidence                                                                      | Core-flow result / issues                                                                                                                                                                                                                                                                                                                             |
| ----------- | ----------------- | --------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Shuyue Li   | Successful        | macOS / Python 3.12.16 / 2026-12-09 / commit `94848ba`                                              | Checked recipe search/filter/details, adding to an unsaved draft, shopping-list calculation, Pantry/Preferences inputs, and cooking-preview cancellation on the local app. No plan, Pantry amount, preference, or cooking confirmation was saved during this latest pass. |
| Shining Cao | Successful        | macOS / Python 3.12 (exact version and test date not reported) / commit `94848ba` (per user report) | **Discover and recipe details: PASS.** Searching “Cucumber” returned two recipes; Chinese and Lunch filters worked; details showed ingredients and instructions; adding Cucumber and daikon salad placed it in the unsaved Wednesday lunch draft.                                                                                                     |
| Danying Wei | Successful        | macOS / Python 3.12 (exact version and test date not reported) / commit `94848ba` (per user report) | **Manual plan and shopping list: PARTIAL.** Shopping-list amounts calculated for the draft. After “Skip the remaining unplanned meals,” at least one meal remained open and Save was disabled; the plan was not saved.                                                                                                                                |
| Yuyi Long   | Successful        | macOS / Python 3.12 (exact patch not reported) / 2026-12-09 / commit `94848ba` (per user report) | **Pantry and Preferences: INPUT CHECKED.** Pantry was empty; cucumber selection and amount `100` input worked but were not saved. Diner count changed from 1 to 2 and back to 1; preferences were not saved.                                                                                                                                          |
| Yichen Tong | Successful        | macOS / Python 3.12 (exact version and test date not reported) / commit `94848ba` (per user report) | **Cooking preview and cancel: PASS.** Preview showed recipe quantities and whole-count suggestions. Exited without confirming; History showed no cooking records.                                                                                                                                                                                     |

After each real check, record the environment/date, commands or README route used, observed result and any failures/fixes. Do not fill this table from assumptions. Use fictional demo state and keep keys/private runtime databases outside the repository.

Human walkthrough scope is in aidlc-docs/construction/build-and-test/e2e-test-instructions.md. The automated AppTest suite is separate evidence and does not complete this table.

Presentation, product demo, individual peer evaluation, repository-access verification and actual course submission remain team delivery actions. No unreported meeting, presentation or course submission is asserted by this file. Reported personal launches and the confirmed fresh-laptop installation are recorded above/below.

## Shared acceptance evidence — current review

- Human functional acceptance: Partial results received; Danying’s plan-save PARTIAL outcome has not yet been personally retested and remains pending. Record tester, date, commit, steps, actual outcomes and defects. One coordinated team pass is sufficient; each member need not repeat a separate exhaustive keyboard audit.
- Fresh-laptop README validation: Completed by Yuyi Long on 2026-12-09, explicitly confirmed by the team. Installation and launch followed README on a machine not previously configured for this project. This is distinct from the five individual laptop runs above.
- Final team review and Build and Test approval: Not recorded. Only actual team approval can complete this gate; stop before Operations.

The course does not explicitly require a separate full keyboard walkthrough. Under the revised acceptance scope, mouse-based human functional testing is sufficient; no dedicated or embedded keyboard check is mandatory. Existing keyboard support is retained but not specifically verified, and no keyboard-accessibility pass is claimed.

## Separate automated evidence

The actual isolated AI-operated browser journey and 22 passing automated cases are documented in [agent-user-flow-test.md](agent-user-flow-test.md). This separate report is retained as automated evidence; it does not reattribute the member results above to Codex.

The real-corpus follow-up [check](acceptance-follow-up-check.json) did not reproduce the reported Cucumber skip/save problem: fourteen empty meals skipped, none left open, one plan saved, inventory unchanged. This does not replace Danying’s personal retest or overwrite the original PARTIAL observation.

## Current team confirmations

- All five members personally ran the app on their own computers, explicitly confirmed by the team.
- Yuyi Long completed fresh-laptop README installation and launch on 2026-12-09.
- Danying has not yet personally retested the manual skip/save PARTIAL outcome; keep it open.
- Final team Build and Test approval has not been supplied.

Incorrect paragraphs attributing these member-reported flows to one shared Codex session have been removed at the team’s request. Exact unreported patch versions and other test dates are not invented. Historical audit entries are retained with an explicit correction rather than silently rewritten.
