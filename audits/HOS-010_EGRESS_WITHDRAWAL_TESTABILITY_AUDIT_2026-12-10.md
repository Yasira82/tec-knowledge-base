# HOS-010 Egress/Withdrawal Verification Matrix — Testability Audit Addendum

**Date:** 2026-12-10  
**Status:** INTERNAL DOCUMENTATION REVIEW — PROPOSED; NOT TEST EXECUTION  
**Related matrix:** `HOS-010_EGRESS_WITHDRAWAL_CONTRACT_VERIFICATION_MATRIX_2026-12-09.md`  
**Reviewed source baselines:** HOS-004 v0.6 §10.3 (blob `b633cec4d1d8582c07c8c96eee1075fcc11687ac`); HOS-010 v0.5 §§13.2–13.11 (blob `fa333f042476fa034073536f0a9e305f299a9566`); verification matrix blob `8b4f6cae1c363bd01a3dc48c30ea61a6a67a75b5`.  
**Scope restriction:** HOS-003 source content was not fetched, opened, or reviewed.  
**Execution statement:** No tests, simulations, adapter probes, fault injection, CI, runtime checks, or production verification were performed.

## 1. Executive disposition

The 18 EWG entries are correctly traceable at a high level to HOS-004 §10.3(a)–(m), HOS-010 §§13.8–13.11, and (for EWG-17/18) HOS-009 §§8.3–8.4. They form a useful acceptance-scenario inventory, but they are **not yet execution-ready test cases**.

The principal reason is not missing scenario intent. It is the absence of an approved authority model and selected adapter contract, together with underspecified deterministic fixtures, exact terminal-state assertions, boundary-observation methods, and named owners/reviewers. A matrix row that says “boundary-level negative evidence” does not itself define how absence of boundary acceptance is proven.

**Disposition:** all EWG-01..18 remain NOT RUN. None is PASS, FAIL, or CLOSED. HOS-XDOC-002 and HOS-COV-003 remain OPEN/BLOCKER. ADR-HOS-001/002/003 remain PROPOSED. Internal readiness remains 0/12.

## 2. Review method and evidence standard

Each row was checked against these dimensions:

1. **Fixture/preconditions:** identities, permission scope/epoch, initial states, queue/attempt state, authority availability, and synthetic data.
2. **Deterministic orchestration:** explicit pause/barrier points, event ordering, fault injection, repeatability, and bounded race schedule.
3. **Action and ordering:** the exact operation sequence and which logical authority serializes it.
4. **Expected result:** one unambiguous terminal state and explicit forbidden states/transitions.
5. **Evidence:** authoritative fence record, attempt-bound adapter receipt/query, queue/cancellation disposition, final-boundary observation, recovery record, and correlation identifiers as applicable.
6. **Source traceability:** source clause and invariant linkage.
7. **Ownership and independence:** execution owner, adapter/authority owner, domain acceptance owner, and independent reviewer.
8. **Execution dependency:** pure contract review versus adapter, operational environment, authority decision, or specialist review.

Evidence must distinguish:
- a durable withdrawal fence from a UI acknowledgement;
- an application queue disposition from transport-boundary non-acceptance;
- actual boundary-event order from later reconciliation-commit chronology;
- an attempt-bound transport receipt from local callbacks/logs;
- a blocked/unknown outcome from a successful suppression result.

A negative assertion (“no protected bytes crossed”) requires an authoritative, bounded observation method for the defined Server Egress Boundary. Absence of an application log or receipt alone is insufficient unless the selected adapter's reviewed contract establishes that absence as conclusive.

## 3. Per-case testability findings

| ID | Specification-level review | Execution blockers / required tightening | Classification |
|---|---|---|---|
| EWG-01 | Scenario and source mapping are clear: HOS-004 §10.3(a), HOS-010 §13.8(A), §13.10. | Define initial epoch/token, exact read pause barrier, withdrawal fence commit event, resumed operation, and explicit assertions: stale token rejected; no protected result returned as eligible; no final handoff. Capture token issuance and final-authority decision under one correlation chain. | Adapter/authority + deterministic harness |
| EWG-02 | Queue-before-fence race maps to §10.3(b)/§13.8(B). | Specify queue state and cancellation point. Define how the test proves the item never crossed the boundary, including the observation interval and authoritative adapter query/receipt semantics. Assert durable fence precedes resumed dequeue and terminal disposition is suppression/cancellation, not crossed or unknown unless evidence is genuinely ambiguous. | Adapter + operational boundary evidence |
| EWG-03 | Transport-first, withdrawal-second, late reconciliation maps to §10.3(c)/§13.8(C). | Requires an adapter receipt proving acceptance at the defined boundary and a separately verifiable event-order relation. Specify how “transport accepted first” is established without relying on wall-clock timestamps or later commit sequence. Assert distinct event-order and reconciliation-commit references. | Adapter + ADR-HOS-003 + specialist review |
| EWG-04 | Delayed queue and stale-token rejection map to §10.3(d)/§13.8(D)/§13.10. | Define the queue hold barrier, old/new epoch values, final-boundary decision, and exact no-handoff observation. This overlaps EWG-02 but tests delayed dequeue after the fence; preserve it as a distinct regression case. | Adapter + deterministic harness |
| EWG-05 | Repeated race and exactly-one-terminal-outcome requirement map to §10.3(e)/§13.8(E). | “Repeatedly” is not a reproducible schedule. Define bounded iterations, seeded/barrier-controlled interleavings, allowed terminal-state truth table, duplicate-event key, and criteria for UNKNOWN. A stress run alone cannot prove all interleavings. | Adapter + concurrency harness + ADR-HOS-003 |
| EWG-06 | Fault families map to §10.3(f)/§13.8(F), but the row combines several materially different faults. | Split into independently executable subcases: async buffering; failed handoff; cancellation failure; authority timeout; stale token; retry; concurrent requests; delayed invalidation; ordering-authority outage. For each define injection point, expected state, whether withdrawal is confirmed/unconfirmed, and evidence. Do not report one aggregate pass if any subcase is omitted. | Adapter + operational fault injection + authority |
| EWG-07 | Queue/serialization is not egress; maps to §10.3(g)/§13.8(G). | Define positive controls showing the observer detects a genuine boundary acceptance, then prove the non-acceptance path. Assert no EGRESS_CROSSED terminal event and no boundary-acceptance evidence; absence alone is insufficient without a bounded authoritative query. | Adapter contract + boundary observer |
| EWG-08 | Crash after acceptance/before commit maps to §10.3(h)/§13.8(H). | Specify crash cut point, durable receipt persistence/query semantics, same-attempt recovery, and concurrent-withdrawal schedule. Assert no replacement attempt, no guessed terminal state, and distinct event-order proof versus later commit. | Adapter durability + recovery environment + ADR-HOS-003 |
| EWG-09 | Crash before acceptance/before commit maps to §10.3(i)/§13.8(I). | “Before acceptance” must be established by the adapter, not merely assumed from crash placement. Define conclusive rejection/non-acceptance evidence; otherwise expected result is UNKNOWN. Include concurrent withdrawal and assert its fence is independent of unresolved attempt recovery. | Adapter durability + recovery environment |
| EWG-10 | Duplicate/delayed/reordered/replayed receipt handling maps to §10.3(j)/§13.8(J). | Define replay permutations, idempotency key, receipt authenticity/attempt binding, duplicate terminal-event query, and cross-attempt replay negative control. Specify whether conflicting receipts yield UNKNOWN/incident rather than last-write-wins. | Adapter + contract/security review |
| EWG-11 | Retry prohibition maps to §10.3(k)/§13.8(K). | Define original unresolved attempt fixture, retry API/action, affected scope, and observable denial. Assert no new release-attempt identity, no second handoff, and original attempt remains unresolved until conclusive reconciliation. | Adapter + integration harness |
| EWG-12 | Immediate withdrawal during UNKNOWN maps to §10.3(l)/§13.8(L)/§13.2. | Define pre-existing UNKNOWN record and pending reconciliation state. Assert fence commit and acknowledgement occur without waiting for receipt resolution; acknowledgement distinguishes effective withdrawal from pending reconciliation; subsequent processing and handoffs are blocked. Capture ordering and latency bounds only after an authority contract defines them. | Authority decision + adapter + privacy/UX review |
| EWG-13 | Timeout/outage/missing receipt maps to §10.3(m)/§13.8(M). | Recovery/escalation owner/path is explicitly unassigned. Define separate outage and missing-receipt fixtures, timeout source/threshold, expected UNKNOWN/UNRESOLVABLE transition, and containment. Until ADR-HOS-002 assigns authority, the case can be reviewed as a fail-closed requirement but cannot validate an approved escalation route. | Authority decision + operational fault injection |
| EWG-14 | Metadata obligations map to §13.9. | Convert the prose list into a versioned logical schema/contract with required/conditional fields, allowed enums, nullability, cardinality, and validation rules. Add privacy assertions and negative tests for prohibited source content/direct identifiers. A schema validation pass does not prove retention/access policy. | Pure contract/schema work now; privacy owner review required |
| EWG-15 | Token scope and binding map to §13.10. | Define token contract fields and canonical scope equality rules, issuer/authority identity, versioning, expiry/revocation semantics if any, signature/integrity expectations, and exact stale-token rejection cases. Do not invent cryptographic or expiry choices before authority/adapter design. | Contract design now; authority + adapter feasibility |
| EWG-16 | Post-fence processing denial maps to §13.11 and §13.2. | Define protected-source-read instrumentation and a positive control. Assert the fence check precedes every protected read/processing entry point and no token is minted. Need implementation-level instrumentation to prove “no read began”; a denial response alone is insufficient. | Adapter/implementation + operational evidence |
| EWG-17 | Authority outage semantics map to HOS-009 §8.3 and HOS-010 §13.11. | Separate “authority unavailable before fence commit” from “fence committed but acknowledgement path unavailable.” Expected user-facing state differs: no effective-withdrawal claim until durable fence is confirmed; if already committed, recovery must not roll back effectiveness. Define fail-closed behavior, durable query/recovery, and escalation. | Authority decision + operational fault injection + privacy review |
| EWG-18 | Withdrawal/deletion/reconciliation distinction maps to HOS-009 §§8.3–8.4 and HOS-010 §§13.2/13.11. | Specify canonical API/UI state vocabulary and transition truth table; define representative states for effective withdrawal, deletion request/progress/completion, and prior-egress reconciliation. Require privacy and UX review plus contract tests proving no status collapse. | Contract review now; privacy/UX/accessibility owner review |

## 4. Cross-cutting gaps in the current matrix

### 4.1 Missing deterministic fixture contract
The matrix §2 lists useful execution metadata but does not yet define a reusable fixture schema or mandatory initial-state template. Before implementation tests, define at minimum:
- synthetic subject/account and purpose/data scope;
- initial permission authority and epoch;
- analysis-run and release-attempt identities;
- token issuance and queue/transport state;
- authority availability state;
- adapter build/configuration and boundary definition;
- explicit synchronization barriers and fault cut points;
- bounded observation/query window and cleanup.

### 4.2 No exact terminal-state truth table
The source contracts distinguish EGRESS_CROSSED, RELEASE_SUPPRESSED, EGRESS_OUTCOME_UNKNOWN, withdrawal acceptance, and reconciliation states. The matrix should define per-case allowed and forbidden combinations, including the distinction between a durable fence and the prior attempt's outcome. In particular, never collapse:
- effective withdrawal + pending prior-attempt reconciliation;
- unconfirmed withdrawal because the authority could not commit the fence;
- proven prior egress before withdrawal;
- unresolved event order;
- suppression proven before boundary acceptance.

### 4.3 Boundary-negative evidence is not yet operationalized
For EWG-02/04/07/16, “no protected bytes crossed” and “no protected read began” need authoritative observation points. The selected adapter/implementation owner must define how those facts are observed and what the observer cannot prove. Logs, queue state, and absence of receipts are not sufficient by themselves without a reviewed completeness contract.

### 4.4 Race reproducibility and crash recovery
EWG-05/06/08/09/10 need deterministic barriers, injected crash locations, replay schedules, and repeatable artifacts. A random stress test may supplement but not replace controlled interleaving tests. Each subcase must have its own result.

### 4.5 Authority and independent review are prerequisites
The logical Egress/Withdrawal Ordering Authority, permission-state authority, recovery/escalation owner, adapter owner, and independent reviewers are not appointed. ADR-HOS-001/002/003 remain PROPOSED. No test plan can silently choose those responsibilities.

## 5. Work that can proceed now versus blocked work

| Workstream | Can proceed now? | Permitted scope |
|---|---|---|
| Source-to-matrix mapping | YES | Documentation-level traceability and consistency review of HOS-004 §10.3(a)–(m) and HOS-010 §§13.2–13.11. |
| Test-case specification refinement | YES, limited | Add fixtures, state truth tables, exact assertions, and evidence templates as proposals; do not claim executable readiness. |
| EWG-14 metadata contract | YES, limited | Draft schema-neutral field/enum/conditionality specification and privacy negative assertions; requires privacy owner acceptance. |
| EWG-15 token contract | YES, limited | Clarify required binding dimensions and stale-token cases; cryptographic, expiry, and authority choices remain undecided. |
| Adapter selection/feasibility | NO | Requires accountable platform/transport owner and approved authority boundaries. |
| Final-boundary acceptance/cancellation proof | NO | Requires selected adapter, implementation, and authoritative boundary observation. |
| Crash/replay/fault-injection execution | NO | Requires adapter implementation, isolated test environment, and deterministic harness. |
| Authority outage and withdrawal acknowledgement verification | NO | Requires authority decision and operationally testable authority implementation. |
| Escalation/resume-path validation | NO | Requires ADR-HOS-002 and named recovery/escalation owner. |
| Event-order versus reconciliation chronology proof | NO | Requires ADR-HOS-003 and independent distributed-systems review. |
| User-facing distinction of withdrawal/deletion/reconciliation | PARTIAL | Contract vocabulary can be drafted now; acceptance requires privacy, UX, and accessibility owners. |
| Independent sign-off / blocker closure | NO | Requires qualified independent reviewers, evidence artifacts, and accountable owner acceptance. |

## 6. Required next artifacts before execution

1. **EWG Case Fixture & Assertion Specification:** one record per EWG case with initial state, barriers, action sequence, allowed/forbidden state table, timeout/observation window, and evidence IDs.
2. **Adapter Evidence Contract:** boundary definition, durable receipt/query contract, cancellation/suppression semantics, same-attempt recovery, replay/idempotency, and limits of negative evidence.
3. **Authority Decision Record completion:** resolve the distinct permission authority, LifeConsent capability role, Egress/Withdrawal Ordering Authority, recovery/escalation authority, and event-order representation without conflating them.
4. **Evidence capture template:** exact build/config, fixture IDs, deterministic schedule/seed, event and attempt references, authoritative evidence locations, result/defect disposition, owner and independent reviewer.
5. **Independent review plan:** separate security/privacy, distributed-systems, integration/platform, and UX/accessibility review responsibilities.

## 7. Gate and status

- EWG-01..18: **NOT RUN**.
- Test readiness: **NOT EXECUTION-READY**; specification refinement can continue.
- Adapter: **NOT SELECTED**.
- Authority decisions ADR-HOS-001/002/003: **PROPOSED**.
- Named test, adapter, authority, recovery, privacy, and independent review owners: **TBD**.
- HOS-XDOC-002: **OPEN/BLOCKER**.
- HOS-COV-003: **OPEN/BLOCKER**.
- Internal HOS readiness: **0/12**.
- Third-party review: **DEFERRED**.
- Implementation/release authorization: **NONE**.

This addendum is a documentation-level testability audit. It does not execute, pass, fail, approve, or close any test, requirement, blocker, ADR, or HOS document.

## 8. G0 follow-up — ambiguous fence-commit response (2026-12-10)

The formal abstract-contract review identified a distinct failure case not covered by the earlier EWG-17 split:

- **EWG-17a:** authority unavailable before any durable fence — withdrawal remains unconfirmed.
- **EWG-17b:** fence is durably committed but acknowledgement delivery is unavailable — withdrawal remains effective.
- **EWG-17c (proposed):** the fence request may have committed, but the response is lost or times out, so the caller cannot distinguish commit from non-commit.

EWG-17c requires a stable withdrawal-request identity and an authoritative status/query operation for that same request. The expected result is FENCE_COMMIT_UNKNOWN, no effective-withdrawal acknowledgement until durable F is confirmed, and fail-closed protected processing/handoffs while the result remains ambiguous. Resolve to FENCED only with durable commit evidence, or to FENCE_UNCONFIRMED only with definitive non-commit evidence.

This is a documentation-level fixture extension. The idempotency and query contract, authority owner, and operational fault-injection environment remain TBD. **EWG-17c is NOT RUN**; this addendum does not close HOS-XDOC-002, HOS-COV-003, or any other blocker.
