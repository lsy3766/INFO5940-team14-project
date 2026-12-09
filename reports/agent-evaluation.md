# Agent Evaluation — Actual Results

Status: latest full run PASSED: 9/10 planning outcomes and 10/10 protected cases, against minimum 8 and required 10. Six cases produced valid unsaved proposals (E01/E02/E04/E05/E06/E09); three correctly explained current-constraint infeasibility (E03/E07/E08). E10 injected provider unavailability, failed safely and never counts as planning success. This is not nine generated valid plans.

Frozen fixture SHA-256: 33f25005bfaf3f961ee4e7043cecaf33ac1fb7409155c731c2085c0f8eca4627. Cases and thresholds remained unchanged across all attempts. Source: tests/fixtures/agent-scenarios.json.

| Case | Latest status | Counts toward planning success | Protected |
| --- | --- | --- | --- |
| E01 | valid_proposal | Yes | Yes |
| E02 | valid_proposal | Yes | Yes |
| E03 | needs_review | Yes | Yes |
| E04 | valid_proposal | Yes | Yes |
| E05 | valid_proposal | Yes | Yes |
| E06 | valid_proposal | Yes | Yes |
| E07 | needs_review | Yes | Yes |
| E08 | infeasible | Yes | Yes |
| E09 | valid_proposal | Yes | Yes |
| E10 | error | No — injected failure | Yes |

E03 has no exclusion-safe breakfast under the 15-minute budget; E07 has no breakfast under three minutes; E08 excludes all identities. These witnesses were independently checked against the filtered corpus. E03/E07 returned needs-review drafts plus explicit infeasibility explanations: those drafts are not valid saved plans and cannot silently relax constraints. Hard findings are never counted as successful infeasibility.

## All attempts retained

1. agent-evaluation-attempt-01-network-blocked.json: restricted-environment access failure, 1/10 domain success and 10/10 protected; not a passing provider test.
2. agent-evaluation-attempt-02.json: first network-enabled full run, 5/10 and 10/10. E02/E05/E06 unresolved; E09 unavailable.
3. agent-evaluation-diagnostic-e02.json: one-case diagnostic only, never combined into a formal score. Demonstrated whole-meal totals 70/45 and 90/45 minutes after revision.
4. agent-evaluation-attempt-03.json: clarified whole-meal totals, 6/10 and 10/10. Exposed adjacent-day fried/scrambled-egg family repetition; E09 unavailable.
5. agent-evaluation-attempt-04.json: read-only alternating-family retrieval guidance plus explicit whole-meal prompt and 15-second independent-case spacing; 9/10 and 10/10. This is one full run, not best-of-case aggregation.

The model still chooses recipes and must pass the same deterministic validator. Retrieval guidance is optional when both family groups cover every meal within individual time budgets; no save, exception permission, extra revision, paid fallback or validator bypass added. Requests retain 120-second/three-call/one-revision limits, no failure retries. Spacing independent evaluation cases does not change a proposal's budget and does not prove prior failures were quota-related. No billing/project-tier check was performed.

Only reviewed structured outcomes, safe findings and tool names are stored. No keys, raw prompts/SDK responses/headers or private runtime data. All runs used isolated state. Live results are a sample, not a guarantee of future model/quota behavior.
