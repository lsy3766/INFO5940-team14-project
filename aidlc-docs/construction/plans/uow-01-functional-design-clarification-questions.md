# UOW-01 Functional Design — Focused Clarification

Status: Answer A with rationale received and validated. The original nine choices remain unchanged. Linked-dish conflict is resolved conservatively; finalized Functional Design plan still requires explicit approval.

## Question 1: Undo after a later edit to a linked planned dish

Example: the user confirms cooking a linked dish, then replaces/skips that planned dish or edits its relevant saved state without changing stock. Q7's global inventory-version check still passes. How should undo avoid overwriting the later plan action?

A) Reject the entire undo if a linked dish's relevant revision/state differs from the event's post-confirmation state, even when stock version matches. Explain the conflict and leave stock and plan unchanged; offer separately confirmed manual correction. If revisions match, restore stock once and reopen only linked instances atomically. This extends conservative undo safety to linked plan state.

B) If Q7's stock-version guard passes, allow stock compensation but preserve newer linked-dish edits rather than reopening them. Show the retained plan states in the undo preview and require explicit confirmation. This is an amendment to Q9's reopening behavior for the conflict case and needs corresponding upstream story/contract review.

X) Other (define stock/plan behavior, atomicity and confirmation scope explicitly).

[Answer]: A — Reject undo when linked plan state has changed. Reason: Undo should not overwrite a later user decision. Rejecting the whole operation keeps stock and plan state consistent; the user can make a separately confirmed manual correction if needed.

Add a short label and reason. After validation, review and explicitly approve the finalized Functional Design plan before artifact generation. No key or secret is requested.

## Answer validation
Recorded at 2026-12-08T22:00:01Z. Selected A rejects the entire undo on a linked-dish state/revision conflict, preserving both current stock and newer user plan decisions. This is consistent with the existing global stock guard, atomicity and once-only compensation. No contradictory branch remains; no further clarification needed. Answer submission is not finalized-plan or artifact approval.
