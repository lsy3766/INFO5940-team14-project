> Current acceptance scope (confirmed 2026-12-09T03:26:56.898740+00:00): Human functional acceptance is required. Dedicated keyboard testing, including a mandatory core-keyboard check within that pass, is not a release gate for this submission. Existing keyboard support is retained but not specifically verified; no keyboard-accessibility pass or certification is claimed. This supersedes earlier mandatory keyboard-acceptance wording, without rewriting historical answers or approvals. Five individual laptop runs, at least one fresh-laptop README setup verification, and actual team approval of Build and Test remain required and pending.

# UOW-01 Technology Stack Decisions

Status: Both NFR Requirements artifacts explicitly approved by the team; recorded at 2026-12-08T22:34:37Z. Requirements/evidence definitions are not measured results.

## Decision basis

These decisions carry forward the approved technical environment, Inception NFR-01–09, Functional Design and NFR plan choices A/A/A/B. This is a specification of selected technologies and required verification, not a compatibility test or dependency lockfile. No package installation, model request or source acquisition occurred while generating these documents.

## Selection register

| ID | Selected direction | Reason and boundary | Verification before implementation acceptance |
| --- | --- | --- | --- |
| TS-01 | Python 3.12.x, venv and pip | Existing team baseline; one primary language across local services/policies/UI. | Record exact interpreter and mutually compatible package releases on fresh environments; pin reproducibly in the approved Code Generation step. |
| TS-02 | FastAPI with Pydantic v2 contracts | Existing typed input/output and centralized error boundary; no model authority via raw JSON. | Invalid finite/decimal/serving/action cases, safe typed mapping and TestClient compatibility. Shared contracts never import implementations. |
| TS-03 | Streamlit English local interface | Existing waiting/final UI choice; one local user, editable forms and explicit saves. | Ensure localhost bind, stable preview/request IDs across reruns and keyboard core flows; rerun cannot repeat business writes. |
| TS-04 | Python sqlite3 / SQLite local database | Existing cohesive gateway transactions, revisions and durable idempotency. | NFR Design must specify transaction/connection/constraints and complete stopped-app snapshot handling; failure/restart/replay tests validate atomic boundaries. No ORM/service split required. |
| TS-05 | Python Decimal and pure policy modules | Approved compatible-unit arithmetic, exact normalized identity and explicit precision/whole-count review. | Reference arithmetic and normalization properties; preserve decimal strings at boundaries and approved round-half-up disclosure. No float-based stock math. |
| TS-06 | Local ingredient/tag filtering plus keyword ranking | Approved local RAG; deterministic source-grounded retrieval. | Distinct eligible corpus floor, stable ranking, reviewed family metadata and exclusion filtering. No vector database, embedding service or general search dependency required. |
| TS-07 | HTTPX and Beautiful Soup 4 for supported source import | Existing bounded public source-fetch/parser baseline, Recipe JSON-LD where available. | Review terms/allowlist, resolver/redirect safety, size/time caps, hostile content tests and pasted-text recovery before accepting imported records. JSON parsing is validation, never execution. |
| TS-08 | Gemini Developer API, gemini-3.5-flash-lite, direct provider SDK | Existing free-only model choice and native tool loop; preserve allowlisted read/compute boundary. | Identify official supported SDK/package and exact version during approved implementation planning, verify tool/timeouts/retry settings and account/quota/free-use constraints. Prior stdlib probe does not verify SDK integration. No alternative silently substituted. |
| TS-09 | Explicit bounded orchestration | No mandatory agent framework; transparent typed calls/results. | Total 120 seconds, three provider invocations, one requested revision, min(60 seconds, remaining) per call, automatic SDK retries disabled. Use fake clocks/tool sequences before actual evaluation. |
| TS-10 | pytest, FastAPI TestClient and Hypothesis | Previously selected full PBT with example-based API/domain/integration tests. | Include pytest/Hypothesis and compatible TestClient dependencies in development dependency manifest; run representative property and stateful suites under the actual pinned environment. See PBT-09 below. |
| TS-11 | Session-memory runtime diagnostics; explicit redacted evidence export | Q4 B avoids automatic persisted prompt/trace history. | No implicit file/database trace sink; verify restart clears traces while events/outcomes remain. Review exports before persistence; CI/provider errors must not leak credentials. |
| TS-12 | Manual stopped-application backup/restore documentation | Q3 A maintains bounded implementation scope. | Test consistent whole-state snapshot and restore warning on fictional data; no in-app snapshot UI, scheduler/cloud service or partial-history merge. |

## Dependency inclusion specification and PBT-09

Hypothesis is the selected Python property framework and pytest the runner, as already decided by the team. Required capabilities: domain-specific composite strategies, automatic shrinking, deterministic seed replay, pytest integration and rule-based state machines. The full enforcement mode is unchanged. No second application language with business logic is introduced.

The future development dependency manifest MUST explicitly include Hypothesis and pytest alongside compatible API test dependencies; application dependencies MUST cover FastAPI, Pydantic v2, Streamlit, HTTPX, Beautiful Soup 4 and the selected official provider SDK. sqlite3 and Decimal come from the Python standard library and are not third-party package installs. Record the manifest path and exact version resolution in the Code Generation plan; avoid inventing a currently existing requirements file or asserting compatible installed versions now.

PBT-09 verification disposition:

| Criterion | Current evidence / status |
| --- | --- |
| Framework selected and documented | Verified design selection: Hypothesis with pytest, inherited from actual team answers. |
| Custom generators, shrinking and reproducible seeds supported | Required framework capabilities and implementation configuration acceptance criteria; verify in actual pinned environment during Code Generation. |
| Included as project dependency | Not yet implemented/verified: no application/development dependency manifest exists. Inclusion is a mandatory Code Generation deliverable, not a passed check. |
| Primary languages covered | Python-only baseline; Hypothesis covers all identified P01–P10 business properties. |

This stage specifies the NFR framework decision. It does not claim that PBT-09 installation/configuration verification is complete. Missing actual manifest is a tracked implementation obligation, not evidence that a dependency was installed. Do not approve Code Generation completion without concrete manifest/configuration evidence. All property obligations must appear in the eventual code-generation checklist.

## Test implementation obligations carried forward

- Carry P01–P10 and the independent reference models from approved Functional Design into named property tests, plus critical examples from US-01–19. Keep example versus property tests clearly identifiable.
- Centralize valid recipes/quantities/plans/command strategies; add deliberate invalid partitions, edge diners 1/10, empty histories, stale snapshots, changed links and exact replay after later changes.
- Compare a state-machine model after every manual edit/confirm/replay/replace/skip/archive/undo command, not just final state. Check every atomic record, not balances alone.
- Preserve shrinking and seed-based reproduction; log a fixed or generated seed in CI and the shrunk counterexample on failure. Do not suppress flaky failures or disable shrinking to make runs pass.
- Keep regular tests offline with provider/network fakes and isolated temporary databases. Add explicit examples for critical cooking/undo/permission paths and permanent regressions for discovered counterexamples.
- Execute ten separately frozen actual agent cases and export reviewed redacted trace summaries. Connectivity, mocked tests and synthetic data cannot replace actual usefulness or eligible corpus evidence.

## Scope, impact and pending engineering verification

QN-01–16 in [nfr-requirements.md](nfr-requirements.md) define verification outcomes. Retain the one-unit M01–M10 layout and shared app/contracts; no reverse imports, direct model writes or UI database access. NFR Design should specify the bounded-call clock/cancellation path, SQLite transaction and revision guards, safe-fetch controls, validation/error boundaries and offline test isolation. None is implemented here.

These selections do not change FR-01–16 or story outcomes. NFR-04 is refined by a total planning bound and explicit workload; NFR-05/07/08 and AC-06–08 gain retention/recovery/test evidence definitions. ToolTrace is session-memory-only by default; CookingEvent, CompensationEvent, RequestOutcome and saved plans remain durable. This distinction refines Functional Design without changing its approved transaction semantics. No new product feature or provider is inferred.

Exact releases and official API integration details must be verified from primary documentation and a real compatible environment before implementation; this artifact intentionally makes no claim about latest versions. Known feasibility dependencies remain account/free quota, permitted complete corpus and measured actual performance. Failed checks require an explicit report and team decision where scope/provider changes are needed.

## Review gate and extension applicability

Await separate team approval of both NFR artifacts before NFR Design. PBT-09 selection/design specification is present; manifest installation and configuration are pending, explicitly unverified, and must be enforced during Code Generation. PBT-01 remains carried from design; PBT-02–08/10 execution verification is N/A in this requirements stage and retained as future obligations. Security/Resiliency extension rule sets remain disabled; explicit safety and transaction requirements are still mandatory. No code, tests, lockfile, CI or deployment has been generated.


## Explicit team approval

Recorded at 2026-12-08T22:34:37Z: team selected Continue to Next Stage in response to the two-artifact approval gate. Both NFR Requirements artifacts are approved; NFR Design planning authorized. Earlier review language describes the pre-approval gate; it does not override this record. No implementation verification or later-stage approval is inferred.
