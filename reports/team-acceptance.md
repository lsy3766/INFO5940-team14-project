# Team Acceptance Evidence

Status: Pending actual human evidence. Current UI/implementation was explicitly approved in chat; that approval does not prove human functional acceptance or five-device run evidence.

| Member      | Own-laptop launch | OS/Python/date/commit evidence                                                                      | Core-flow result / issues                                                                                                                                                                                                                                                                                                                             |
| ----------- | ----------------- | --------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Shuyue Li   | Successful        | macOS / Python 3.12.16 / 2026-12-09 / commit `94848ba`                                              | Checked recipe search/filter/details, adding to an unsaved draft, shopping-list calculation, Pantry/Preferences inputs, and cooking-preview cancellation on the local app. This was one shared app session, not a separate member-run acceptance pass. No plan, Pantry amount, preference, or cooking confirmation was saved during this latest pass. |
| Shining Cao | Successful        | macOS / Python 3.12 (exact version and test date not reported) / commit `94848ba` (per user report) | **Discover and recipe details: PASS.** Searching “Cucumber” returned two recipes; Chinese and Lunch filters worked; details showed ingredients and instructions; adding Cucumber and daikon salad placed it in the unsaved Wednesday lunch draft.                                                                                                     |
| Danying Wei | Successful        | macOS / Python 3.12 (exact version and test date not reported) / commit `94848ba` (per user report) | **Manual plan and shopping list: PARTIAL.** Shopping-list amounts calculated for the draft. After “Skip the remaining unplanned meals,” at least one meal remained open and Save was disabled; the plan was not saved.                                                                                                                                |
| Yuyi Long   | Successful        | macOS / Python 3.12 (exact version and test date not reported) / commit `94848ba` (per user report) | **Pantry and Preferences: INPUT CHECKED.** Pantry was empty; cucumber selection and amount `100` input worked but were not saved. Diner count changed from 1 to 2 and back to 1; preferences were not saved.                                                                                                                                          |
| Yichen Tong | Successful        | macOS / Python 3.12 (exact version and test date not reported) / commit `94848ba` (per user report) | **Cooking preview and cancel: PASS.** Preview showed recipe quantities and whole-count suggestions. Exited without confirming; History showed no cooking records.                                                                                                                                                                                     |

After each real check, record the environment/date, commands or README route used, observed result and any failures/fixes. Do not fill this table from assumptions. Use fictional demo state and keep keys/private runtime databases outside the repository.

Human walkthrough scope is in aidlc-docs/construction/build-and-test/e2e-test-instructions.md. The automated AppTest suite is separate evidence and does not complete this table.

Presentation, product demo, individual peer evaluation, repository-access verification and actual course submission remain team delivery actions. No meeting, installation, presentation or submission is asserted by this file.

## Shared acceptance evidence (pending)

- Human functional acceptance: Not recorded. Record tester, date, commit, steps, actual outcomes and defects. One coordinated team pass is sufficient; each member need not repeat a separate exhaustive keyboard audit.
- Fresh-laptop README validation: Not recorded. Identify at least one teammate, machine previously without this product, commands used, setup/launch result and documentation fixes. This is distinct from the five individual laptop runs above.
- Final team review and Build and Test approval: Not recorded. Only actual team approval can complete this gate; stop before Operations.

The course does not explicitly require a separate full keyboard walkthrough. Under the revised acceptance scope, mouse-based human functional testing is sufficient; no dedicated or embedded keyboard check is mandatory. Existing keyboard support is retained but not specifically verified, and no keyboard-accessibility pass is claimed.

## AI-assisted trial evidence — not member acceptance

An earlier AI-operated browser journey and 22 passing automated cases are recorded in [agent-user-flow-test.md](agent-user-flow-test.md). A later local UI check exercised these flows:

1. **Discover and recipe details — PASS.** Searching “Cucumber” returned two recipes. The Chinese and Lunch filters worked. Recipe details showed ingredients and cooking instructions. Adding Cucumber and daikon salad placed it in the unsaved Wednesday lunch draft.
2. **Manual plan and shopping list — PARTIAL.** The shopping list calculated ingredient amounts for the draft. After clicking “Skip the remaining unplanned meals,” at least one meal was still open and Save remained disabled. The plan was not saved.
3. **Pantry and Preferences — INPUT CHECKED.** Pantry displayed as empty. The ingredient selector accepted cucumber and the amount field accepted `100`; it was not saved. The diner control changed from 1 to 2 and back to 1; preferences were not saved.
4. **Cooking preview and cancel — PASS.** The preview displayed recipe quantities and whole-count suggestions. The flow was exited without confirming, and History showed no cooking records.

This check used one already-running local app session; it was not an isolated database run or a set of individual member laptop runs. The executor was Codex, not a human teammate. Human functional acceptance, fresh-laptop validation and final team approval remain pending.
