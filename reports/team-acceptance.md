# Team Acceptance Evidence

Status: Team explicitly confirmed that all five members personally ran the app on their own laptops. These are team-reported results, separate from the Codex trial below. Yuyi Long completed fresh-laptop README installation on 2026-12-09. Danying completed the core human functional walkthrough on 2026-12-09; remaining coverage limits are listed below. Final Build and Test explicitly approved at 2026-12-10T04:26:34Z.

| Member      | Own-laptop launch | OS/Python/date/commit evidence                                                                      | Core-flow result / issues                                                                                                                                                                                                                                                                                                                             |
| ----------- | ----------------- | --------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Shuyue Li   | Successful        | macOS / Python 3.12.16 / 2026-12-09 / commit `94848ba`                                              | Checked recipe search/filter/details, adding to an unsaved draft, shopping-list calculation, Pantry/Preferences inputs, and cooking-preview cancellation on the local app. No plan, Pantry amount, preference, or cooking confirmation was saved during this latest pass. |
| Shining Cao | Successful        | macOS / Python 3.12 (exact version and test date not reported) / commit `94848ba` (per user report) | **Discover and recipe details: PASS.** Searching “Cucumber” returned two recipes; Chinese and Lunch filters worked; details showed ingredients and instructions; adding Cucumber and daikon salad placed it in the unsaved Wednesday lunch draft.                                                                                                     |
| Danying Wei | Successful | macOS / Python 3.12 (exact patch not reported) / retest 2026-12-09 / local working tree with Pantry deletion and archive-feedback patches; exact running revision not independently captured | **Core functional walkthrough: PASS (member-reported).** Original manual skip/save PARTIAL was successfully retested: skipped unused meals, saved and reopened the plan. Also checked custom Pantry save/persistence/deletion, Preferences persistence, cooking deductions/history/undo, AI proposal/save, pasted-source recipe review/save/search/archive, and application restart persistence. See detailed scope below. |
| Yuyi Long   | Successful        | macOS / Python 3.12 (exact patch not reported) / 2026-12-09 / commit `94848ba` (per user report) | **Pantry and Preferences: INPUT CHECKED.** Pantry was empty; cucumber selection and amount `100` input worked but were not saved. Diner count changed from 1 to 2 and back to 1; preferences were not saved.                                                                                                                                          |
| Yichen Tong | Successful        | macOS / Python 3.12 (exact version and test date not reported) / commit `94848ba` (per user report) | **Cooking preview and cancel: PASS.** Preview showed recipe quantities and whole-count suggestions. Exited without confirming; History showed no cooking records.                                                                                                                                                                                     |

After each real check, record the environment/date, commands or README route used, observed result and any failures/fixes. Do not fill this table from assumptions. Use fictional demo state and keep keys/private runtime databases outside the repository.

Human walkthrough scope is in aidlc-docs/construction/build-and-test/e2e-test-instructions.md. The automated AppTest suite is separate evidence and does not complete this table.

Presentation, product demo, individual peer evaluation, repository-access verification and actual course submission remain team delivery actions. No unreported meeting, presentation or course submission is asserted by this file. Reported personal launches and the confirmed fresh-laptop installation are recorded above/below.

## Shared acceptance evidence — current review

- Human functional acceptance: Danying completed the core walkthrough below on 2026-12-09 and reported no remaining problems in those flows. The earlier plan-save PARTIAL is resolved by the personal retest. This is scoped functional evidence, not a claim that every exception path was manually exercised.
- Fresh-laptop README validation: Completed by Yuyi Long on 2026-12-09, explicitly confirmed by the team. Installation and launch followed README on a machine not previously configured for this project. This is distinct from the five individual laptop runs above.
- Final team review and Build and Test approval: Explicitly received at 2026-12-10T04:26:34Z; Construction complete, stop before Operations.

The course does not explicitly require a separate full keyboard walkthrough. Under the revised acceptance scope, mouse-based human functional testing is sufficient; no dedicated or embedded keyboard check is mandatory. Existing keyboard support is retained but not specifically verified, and no keyboard-accessibility pass is claimed.

## Separate automated evidence

The actual isolated AI-operated browser journey and 22 passing automated cases are documented in [agent-user-flow-test.md](agent-user-flow-test.md). This separate report is retained as automated evidence; it does not reattribute the member results above to Codex.

The real-corpus follow-up [check](acceptance-follow-up-check.json) did not reproduce the reported Cucumber skip/save problem: fourteen empty meals skipped, none left open, one plan saved, inventory unchanged. This automated result remains separate from Danying’s subsequent successful personal retest; the initial PARTIAL observation is retained as history.

## Current team confirmations

- All five members personally ran the app on their own computers, explicitly confirmed by the team.
- Yuyi Long completed fresh-laptop README installation and launch on 2026-12-09.
- Danying personally retested manual skip/save successfully and completed the core walkthrough on 2026-12-09.
- Final team Build and Test approval explicitly received at 2026-12-10T04:26:34Z.

Incorrect paragraphs attributing these member-reported flows to one shared Codex session have been removed at the team’s request. Exact unreported patch versions and other test dates are not invented. Historical audit entries are retained with an explicit correction rather than silently rewritten.

## Danying — core human functional walkthrough, 2026-12-09

Evidence consists of member-operated screens and explicit outcome confirmations. This section summarizes test results, not conversation transcripts. Initial environment was reported as macOS/Python 3.12; no exact patch version, runtime commit or database path was independently captured for this pass. UI patches were applied during the walkthrough.

| Flow | Actual reported outcome |
| --- | --- |
| Manual plan and shopping display | One-person Cucumber and daikon salad lunch retained, other meals skipped, Save enabled; saved plan reopened after refresh. Displayed quantities were compact. Original PARTIAL resolved. |
| Custom Pantry ingredient | Manual test lentils saved as 125 g and remained after refresh. Removal worked. Row-level Delete/confirmation improvement subsequently reported working. |
| Preferences | Changed diner count persisted across navigation and browser refresh. |
| Cooking and history | Preview checked against eggs 10 count, butter 100 g and salt 10 g. Member reported correct deductions, no repeat deduction after refresh and a history entry; Undo was also reported working. Post-undo balances were not separately supplied in a screenshot. |
| AI planning | Member reported successful five-day proposal generation and explicit save. No detailed independent review of every generated dish or constraint is claimed. |
| Recipe text import | Pasted fictional source read, review form completed, recipe saved and found in Discover. This covers pasted text, not live URL retrieval. |
| Archive | Test recipe archived and disappeared from Discover. Missing success feedback was identified and fixed; member subsequently reported the change working. |
| Restart persistence | Member stopped and restarted the app using the existing terminal and reported saved menus and inventory remained available. |

Coverage limits: ingredient-exclusion enforcement, insufficient-stock confirmation blocking, unsupported-source failure, supported live-URL import, and conflicting undo were not separately confirmed in this human pass. Automated evidence is separate. No keyboard-specific acceptance or final team approval is inferred. The full offline regression suite after the UI fixes passed 89 tests in 4.15 seconds; the historical 86-case JUnit file was not regenerated for that run.

## Final result approval

At 2026-12-10T04:26:34Z, team explicitly approved Build and Test after the final automated verification and recorded core member walkthrough. Construction is complete within the disclosed scope. Previously unverified human exception paths remain disclosed; approval does not invent that those paths were personally tested. Operations not started. Video, peer evaluation and course submission remain separate.
