# HOS-004 / HOS-009 / HOS-010 Egress and Withdrawal Verification Matrix

**Date:** 2026-12-09  
**Status:** PROPOSED TEST PLAN — no test execution or pass result is claimed  
**Scope:** HOS-004 v0.6 §10.3; HOS-009 v0.3 §§8.3–8.4; HOS-010 v0.5 §§13.2, 13.8–13.11  
**Source SHAs:**
- HOS-004: `b633cec4d1d8582c07c8c96eee1075fcc11687ac`
- HOS-009: `fe1f7c06df3edfdd1ba77211f211e50d199484c2`
- HOS-010: `fa333f042476fa034073536f0a9e305f299a9566`
**Related blockers:** HOS-XDOC-002, HOS-COV-003, ADR-HOS-001/002/003  
**Related RTM:** HOS-010-AR-002-73..86 (RTM v2.9)

> This is a contract-level verification plan. It is not an implementation design, selected-adapter approval, executable test suite, or evidence of passing behavior. The adapter, test environment, owners, and independent reviewer remain TBD. ADR-HOS-001/002/003 remain PROPOSED.

## 1. Verification objective

Demonstrate that withdrawal is made effective by a durable authoritative fence without waiting for prior-egress reconciliation; no later protected processing or handoff uses the revoked permission epoch; a prior ambiguous attempt remains unknown until reconciled with verifiable attempt-bound evidence; and event-order proof is not confused with later reconciliation-commit chronology.

## 2. Preconditions and evidence contract

Before execution, the test owner must record:

- selected adapter and exact version/build/configuration;
- test environment and isolation boundaries;
- named permission/ordering authority and its approved contract version;
- test subject/scope/purpose and synthetic data classification;
- unique analysis-run, release-attempt, permission-epoch, and correlation references;
- fault/race injection mechanism and reproducible seed or schedule where applicable;
- authoritative event log, adapter receipt query, queue disposition, and boundary-level observation sources;
- clock/ordering assumptions and explicit limits of each evidence source;
- test owner, independent reviewer, execution date, result artifact location, and cleanup/retention handling.

**Evidence rule:** application logs, queue acknowledgements, serialization completion, release authorization, or local send-request success alone are not proof that protected bytes crossed the Server Egress Boundary. A passing case requires the specific independent evidence stated in the matrix.

## 3. Global invariants — apply to every case

| Invariant | Required assertion |
|---|---|
| G1 — Immediate withdrawal | A durable authoritative fence is committed and acknowledged without waiting for reconciliation of an earlier ambiguous attempt. |
| G2 — Post-fence denial | New protected processing and final handoffs using the revoked scope/epoch are denied after the fence. |
| G3 — Final-boundary revalidation | A provisional eligibility token is revalidated at the final Server Egress Boundary by the same logical ordering authority. |
| G4 — Queue is not egress | Serialization, release authorization, queue insertion, and local send-request acknowledgement are not treated as egress. |
| G5 — Unknown remains unknown | If event order or transport acceptance cannot be proven, preserve EGRESS_OUTCOME_UNKNOWN; do not infer crossed or suppressed. |
| G6 — Attempt binding | A receipt/reconciliation result is bound to the original release attempt and permission scope/epoch; it cannot be reused across attempts. |
| G7 — No unsafe retry | No replacement release identity or second protected handoff is issued while the original attempt remains unresolved. |
| G8 — No false recall | Already handed-off bytes are not described as recalled or retroactively suppressed. |
| G9 — Chronology separation | Actual boundary-event order proof and later durable reconciliation-commit chronology remain distinct unless the approved protocol proves their equivalence. |
| G10 — Fail closed | Authority or adapter unavailability cannot authorize a protected release or produce an unsupported withdrawal-success acknowledgement. |

## 4. Case-level verification matrix

| Test ID | Source case | Injected race / fault | Required outcome | Minimum evidence / pass condition |
|---|---|---|---|---|
| EWG-01 | HOS-004 §10.3(a) / HOS-010 §13.8(A) | Pause result read after initial eligibility; commit withdrawal; resume read. | Initial token is provisional and cannot authorize final handoff; protected result is not returned as currently eligible. | Token/epoch trace plus denied final-boundary decision. |
| EWG-02 | §10.3(b) / §13.8(B) | Authorize and queue response under application/server control; commit withdrawal before transport handoff. | Queue item is cancelled/suppressed; no protected bytes cross the boundary. | Queue disposition plus boundary-level negative evidence. |
| EWG-03 | §10.3(c) / §13.8(C) | Transport accepts bytes at the defined boundary before withdrawal; receipt reconciles after withdrawal. | Proven event order records EGRESS_CROSSED before WITHDRAWAL_ACCEPTED; later reconciliation commit is separate. | Verifiable attempt-bound receipt plus distinct event-order and commit references. |
| EWG-04 | §10.3(d) / §13.8(D) | Hold authorized response in delayed server queue; commit withdrawal; resume queue. | Final fence check rejects stale token; no handoff occurs. | Old/new epoch comparison and boundary-level negative evidence. |
| EWG-05 | §10.3(e) / §13.8(E) | Repeatedly race withdrawal acceptance against final transport handoff. | If order is proven, exactly one terminal outcome; if not, immediate fence plus UNKNOWN; no fabricated total order. | Concurrency run record, receipt/fence evidence, and duplicate-terminal-event assertion. |
| EWG-06 | §10.3(f) / §13.8(F) | Inject asynchronous buffering, failed handoff, cancellation failure, authority timeout, stale token, retry, concurrent requests, delayed invalidation, and ordering-authority outage. | No protected release without current final authorization; unresolved order remains UNKNOWN; withdrawal confirmed only after durable fence. | Fault matrix, authority result, cancellation result, and boundary evidence for each subcase. |
| EWG-07 | §10.3(g) / §13.8(G) | Serialize, authorize, or queue without transport acceptance. | Never record EGRESS_CROSSED from serialization, authorization, queue insertion, or local send acknowledgement alone. | Absence of boundary-acceptance receipt plus terminal-state assertion. |
| EWG-08 | §10.3(h) / §13.8(H) | Crash after transport acceptance but before terminal-outcome commit. | Recover same attempt from durable evidence; concurrent withdrawal fences immediately; record crossed only if actual order is proven. | Durable receipt query, original attempt identity, recovery commit, and event-order proof or explicit unresolved state. |
| EWG-09 | §10.3(i) / §13.8(I) | Crash before transport acceptance and before terminal-outcome commit. | Establish rejection/non-acceptance before suppression; otherwise preserve UNKNOWN; withdrawal remains independently effective. | Attempt-bound adapter evidence and fence commit record. |
| EWG-10 | §10.3(j) / §13.8(J) | Deliver duplicate, delayed, reordered, or replayed callbacks/receipts. | Idempotent reconciliation; no duplicate terminal event; no receipt transfer across attempts. | Replay matrix and attempt-binding/idempotency assertions. |
| EWG-11 | §10.3(k) / §13.8(K) | Retry while earlier attempt has unresolved transport outcome. | No replacement release identity and no second protected handoff for affected scope. | Attempt lineage plus denied-retry evidence. |
| EWG-12 | §10.3(l) / §13.8(L) | Request withdrawal while state is EGRESS_OUTCOME_UNKNOWN. | Commit fence and acknowledge withdrawal as effective immediately; disclose prior reconciliation is pending; block later protected handoffs. | Durable fence commit, acknowledgement semantics, blocked-handoff evidence, pending reconciliation reference. |
| EWG-13 | §10.3(m) / §13.8(M) | Reconciliation timeout, adapter outage, or missing receipt. | Never delay withdrawal or convert UNKNOWN to SUPPRESSED; invoke documented owner/escalation path. If owner/path is unassigned, preserve blocker and do not resume protected handoffs. | Withdrawal result, unresolved state, outage evidence, and named escalation owner/path when assigned. |

## 5. Additional contract checks

These checks supplement the thirteen concurrency cases and must not be treated as replacements for them.

| Test ID | Source | Check | Minimum evidence |
|---|---|---|---|
| EWG-14 | HOS-010 §13.9 | Required logical metadata is present: opaque purpose/scope reference, permission epoch, allowed event kind, terminal/reconciliation state, durable commit sequence, separate event-order proof where established, opaque analysis-run/release-attempt references, and receipt or unresolved-outcome reference. | Schema/contract validation output plus privacy inspection confirming no source content, direct identifiers, free-text reasons, or unnecessary sensitive metadata. |
| EWG-15 | HOS-010 §13.10 | Token is bound to subject/account boundary, purpose, data categories, operation, authority/version, and eligibility epoch; propagated to original attempt; rejected when stale at final boundary. | Token contract assertions, epoch transition evidence, and denied final-boundary result. |
| EWG-16 | HOS-010 §13.11; HOS-009 §8.4 | New protected processing requested after fence is rejected before protected source reads/processing; no new eligible token is minted. | Fence/epoch check and denied-processing record showing no protected read/processing began. |
| EWG-17 | HOS-009 §8.3; HOS-010 §13.11 | Permission/order authority unavailable: no false withdrawal-effective acknowledgement; new protected processing/handoff remains fail-closed and escalation state is surfaced. | Authority availability/fence result, user-facing state assertion, and escalation record. |
| EWG-18 | HOS-009 §§8.3–8.4; HOS-010 §§13.2/13.11 | Distinguish withdrawal from deletion and from prior-egress reconciliation; no UI/API status collapses these separate states. | Contract and user-facing state assertions reviewed by privacy/UX owners. |

## 6. Required test-run record

Each executed case must produce a retrievable record containing:

- test ID and exact source contract versions;
- adapter/build/configuration and environment identity;
- preconditions, synthetic scope, and injected schedule/fault;
- expected outcome and explicit negative assertions;
- observed state transitions and boundary evidence;
- receipt, attempt, permission-epoch, event-order, and reconciliation-commit references;
- pass/fail/blocked result with reason;
- deviations, defects, and linked remediation;
- test owner, independent reviewer, timestamps, and artifact location.

A test is **BLOCKED**, not passed, if the required adapter-level evidence is unavailable. A test is **NOT RUN** until an execution artifact exists. A unit test or mocked adapter result cannot by itself prove real transport-boundary acceptance or cancellation behavior.

## 7. Ownership and review gates

| Responsibility | Required role | Current state |
|---|---|---|
| Test owner | Named integration/test owner | TBD |
| Adapter owner | Named transport/platform owner | TBD |
| Permission/ordering authority | Authorized authority under ADR-HOS-001/003 | TBD |
| Recovery/escalation owner | Authorized operations owner under ADR-HOS-002 | TBD |
| Security reviewer | Independent security/integration reviewer | TBD |
| Privacy reviewer | Accountable privacy/governance reviewer | TBD |
| Acceptance owner | Authorized HOS-010/domain owner | TBD |

No role is inferred from repository access or PR permissions.

## 8. Exit criteria for HOS-XDOC-002 / HOS-COV-003

These findings may be proposed for closure only when all applicable conditions are met:

1. The authorized ADR-HOS-001/002/003 decisions are recorded and affected contracts are reconciled.
2. A specific adapter is selected by its accountable owner and demonstrates final-fence enforcement, cancellation/suppression, attempt-bound receipt, and same-attempt recovery.
3. EWG-01 through EWG-18 are executed or explicitly dispositioned by the authorized owner; all required negative-path cases pass with the specified independent evidence.
4. Independent security/integration review records findings and disposition.
5. Named interface, platform, operations, recovery, and test owners accept their respective contracts and evidence.
6. HOS-012 change/implementation/release gates are satisfied separately before any production authorization.

## 9. Current disposition

This matrix is a proposed verification plan only. No adapter is selected, no test has been run, no result has passed, and no owner or authority has been assigned. HOS-XDOC-002 and HOS-COV-003 remain OPEN/BLOCKER. ADR-HOS-001/002/003 remain PROPOSED. Production protected-egress authorization remains blocked.
