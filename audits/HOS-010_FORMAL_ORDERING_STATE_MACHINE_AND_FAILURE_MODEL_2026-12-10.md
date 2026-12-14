# HOS-010 — Formal Ordering State Machine & Failure Model

> **Document ID:** HOS-010-ORDERING-FSM  
> **Version:** 0.1 — Proposed refinement  
> **Date:** 2026-12-10  
> **Status:** PROPOSED — NOT APPROVED  
> **Classification:** Security / distributed-systems contract refinement  
> **Implementation authorization:** None  
> **Protocol / adapter selection:** None  
> **Execution status:** Abstract specification only; not executable TLA+, code, tests, or runtime evidence.

## 1. Purpose and disposition

This document refines the existing HOS-004 v0.6 §10.3 and HOS-010 v0.5 §§13.1–13.11 contract into an explicit abstract state machine and failure model.

It separates three facts that must never be collapsed:

1. **Permission/fence state:** whether protected processing and handoff remain permitted for a scope.
2. **Boundary outcome and event order:** whether the original attempt was accepted at the defined Server Egress Boundary and, when withdrawal exists, whether that event is proven before or after the withdrawal fence.
3. **Reconciliation state:** whether the evidence and terminal outcome have been durably reconciled.

The model is deliberately independent of database, lock, lease, broker, queue, consensus, cryptographic, and transport choices. It is a contract-level refinement, not a claim that any existing implementation can satisfy it.

**Current disposition:** all transitions and invariants below are proposed. The ordering protocol remains unselected; ADR-HOS-001/002/003 remain PROPOSED; no authority or specialist reviewer is appointed; EWG-01..18 remain NOT RUN; readiness remains 0/12.

**Scope exclusion:** HOS-003 source content was not opened and is outside this refinement.

## 2. Normative source baseline

This model is constrained by the following source clauses:

- HOS-004 v0.6 §10.3: immediate durable withdrawal fence; final-boundary serialization; provisional token; receipt-bound outcome; same-attempt recovery; separate boundary-event order and reconciliation-commit chronology; cases (a)–(m).
- HOS-009 v0.3 §§8.3–8.4: withdrawal becomes effective only after durable fence commit; prior ambiguous egress does not delay withdrawal; no false acknowledgement if the authority cannot commit; new protected processing and handoffs denied after the fence.
- HOS-010 v0.5 §§13.1–13.11: logical authorities; final fence validation; transport receipt; serialized terminal outcome; durable/queryable evidence; same-attempt recovery; acceptance cases A–M; metadata; provisional token; in-flight/outage translation.
- HOS-010 Boundary & Ordering Protocol Decision Record v0.1: assurance target, exact boundary, authority separation, UNKNOWN semantics, protocol selection gates.
- HOS-010 Adapter Evidence Contract and Adapter Feasibility Assessment: attempt-bound evidence and pattern-level feasibility limits.
- EWG-01..18 fixture/assertion specification and testability audit: proposed deterministic cases and evidence expectations.

If this refinement conflicts with a normative source, record the conflict and resolve it through the applicable owner/change-control process. This document does not silently amend HOS-004, HOS-009, HOS-010, any ADR, or the RTM.

## 3. Model scope and variables

### 3.1 Scope key

All ordering is scoped to the permission boundary defined by the authoritative policy, at minimum the relevant subject/account boundary, purpose, and data scope. No global total order across unrelated scopes is assumed.

For this abstract model, let:

- `scope` identify one governed permission scope;
- `epoch` be the monotonically changing permission/fencing version for that scope, or an equivalent authority-controlled version;
- `attempt_id` be an immutable identity for one protected release attempt;
- `withdrawal_request_id` be a stable identity for one withdrawal-fence request, retained for same-request status recovery;
- `run_id` be an opaque analysis-run reference;
- `token_epoch` be the epoch bound to the provisional eligibility token;
- `F` denote the durable withdrawal-fence event;
- `B` denote the factual boundary-acceptance/rejection event for the exact attempt;
- `C` denote the durable terminal-outcome commit for a conclusive attempt; for a normal resolved handoff, C is part of the same logical serialized contract as final validation and B;
- `R` denote the later recovery/reconciliation commit for an attempt whose outcome or F/B relation was previously unresolved. R may commit the terminal outcome as part of recovery, but its chronology never proves the original F/B event order.

These symbols are semantic references, not proposed physical fields or implementation names.

### 3.2 Independent state dimensions

The model uses independent state dimensions rather than one overloaded status.

**A. Permission state**

| State | Meaning | Protected processing / handoff |
|---|---|---|
| `PERMITTED(e)` | Current authoritative permission epoch is e and no withdrawal fence is effective for this scope | May proceed only with current authority and final-boundary validation |
| `FENCED(e+1)` | Durable withdrawal fence committed; epoch advanced or equivalent restriction made effective | Deny new protected processing and final handoffs using revoked permission |
| `FENCE_UNCONFIRMED` | Authority definitively confirms that the requested fence was not committed | Do not claim effective withdrawal; fail closed for protected processing and handoffs |
| `FENCE_COMMIT_UNKNOWN` | Fence commit request may have committed, but the caller lacks authoritative confirmation | Do not claim effective withdrawal until same-request status/query proves durable F; fail closed for protected processing and handoffs |

A request or UI action is not itself a fence. The effective state changes only when the authoritative fence is durable. A lost/ambiguous commit response is not proof of either commit or non-commit; preserve `FENCE_COMMIT_UNKNOWN` and query the same withdrawal request identity before resolving it.

**B. Boundary outcome and order**

Track both dimensions independently:

| Dimension | Values | Meaning |
|---|---|---|
| Boundary acceptance | `NOT_ATTEMPTED`, `ACCEPTED`, `NOT_ACCEPTED_CONFIRMED`, `UNKNOWN` | Whether the exact attempt crossed the defined boundary |
| Relation to fence | `NOT_APPLICABLE`, `BEFORE_FENCE`, `AFTER_FENCE`, `UNRESOLVED` | Proven relation of B to F where both events exist |

The relation `AFTER_FENCE` is a detected contract violation/security incident. Preserve the factual boundary result: if B is verifiably accepted after F, record that egress did cross (`EGRESS_CROSSED` as a factual event) and independently mark `CONTRACT_VIOLATION`; never erase it, relabel it as suppression, or present it as a compliant/authorized success. A compliant protocol must make this trace unreachable under its approved adapter/authority assumptions.

**C. Reconciliation state**

| State | Meaning |
|---|---|
| `NOT_REQUIRED` | No unresolved transport outcome requires recovery |
| `PENDING` | Original attempt requires evidence retrieval/reconciliation |
| `RESOLVED` | Sufficient authentic evidence has resolved the original attempt and required ordering |
| `UNRESOLVABLE` | Approved recovery has exhausted available evidence or cannot establish the result; UNKNOWN remains |

Reconciliation state does not control whether withdrawal is effective. In particular, `PENDING` is not a pending-withdrawal state.

**D. Terminal commit and compliance disposition**

| Dimension | Values | Meaning |
|---|---|---|
| Terminal-outcome commit C | `NOT_COMMITTED`, `COMMITTED`, `COMMIT_UNKNOWN` | Whether a conclusive terminal outcome has a durable commit reference; a commit response can itself be ambiguous |
| Compliance disposition | `COMPLIANT`, `CONTRACT_VIOLATION`, `UNRESOLVED` | Whether the observed boundary event complied with the approved fence/final-validation contract; this never overwrites the factual boundary outcome |

**E. Withdrawal acknowledgement / request knowledge**

The model must separately track whether F is confirmed durable, definitively not committed, or has an ambiguous commit result, and whether acknowledgement status is ready, delivery-pending, or delivered. A lost response after a possible commit is `FENCE_COMMIT_UNKNOWN`, not proof of non-commit.

### 3.3 Derived integration outcomes

The following externally meaningful outcomes are derived from the independent dimensions:

| Outcome | Required condition |
|---|---|
| `RELEASE_AUTHORIZED` | Diagnostic authorization only; no assertion of boundary crossing |
| `RELEASE_SUPPRESSED` | Positive evidence that the exact attempt was rejected/cancelled before B, or was prevented by a final fence check |
| `EGRESS_CROSSED` | Verifiable factual acceptance evidence for the exact attempt at B. If relation is `BEFORE_FENCE`, it is prior egress; if `AFTER_FENCE`, preserve the same factual crossing and add `CONTRACT_VIOLATION`; if relation is unresolved, retain `EGRESS_OUTCOME_UNKNOWN` as the unresolved overall outcome while preserving `boundaryOutcome=ACCEPTED` |
| `EGRESS_OUTCOME_UNKNOWN` | Acceptance is unknown, or acceptance is known but its relation to F is unresolved |
| `WITHDRAWAL_ACCEPTED` | F is durably committed; independent of reconciliation state |
| `WITHDRAWAL_ACCEPTED_PENDING_RECONCILIATION` | F is durably committed and at least one prior attempt remains `PENDING` |

Do not derive `RELEASE_SUPPRESSED` from missing receipts, absent logs, timeouts, process death, or an empty query result unless the approved evidence contract establishes affirmative non-acceptance at the boundary.

## 4. Abstract state machine

### 4.1 Attempt lifecycle

The following is a logical lifecycle. Implementations may use different internal representations only if they preserve the same externally verifiable transitions and invariants.

| State | Entry condition | Permitted next states |
|---|---|---|
| `CREATED` | Immutable attempt identity and scope/run references exist | `ELIGIBILITY_CHECKED`, `ABORTED_PRE_RELEASE` |
| `ELIGIBILITY_CHECKED` | Current permission decision read; token is provisional and epoch-bound | `PROCESSING`, `SUPPRESSED`, `UNKNOWN` |
| `PROCESSING` | Protected processing started under provisional eligibility | `QUEUED`, `SUPPRESSED`, `UNKNOWN` |
| `QUEUED` | Result remains in application/server-controlled buffering | `FINAL_CHECK`, `SUPPRESSED`, `UNKNOWN` |
| `FINAL_CHECK` | Same logical ordering authority is asked to validate the token at final handoff | `BOUNDARY_ACCEPTED_PENDING_COMMIT`, `SUPPRESSED`, `UNKNOWN` |
| `BOUNDARY_ACCEPTED_PENDING_COMMIT` | Boundary acceptance evidence exists, but durable terminal-outcome commit is not yet confirmed | `EGRESS_CROSSED`, `UNKNOWN` |
| `EGRESS_CROSSED` | Exact attempt's factual boundary acceptance is verifiably established and terminal outcome committed; complianceDisposition separately records COMPLIANT or CONTRACT_VIOLATION | Terminal factual outcome |
| `SUPPRESSED` | Exact attempt is affirmatively proven not to have crossed B and terminal suppression is committed | Terminal |
| `UNKNOWN` | Acceptance or event ordering cannot be established | `RECONCILING`, `UNRESOLVABLE` |
| `RECONCILING` | Recovery operates on the original attempt under the same logical ordering authority | `EGRESS_CROSSED`, `SUPPRESSED`, `UNRESOLVABLE` |
| `UNRESOLVABLE` | Approved recovery cannot establish outcome/order | Terminal for automated recovery; remains restrictive |

`BOUNDARY_ACCEPTED_PENDING_COMMIT` is an internal transient/ambiguous state, not permission to report success. If the process crashes here, the externally visible state is `EGRESS_OUTCOME_UNKNOWN` until durable evidence resolves it.

### 4.2 Withdrawal lifecycle

| State | Entry condition | Permitted next states |
|---|---|---|
| `WITHDRAWAL_REQUESTED` | User or authorized actor requests withdrawal | `FENCE_COMMITTING`, `FENCE_UNCONFIRMED` |
| `FENCE_COMMITTING` | Authoritative permission/ordering authority processes the request | `FENCED`, `FENCE_UNCONFIRMED`, `FENCE_COMMIT_UNKNOWN` |
| `FENCED` | Durable fence and epoch/version change are committed | Terminal for this withdrawal event |
| `FENCE_UNCONFIRMED` | Authority definitively confirms the fence was not committed | Retry/escalation only under approved policy; no effective-withdrawal acknowledgement |
| `FENCE_COMMIT_UNKNOWN` | Fence may have committed, but response/query evidence is ambiguous | Query the same withdrawal request identity; resolve only to `FENCED` with durable proof or `FENCE_UNCONFIRMED` with definitive non-commit proof |

When `FENCED` is reached, the system acknowledges effective withdrawal immediately. If any earlier attempt is `UNKNOWN` or `RECONCILING`, the acknowledgement may disclose pending reconciliation but must not wait for it.

### 4.3 Abstract transition diagram

```mermaid
stateDiagram-v2
    [*] --> CREATED
    CREATED --> ELIGIBILITY_CHECKED
    ELIGIBILITY_CHECKED --> PROCESSING
    ELIGIBILITY_CHECKED --> SUPPRESSED: fence / invalid token
    PROCESSING --> QUEUED
    PROCESSING --> SUPPRESSED: cancellation before boundary
    QUEUED --> FINAL_CHECK
    QUEUED --> SUPPRESSED: fence suppresses queue
    FINAL_CHECK --> SUPPRESSED: stale epoch / final deny
    FINAL_CHECK --> BOUNDARY_ACCEPTED_PENDING_COMMIT: verified boundary acceptance
    FINAL_CHECK --> UNKNOWN: boundary result ambiguous
    BOUNDARY_ACCEPTED_PENDING_COMMIT --> EGRESS_CROSSED: order + durable commit proven
    BOUNDARY_ACCEPTED_PENDING_COMMIT --> UNKNOWN: crash / commit ambiguity
    UNKNOWN --> RECONCILING
    RECONCILING --> EGRESS_CROSSED: same-attempt proof
    RECONCILING --> SUPPRESSED: affirmative non-acceptance proof
    RECONCILING --> UNRESOLVABLE: insufficient / conflicting evidence
```

The diagram is a conceptual transition map, not an executable model or a statement that the current implementation contains these states.

## 5. Serialization and event-order contract

### 5.1 Four separate event/commit facts

- **F — Fence commit:** the authoritative permission restriction becomes durable and effective.
- **B — Boundary acceptance/rejection:** the factual acceptance or affirmative rejection of the exact protected payload unit at the Server Egress Boundary.
- **C — Terminal-outcome commit:** the durable commit of a conclusive attempt outcome, serialized with final validation and B for a normal resolved handoff.
- **R — Recovery/reconciliation commit:** the later durable recovery record for a previously unresolved attempt; it may include C when evidence becomes conclusive, but its commit chronology remains distinct from the original F/B event order.

The model must preserve the actual relation between F and B independently of C and R. C records a conclusive terminal outcome. R records later recovery/reconciliation of a previously unresolved attempt and may include C when evidence becomes conclusive. Neither C nor R commit chronology proves the original F/B event order.

### 5.2 Required ordering cases

| Case | Proven facts | Required result |
|---|---|---|
| No withdrawal; final validation current; B accepted | B accepted under current permission | `EGRESS_CROSSED` after durable terminal commit |
| F commits before final handoff | F precedes final boundary decision | Reject stale token; prove no B; `RELEASE_SUPPRESSED` |
| B accepted before F; receipt reconciled after F | B `BEFORE_FENCE`; C/R later | Preserve `EGRESS_CROSSED` before `WITHDRAWAL_ACCEPTED` in the event-order relation; retain C/R commit chronology separately |
| F commits while attempt is queued | F precedes final boundary operation | Cancel/suppress queued result; no protected B |
| Attempt is in flight and relation cannot be proved | F durable; B/order unresolved | Acknowledge withdrawal; attempt `EGRESS_OUTCOME_UNKNOWN`; block subsequent protected handoffs in scope |
| B acceptance known but order relative to F unresolved | B `ACCEPTED`; relation `UNRESOLVED` | Keep `EGRESS_OUTCOME_UNKNOWN`; do not report a resolved `EGRESS_CROSSED` outcome |
| Adapter proves rejection before B | `NOT_ACCEPTED_CONFIRMED` | `RELEASE_SUPPRESSED` only after terminal outcome commit |
| Evidence proves B occurred after F | F precedes B | Record factual `EGRESS_CROSSED`, set `CONTRACT_VIOLATION`, preserve evidence and raise incident; do not suppress, erase, or present as compliant success |

### 5.3 Authority serialization requirement

The same logical Egress/Withdrawal Ordering Authority must govern:

1. current permission/fencing-epoch validation at the final boundary;
2. the final boundary acceptance/rejection decision;
3. durable terminal-outcome commitment C for a resolved handoff.

R is the later recovery/reconciliation commit when an earlier attempt remained unresolved; R may include C when evidence becomes conclusive, but its commit chronology is not the F/B event-order proof.

This is a required logical property, not a prescribed implementation. A design must demonstrate how the authority retains serialization across the actual transport boundary and crash/recovery paths. Merely placing a database transaction around an application send call is insufficient.

The authority must also commit F immediately and independently when withdrawal is requested. It must not hold F hostage to an unresolved B or R.

### 5.4 Open protocol question

The exact representation of the relation between F and B, especially when B is proven only after R or after a process restart, remains an ADR-HOS-003 decision. This model defines the facts that must be preserved; it does not choose the event-order encoding, sequence system, clock model, or serialization primitive.

## 6. Transition rules and guards

The rules below define required semantics. They are not implementation instructions for a specific technology.

### T-01 — Create attempt

Preconditions:
- a request is in an allowed product flow;
- the attempt receives an immutable `attempt_id`;
- the attempt is bound to the applicable scope, purpose, operation, and opaque run reference.

Effects:
- initialize boundary acceptance to `NOT_ATTEMPTED`;
- initialize relation to `NOT_APPLICABLE`;
- initialize reconciliation to `NOT_REQUIRED`;
- do not treat attempt creation as authorization or egress.

### T-02 — Initial eligibility check

Preconditions:
- permission authority is available;
- scope and purpose resolve unambiguously;
- no effective fence denies the requested protected processing.

Effects:
- issue only a provisional, scope/epoch-bound eligibility decision;
- bind the token to the original run and attempt;
- permit processing only under the current policy.

If the authority is unavailable, scope is ambiguous, or the permission state is unknown, fail closed before protected source reads/processing. Do not mint a token from cached or guessed authority state unless a separately approved consistency contract explicitly permits it.

### T-03 — Processing and queueing

Processing and queue insertion do not grant a durable right to hand off. The result remains cancellable/suppressible while it is under application/server control.

A fence committed during processing or queueing must invalidate the provisional token. The result must not progress to a successful final handoff under that stale token.

### T-04 — Final boundary decision

Preconditions:
- the original attempt and scope are intact;
- the same logical ordering authority is available;
- the provisional token is validated against the current authoritative epoch at the final boundary;
- the authority can enforce the ordering relation against F.

Outcomes:
- if the token is stale or F already won, affirmatively reject before B and commit suppression evidence;
- if the token is current and the boundary accepts the payload, capture verifiable attempt-bound acceptance evidence;
- if the outcome or ordering cannot be established, transition to UNKNOWN and preserve the original attempt.

A prior request-start check, serialization, queue insertion, or `RELEASE_AUTHORIZED` event cannot satisfy T-04.

### T-05 — Durable terminal outcome

For a conclusive attempt, the authority must durably commit exactly one terminal outcome C for the original attempt:
- if B is verifiably accepted, preserve the factual `EGRESS_CROSSED` event; record `COMPLIANT` only when the required F/B relation and final-validation contract are satisfied, and record `CONTRACT_VIOLATION` when B is proven after F or required validation is absent/mismatched;
- `RELEASE_SUPPRESSED` is permitted only with affirmative evidence that the attempt did not cross B.

If the boundary outcome or F/B relation remains ambiguous, do not invent a terminal outcome. Preserve `EGRESS_OUTCOME_UNKNOWN` and reconcile the original attempt. C's durable commit chronology does not prove B/F event order.

### T-06 — Withdrawal fence

Preconditions:
- withdrawal request is authenticated/authorized under the governing policy;
- the authoritative permission/ordering authority can commit the fence.

Effects, as one logical permission transition:
- durably advance the permission epoch or equivalent restrictive version;
- set scope state to `FENCED`;
- deny new protected processing and final handoffs under the revoked permission;
- invalidate prior provisional tokens for future boundary decisions;
- acknowledge effective withdrawal only after the durable fence commit.

The transition does not wait for any prior attempt's C or R. If a prior attempt is unresolved, its state remains UNKNOWN/PENDING and the acknowledgement separately communicates that fact.

If the authority definitively cannot commit F, use `FENCE_UNCONFIRMED`; do not acknowledge effective withdrawal. If the commit result is ambiguous (for example, the response is lost after the request may have committed), use `FENCE_COMMIT_UNKNOWN`, query the same withdrawal request identity, and do not acknowledge effective withdrawal until durable F is confirmed. Protected processing and handoffs remain fail-closed in both states.

### T-07 — Same-attempt recovery

Preconditions:
- an original attempt is UNKNOWN/PENDING;
- the recovery authority and evidence source are authorized under an approved governance contract.

Effects:
- query/reconcile the original attempt under the same logical ordering authority;
- validate authenticity, attempt binding, scope, epoch, boundary semantics, and replay identity;
- preserve separate evidence for B's event order, C's terminal-outcome commit, and R's recovery/reconciliation chronology;
- resolve only when evidence is sufficient; if B is proven after F, record factual EGRESS_CROSSED with CONTRACT_VIOLATION rather than suppression or a compliant-success disposition;
- otherwise retain UNKNOWN and mark PENDING or UNRESOLVABLE.

Recovery must never create a replacement attempt to clear an unresolved outcome. It must never reopen a fenced permission.

### T-08 — Evidence conflict

If receipts, observers, authority records, or reconciliation results conflict:
- preserve all original evidence and integrity metadata;
- set an explicit evidence-conflict condition;
- do not use last-write-wins, latest timestamp, callback arrival, or operator guess;
- block subsequent protected handoffs for the affected scope;
- escalate to the formally assigned recovery/security authority.

That authority is currently unassigned; no operator is implicitly empowered by this specification.

## 7. Safety invariants

The following invariants are mandatory acceptance properties for any future implementation.

| ID | Invariant | Formal intent |
|---|---|---|
| INV-01 | Monotonic fence | Once scope is FENCED at epoch e, no older permission epoch becomes effective again |
| INV-02 | No post-fence handoff | No protected B may occur after F under the revoked permission |
| INV-03 | Final validation | Every protected B is preceded by a final authority validation for the same attempt, scope, purpose, and current epoch |
| INV-04 | Authorization is not egress | RELEASE_AUTHORIZED, serialization, queueing, or local submission never imply B |
| INV-05 | Evidence-backed crossing | EGRESS_CROSSED requires verifiable, non-reusable, exact-attempt boundary acceptance evidence |
| INV-06 | No false suppression | RELEASE_SUPPRESSED requires affirmative non-acceptance evidence; missing evidence is UNKNOWN |
| INV-07 | Unknown preservation | If acceptance or F/B order is unresolved, preserve EGRESS_OUTCOME_UNKNOWN |
| INV-08 | Withdrawal independence | R/PENDING/UNRESOLVABLE cannot delay F or effective-withdrawal acknowledgement after F is durable |
| INV-09 | Same-attempt recovery | Recovery preserves original attempt identity and never substitutes a new identity |
| INV-10 | Single terminal outcome | At most one committed terminal outcome per original attempt; duplicate/replayed evidence is idempotent |
| INV-11 | Separate order and commit chronology | Neither C nor R commit sequence proves B/F event order unless an approved protocol establishes that mapping |
| INV-12 | Scope isolation | A fence or UNKNOWN condition applies to its defined permission scope; no unsupported global ordering is inferred |
| INV-13 | Fail closed on authority loss | Missing/ambiguous authority, scope, epoch, or final-boundary validation denies protected processing/handoff |
| INV-14 | No recall claim | A proven prior B cannot be described as recalled by a later F |
| INV-15 | Privacy-minimal evidence | Evidence contains opaque purpose-bound references and required proof metadata, not source content/direct identifiers |

### 7.1 Temporal properties (abstract)

These expressions state intended properties in a temporal-logic style. They are not executable model-checker input and do not assert that a model checker has been run.

- **Fence persistence:** `FENCED(scope) => always FENCED(scope)` unless a distinct, authorized new grant creates a new permission epoch under the governing policy.
- **No stale release:** `FENCE_COMMITTED(scope, e+1) => no later compliant B may use epoch e`; an observed violating B remains a factual egress event and raises CONTRACT_VIOLATION.
- **Immediate withdrawal independence:** `FENCE_COMMITTED => WITHDRAWAL_ACK does not depend on C or R`.
- **Unknown non-promotion:** `UNKNOWN => not EGRESS_CROSSED and not RELEASE_SUPPRESSED` until sufficient evidence resolves the original attempt.
- **No replacement:** `UNKNOWN(attempt_id) => no new attempt may supersede it for the same unresolved protected operation/scope`.
- **Idempotent recovery:** repeated reconciliation of the same evidence for the same attempt cannot create a second terminal event.

Liveness is conditional. If the authority is unavailable or a transport cannot provide the required evidence, the model prioritizes safety and may withhold protected release indefinitely. No availability guarantee or timeout is invented here.

## 8. Failure model and required response

| Failure / race | Permission state | Boundary outcome/order | Required system response | Forbidden response |
|---|---|---|---|---|
| Withdrawal before processing starts | FENCED | NOT_ATTEMPTED / N/A | Deny before protected reads/processing | Use stale cached grant |
| Withdrawal during processing | FENCED | No B yet | Cancel/invalidate result; deny final handoff | Return result as eligible |
| Withdrawal while queued | FENCED | NOT_ACCEPTED_CONFIRMED only if boundary evidence proves it | Suppress queue item and capture negative boundary evidence | Treat queue deletion as proof without boundary evidence |
| Final check sees stale epoch | FENCED | NOT_ACCEPTED_CONFIRMED if rejection before B is proven | Reject final handoff | Revalidate only at request start |
| B proven before F; receipt arrives later | FENCED after B | ACCEPTED / BEFORE_FENCE | Record actual order; reconcile R later; withdrawal remains effective | Sort by receipt arrival or R sequence |
| F commits while B outcome is in flight | FENCED | UNKNOWN / UNRESOLVED until evidence proves relation | Acknowledge withdrawal; block subsequent protected handoffs; reconcile same attempt | Delay F or guess outcome |
| Crash before boundary acceptance, no terminal commit | Depends on F | UNKNOWN until affirmative non-acceptance evidence | Recover same attempt | Infer suppression from missing commit |
| Crash after boundary acceptance, before terminal commit | Depends on F | UNKNOWN until receipt/order recovered | Query durable evidence for same attempt | Infer success from send call |
| Receipt query unavailable | Depends on F | UNKNOWN | Preserve PENDING/UNRESOLVABLE; fail closed | Treat timeout as no egress |
| Duplicate/replayed receipt | Depends on F | Existing outcome only | Idempotent validation against original attempt | Duplicate terminal event or receipt reuse |
| Receipt belongs to another attempt/scope/epoch | Any | EVIDENCE_CONFLICT | Reject evidence; preserve conflict; escalate | Rebind receipt |
| Ordering authority unavailable before final check | No new fence may be claimed unless separately committed | No B permitted | Deny protected handoff; withdrawal confirmation only if F was durably committed | Proceed using provisional token |
| Ordering authority unavailable during withdrawal | FENCE_COMMIT_UNKNOWN while commit result is ambiguous; FENCE_UNCONFIRMED only with definitive non-commit proof | Prior attempt remains independently unresolved | Report withdrawal not confirmed; keep protected path fail-closed; query the same withdrawal request identity | Tell user withdrawal is effective |
| Cancellation fails | FENCED if F committed | UNKNOWN if boundary result uncertain | Maintain fence; retain attempt unknown; block future handoffs | Assume cancellation succeeded |
| Evidence proves B after F | FENCED | ACCEPTED / AFTER_FENCE | Treat as security/contract violation; preserve evidence; incident escalation | Normalize as ordinary EGRESS_CROSSED |
| Recovery permanently inconclusive | FENCED or current scope state | UNKNOWN / UNRESOLVABLE | Preserve uncertainty; keep protected handoffs blocked as required; escalate | Reopen permission or clear state administratively without evidence |

## 9. Recovery and reconciliation algorithm — abstract contract

This sequence defines required logic, not a runnable algorithm or chosen implementation.

1. Load the immutable original attempt and its scope/run/epoch references.
2. Verify caller/authority permission to perform recovery.
3. Retrieve durable receipt or equivalent evidence using the original attempt identity.
4. Validate evidence authenticity, attempt identity, scope, epoch, boundary definition, payload-unit identity, and replay/idempotency properties.
5. Determine boundary acceptance independently from event ordering.
6. If F exists, determine B/F relation only from the approved ordering evidence.
7. If acceptance is affirmatively absent and the evidence proves rejection before B, commit `RELEASE_SUPPRESSED`.
8. If acceptance is proven, preserve the factual `EGRESS_CROSSED` event. Record `COMPLIANT` only when the required B/F relation and final-validation contract are satisfied; if B is proven after F, record `CONTRACT_VIOLATION` and raise the incident. Keep the B/F event-order proof separate from C/R commit chronology.
9. If acceptance is known but B/F relation remains unresolved, retain `EGRESS_OUTCOME_UNKNOWN`.
10. If acceptance itself remains unresolved, retain `EGRESS_OUTCOME_UNKNOWN`.
11. If evidence conflicts, preserve `EVIDENCE_CONFLICT` and escalate.
12. If evidence cannot be obtained or remains insufficient, retain `PENDING` or `UNRESOLVABLE` according to an approved recovery policy.
13. Never delay an already committed F while steps 1–12 run.
14. Never create a new release identity to replace the unresolved attempt.
15. Never reopen a permission scope merely because recovery completed.

The exact retry policy, timeout, evidence retention, escalation deadline, and terminal treatment of UNRESOLVABLE require authorized decisions; none is selected here.

## 10. Evidence contract per transition

| Transition / claim | Minimum evidence needed | Insufficient evidence |
|---|---|---|
| Initial eligibility | Authoritative scope/purpose/epoch decision; opaque token reference | Cached permission snapshot without approved consistency guarantee |
| Fence committed | Durable authoritative fence result, epoch/version change, authority identity/reference | UI click, request receipt, local cache update |
| Final denial / suppression | Final authority decision plus boundary-level affirmative non-acceptance evidence | Queue removal, cancellation request, missing callback |
| Boundary accepted | Verifiable receipt for exact attempt and defined payload unit/boundary | Send invocation, local return, generic HTTP/broker success |
| B before F | Independently verifiable event-order relation under approved protocol | Wall-clock timestamp, callback arrival, C/R commit sequence |
| Same-attempt recovery | Durable/queryable evidence bound to original attempt/scope/epoch | In-memory callback or new attempt identity |
| Withdrawal acknowledged | Proof that F is durable | Pending request or unavailable authority |
| Reconciliation resolved | Validated receipt/order evidence plus durable terminal commit | Log line or best-effort audit write |

All evidence must follow HOS-009/C-17 privacy and retention rules. Do not store source text, direct personal identifiers, free-text reasons, or unnecessary sensitive metadata.

## 11. EWG mapping — planned verification only

This table maps existing HOS-010 §13.8 cases A–M to the abstract model. It does not report test execution or results.

| HOS-010 case | Model transitions / invariants | Required negative assertion |
|---|---|---|
| A — initial eligibility then withdrawal | T-02, T-06; INV-01/03 | Provisional token cannot pass final validation after F |
| B — queued response then withdrawal | T-03, T-06; INV-02/04 | No protected B after F |
| C — transport first, receipt later | T-04/T-05/T-06; INV-11/14 | R chronology must not overwrite proven B-before-F relation |
| D — delayed queue resumed after withdrawal | T-03/T-04/T-06; INV-02/03 | Stale token is rejected at final boundary |
| E — repeated race | T-04/T-05/T-06; INV-07/10/11 | No duplicate terminal outcome or fabricated total order |
| F — buffering/cancellation/authority faults | T-03/T-04/T-06; INV-02/07/13 | No release when current final authority cannot be established |
| G — authorization/queue without acceptance | T-04/T-05; INV-04/05 | No EGRESS_CROSSED without boundary receipt |
| H — crash after acceptance before commit | T-05/T-07; INV-07/09/11 | No success inferred from missing terminal commit |
| I — crash before acceptance before commit | T-05/T-07; INV-06/07 | No suppression without affirmative non-acceptance evidence |
| J — duplicate/delayed/reordered receipt | T-07/T-08; INV-09/10 | No duplicate terminal event or cross-attempt receipt reuse |
| K — retry while prior attempt unresolved | T-07; INV-07/09 | No replacement attempt identity |
| L — withdrawal during UNKNOWN | T-06/T-07; INV-08 | F and acknowledgement do not wait for reconciliation |
| M — timeout/outage/missing receipt | T-06/T-07/T-08; INV-06/07/08/13 | UNKNOWN never becomes SUPPRESSED merely due to timeout/outage |
| EWG-17c — ambiguous fence commit response (proposed fixture extension) | T-06; INV-01/08/13 | No effective-withdrawal acknowledgement until same-request query proves durable F |

All EWG cases and subcases remain NOT RUN. A future executable test plan must preserve deterministic fixtures, exact pass/fail/inconclusive outcomes, boundary-level positive/negative evidence, and independent review.

## 12. Unresolved decisions and dependencies

| Decision / dependency | Why required | Current status |
|---|---|---|
| ADR-HOS-001 — platform consent-state authority vs LifeConsent relationship | Identifies authoritative permission writer and mandate | PROPOSED; unresolved |
| ADR-HOS-002 — recovery/escalation authority | Determines who can resolve UNKNOWN/conflict and when | PROPOSED; owner TBD |
| ADR-HOS-003 — event-order representation | Defines how B/F relation is recorded separately from R chronology | PROPOSED; unresolved |
| Assurance target and precise boundary | Defines what the receipt proves | No selection |
| Egress/Withdrawal Ordering Authority | Must be formally appointed and scoped | Not appointed |
| Concrete protocol family | Must implement serialization and recovery semantics | Not selected |
| Concrete adapter/provider | Must prove boundary and receipt contract | Not selected |
| Recovery deadlines/retention/escalation | Needed for operational completeness | Not specified/approved |
| Independent specialist reviewers | Required to challenge model and evidence | Not appointed |
| Executable formal model and model checking | Needed to verify state-space properties after protocol assumptions are chosen | Not created or run |

## 13. Acceptance criteria for this specification refinement

This document may be considered technically complete as a *proposed abstract model* only when a reviewer confirms:

- [ ] The permission, boundary-outcome/order, and reconciliation dimensions remain separate.
- [ ] Every terminal outcome has explicit evidence preconditions.
- [ ] F is independent of R; withdrawal cannot wait for prior-attempt reconciliation.
- [ ] The model covers all HOS-004 §10.3 cases (a)–(m) / HOS-010 A–M.
- [ ] The model preserves same-attempt recovery and prohibits replacement attempts while unresolved.
- [ ] Every failure mode has a safe response and no unsupported success/suppression inference.
- [ ] The model distinguishes B/F event order from R commit chronology.
- [ ] No implementation primitive, provider, timeout, retention period, or owner has been invented.
- [ ] Security, distributed-systems, transport/integration, privacy, and operations specialists have independently reviewed the model.
- [ ] HOS-004, HOS-009, HOS-010, HOS-011, HOS-012, and RTM references have been reconciled through controlled change review.

This checklist is not an approval record. All boxes remain unchecked pending review/evidence.

## 14. Explicit non-effects

This refinement does not:
- amend or approve HOS-004, HOS-009, or HOS-010;
- decide ADR-HOS-001/002/003;
- appoint a consent-state, LifeConsent, ordering, recovery, adapter, or operational authority;
- select a protocol, adapter, provider, database, transaction, lock, lease, broker, event store, cryptographic scheme, or clock model;
- assign numeric timeout, retry, retention, or escalation thresholds;
- constitute executable TLA+/PlusCal or a model-checker result;
- create or run unit, integration, contract, fault-injection, concurrency, CI, runtime, or production tests;
- authorize implementation, migration, deployment, or release.

## 15. Change control

Any change to state definitions, transition guards, safety invariants, failure behavior, or evidence acceptance criteria is a material contract refinement and must be reviewed under the applicable HOS-012 process. HOS-012 remains subject to its existing approval and emergency-policy gaps; this document does not make it effective.

---

**End of proposed abstract state-machine and failure-model refinement.**
