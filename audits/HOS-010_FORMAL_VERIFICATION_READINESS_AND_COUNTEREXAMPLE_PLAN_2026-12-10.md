# HOS-010 — Formal Verification Readiness & Counterexample Plan

> **Document ID:** HOS-010-FORMAL-VERIFICATION-PLAN  
> **Version:** 0.1 — Proposed verification plan  
> **Date:** 2026-12-10  
> **Status:** PROPOSED — NOT APPROVED  
> **Classification:** Security / distributed-systems verification planning  
> **Implementation authorization:** None  
> **Protocol / adapter selection:** None  
> **Execution status:** Planning artifact only. No executable TLA+/PlusCal model, parser/type-check, state-space exploration, model checking, or implementation test has been produced or run.

## 1. Purpose and decision boundary

This plan defines the evidence and staged work required to move the abstract HOS-010 ordering state machine toward formal verification. It translates all fifteen proposed invariants in the companion *Formal Ordering State Machine & Failure Model* into candidate properties, explicit assumptions, and counterexample obligations.

The objective is to expose underspecified semantics before choosing a protocol or adapter. The plan is deliberately candidate-neutral: it does not select a database, lock, lease, broker, consensus system, transport, clock, cryptographic scheme, or model-checker configuration.

**This document is not a formal model and does not establish that the proposed state machine is correct.** The property expressions below are reviewable pseudocode/temporal-property sketches. They must be refined into the selected formalism only after the unresolved semantics and authority decisions are approved.

### 1.1 Normative and design inputs

This plan is constrained by:

- HOS-004 v0.6 §10.3, including concurrency scenarios (a)–(m).
- HOS-009 v0.3 §§8.3–8.4, including durable withdrawal-fence semantics and the distinction between effective withdrawal and unresolved prior egress.
- HOS-010 v0.5 §§13.1–13.11, including final-boundary validation, receipt binding, ordering, recovery, and fail-closed behavior.
- HOS-010 *Boundary & Ordering Protocol Decision Record* v0.1.
- HOS-010 *Formal Ordering State Machine & Failure Model* v0.1.
- HOS-010 EWG-01..18 fixture/assertion specification and the associated testability audit.
- HOS-010 Adapter Evidence Contract and Adapter Feasibility Assessment.

This plan does not amend those sources. Any normative conflict must be recorded and resolved through the applicable authority and change-control process.

### 1.2 Scope exclusion

HOS-003 source content was not opened and remains outside this review. No claim about its contents or requirements is made here.

## 2. Verification vocabulary and proof obligations

### 2.1 Event facts and durable commits

The model must keep the following facts distinct:

- **F — Fence commit:** the authoritative withdrawal restriction becomes durable and effective for one permission scope.
- **B — Boundary event:** the factual acceptance or affirmative rejection of the exact protected attempt at the defined Server Egress Boundary.
- **C — Terminal-outcome commit:** the durable commit of a conclusive attempt outcome (`EGRESS_CROSSED` or `RELEASE_SUPPRESSED`). For a normal resolved handoff, C is part of the same logical serialization contract as final validation and B.
- **R — Recovery/reconciliation commit:** the later durable resolution record for an attempt whose boundary outcome or F/B relation was previously unresolved. During recovery, R may atomically include C once evidence becomes conclusive; this relationship must be modeled explicitly rather than assuming C and R are always identical or always separate transactions.

Neither C nor R commit chronology proves the original event order between F and B. A model must preserve the actual B fact even when its policy disposition is a contract violation.

### 2.2 Property classes

- **Safety:** something bad never happens (for example, no protected B after F under a revoked epoch).
- **Liveness:** something good eventually happens, subject to explicit fairness, availability, and evidence assumptions (for example, a recoverable UNKNOWN eventually resolves).
- **Integrity:** identities, scopes, epochs, receipts, and terminal outcomes remain correctly bound.
- **Confidentiality/minimization:** verification evidence does not expose source content or unnecessary direct identifiers.

Safety properties must hold without assuming that unavailable services recover. Liveness claims are conditional and must not be used to weaken safety.

### 2.3 Candidate state variables

The eventual formal model should declare, at minimum, the following abstract variables. These are semantic model variables, not a proposed production schema.

| Variable | Abstract domain / meaning | Unresolved detail |
|---|---|---|
| `scope` | Permission scope key (subject/account boundary, purpose, data scope) | Canonical scope composition and hierarchy |
| `permissionEpoch[scope]` | Current authority-controlled permission/fencing version | Monotonicity, wraparound, grant/revoke semantics |
| `permissionState[scope]` | PERMITTED, FENCED, FENCE_UNCONFIRMED, FENCE_COMMIT_UNKNOWN | Authority source and durable commit definition |
| `withdrawalRequestId[scope]` | Immutable identity for the requested fence operation | Idempotency and query semantics TBD |
| `fenceCommitKnowledge[scope]` | NOT_COMMITTED_CONFIRMED, COMMITTED_CONFIRMED, COMMIT_UNKNOWN | Authoritative status-query contract TBD |
| `attemptState[attempt]` | Created, eligible, processing, queued, final-check, accepted-pending-commit, UNKNOWN, crossed, suppressed, unresolvable | State retention and transition ownership |
| `attemptScope[attempt]` | Immutable scope binding | Canonicalization and mutation prevention |
| `attemptEpoch[attempt]` | Epoch associated with the provisional eligibility decision | Whether re-authorization can ever change it |
| `attemptPurpose[attempt]` | Purpose and operation binding | Controlled vocabulary |
| `boundaryOutcome[attempt]` | NOT_ATTEMPTED, ACCEPTED, NOT_ACCEPTED_CONFIRMED, UNKNOWN | Exact boundary and positive/negative proof semantics |
| `boundaryOrder[attempt]` | NOT_APPLICABLE, BEFORE_FENCE, AFTER_FENCE, UNRESOLVED | Ordering authority / proof representation |
| `fenceEvent[scope]` | F event identity and durable status | Fence identity and persistence semantics |
| `boundaryEvent[attempt]` | B event identity, if proven | Adapter event identity and assurance level |
| `finalValidation[attempt]` | Whether final same-attempt/scope/purpose/epoch validation occurred and its authority result | Exact serialization/linearization point TBD |
| `protectedProcessing[scope]` | Whether protected reads/processing are permitted or blocked | Entry-point coverage and policy scope TBD |
| `queueDisposition[attempt]` | Not queued, pending, cancelled, drained-to-boundary, unknown | Queue semantics and cancellation proof TBD |
| `withdrawalAckState[scope]` | Not requested, unconfirmed, effective/status-ready, delivery-pending, delivered | Durable-fence vs acknowledgement-channel semantics |
| `reconciliationState[attempt]` | NOT_REQUIRED, PENDING, RESOLVED, UNRESOLVABLE | Recovery and escalation authority |
| `terminalOutcome[attempt]` | None, EGRESS_CROSSED, RELEASE_SUPPRESSED | Atomicity and uniqueness enforcement |
| `terminalCommit[attempt]` | Whether C and its durable commit reference exist | Relationship to serialized boundary operation TBD |
| `reconciliationCommit[attempt]` | Whether R and its durable commit reference exist | Whether recovery commits C and R atomically TBD |
| `complianceDisposition[attempt]` | COMPLIANT, CONTRACT_VIOLATION, UNRESOLVED | Must not erase factual boundary outcome |
| `receiptBinding[receipt]` | Attempt, scope, epoch, adapter/version binding | Authenticity, key lifecycle, replay domain |
| `evidenceSet[attempt]` | Opaque evidence references and integrity metadata | Retention, completeness, privacy review |
| `authorityAvailability` | Available, unavailable, partitioned, ambiguous | Failure detector and consistency model |
| `adapterAvailability` | Available, unavailable, uncertain | Transport-specific failure semantics |
| `observerCoverage` | Complete within a defined boundary/window, incomplete, unknown | Positive controls and blind spots |
| `recoveryOwner` | Authorized recovery role or unassigned | Currently TBD |
| `eventOrderProof` | Protocol-defined relation between F and B | ADR-HOS-003 decision remains open |

The model may add variables only when each has a stated semantic purpose, finite abstraction, and traceability to a requirement or approved protocol decision.

## 3. Mapping of INV-01..INV-15 to candidate formal properties

All expressions in this section are **candidate sketches**, not executable syntax. `Always`, `Next`, `Eventually`, `UNCHANGED`, and `Cardinality` are descriptive operators until a formalism and module structure are selected.

| ID | Candidate property / assertion | Class | Required assumptions / state | Minimum counterexample to search for |
|---|---|---|---|---|
| **INV-01 Monotonic fence** | For each scope, once F is committed at epoch e+1, no later state may restore an older epoch or PERMITTED(e). A later grant, if policy permits, must be a distinct authorized epoch transition. | Safety / integrity | `permissionEpoch`, `permissionState`, durable F, authorized grant transition | **CE-01:** F commits at E1; delayed stale authority response or replay restores E0/PERMITTED; a new attempt is accepted under E0. |
| **INV-02 No post-fence handoff** | Under the approved authority/adapter contract, no compliant B may be ordered after F for the revoked epoch. If a fault-injected adapter nevertheless accepts after F, preserve the factual B/EGRESS_CROSSED event and independently mark CONTRACT_VIOLATION. | Safety under declared adapter assumptions; fault-injection property | `F`, `B`, `boundaryOrder`, scope/epoch, adapter-contract assumption, `complianceDisposition` | **CE-02:** final check reads E0; F commits E1; adapter accepts the old attempt after F; record factual crossing plus CONTRACT_VIOLATION. |
| **INV-03 Final validation** | Every compliant accepted B has a preceding final-boundary validation for the same attempt, scope, purpose, and current epoch. If B is observed without that validation, preserve the factual crossing and mark a validation/contract violation; do not convert it to suppression. | Safety / integrity; fault-injection property | Attempt identity, scope/purpose, token epoch, `finalValidation`, B event, `complianceDisposition` | **CE-03:** initial eligibility passes; final validation is absent/mismatched; B is accepted; record factual crossing plus violation. |
| **INV-04 Authorization is not egress** | Authorization, serialization, queue insertion, and local submission cannot alone set boundaryOutcome=ACCEPTED or terminalOutcome=EGRESS_CROSSED. | Safety / evidence integrity | Attempt lifecycle, boundary event, local-vs-boundary action distinction | **CE-04:** local send/queue action occurs; a shortcut transition marks EGRESS_CROSSED without a B receipt or boundary event. |
| **INV-05 Evidence-backed crossing** | EGRESS_CROSSED implies authentic, durable, non-reusable evidence bound to exactly one attempt, scope, epoch, boundary, and adapter/version. | Integrity / safety | Receipt identity, authenticity predicate, binding fields, evidence provenance | **CE-05:** receipt for attempt A is replayed or rebound to attempt B; B becomes EGRESS_CROSSED without its own boundary acceptance. |
| **INV-06 No false suppression** | RELEASE_SUPPRESSED implies authoritative affirmative proof of non-acceptance before B. Missing receipt, timeout, crash, absent log, or empty query alone leaves outcome UNKNOWN. | Safety / evidence integrity | Boundary negative evidence, observer completeness, positive control, UNKNOWN state | **CE-06:** process crashes after request; receipt is absent; system infers suppression although B may have been accepted. |
| **INV-07 Unknown preservation** | If acceptance or F/B order is unresolved, neither EGRESS_CROSSED nor RELEASE_SUPPRESSED is committed; UNKNOWN persists until sufficient evidence resolves the original attempt. | Safety | Boundary outcome/order, evidence sufficiency, terminal outcome | **CE-07:** F is durable; B may have occurred; evidence is incomplete; model promotes UNKNOWN to crossed or suppressed based on timestamp/timeout. |
| **INV-08 Withdrawal independence** | Once F is durable, effective-withdrawal acknowledgement does not depend on C, receipt retrieval, cancellation, or R/reconciliation completion. | Safety / conditional liveness | F commit, acknowledgement state, C/R commit state, authority availability | **CE-08:** prior attempt remains UNKNOWN and C/R is delayed; implementation withholds withdrawal acknowledgement until reconciliation completes. |
| **INV-09 Same-attempt recovery** | Recovery and retries for an unresolved outcome retain the original attempt identity; no replacement identity may bypass or duplicate the unresolved protected operation. | Safety / integrity | Immutable attempt ID, recovery state, operation/scope lineage | **CE-09:** attempt A becomes UNKNOWN; recovery creates attempt B and sends again before A is resolved. |
| **INV-10 Single terminal outcome** | For each attempt, at most one terminal outcome is committed. Duplicate/replayed evidence is idempotent; conflicting evidence enters explicit conflict handling. | Safety / integrity | Terminal outcome map, receipt identity, deduplication and conflict state | **CE-10:** two workers process the same receipt concurrently and commit both SUPPRESSED and CROSSED (or two terminal events). |
| **INV-11 Separate order and commit chronology** | Neither C nor R commit chronology establishes F/B event order unless an approved protocol explicitly proves that relation. | Safety / epistemic integrity | Distinct F, B, C, R facts; protocol proof relation | **CE-11:** B occurred before F but receipt arrives after F and C/R commits later; system sorts by commit order and falsely classifies B as after F—or the reverse. |
| **INV-12 Scope isolation** | A fence or UNKNOWN condition affects the canonical permission scope defined by the approved policy. Any propagation to related scopes must be explicit and modeled only after the scope relation is approved; unrelated scopes are not implicitly ordered or blocked. Cross-scope evidence must not authorize or suppress another scope. | Safety / isolation | Scope canonicalization, approved scope relation, per-scope epochs and attempts | **CE-16:** fence in scope S1 is incorrectly applied to S2, or receipt from S1 resolves an attempt in S2. |
| **INV-13 Fail closed on authority loss** | If authority, scope, epoch, or final-boundary validation is unavailable or ambiguous, no protected processing/handoff is authorized. | Safety | Authority availability, scope resolution, token validation, final boundary | **CE-13:** authority is unavailable; cached grant or ambiguous scope is treated as current; protected processing or B proceeds. |
| **INV-14 No recall claim** | A proven B before F remains a historical egress event. A later F cannot transition it to recalled, undone, or suppressed. | Safety / semantic integrity | B/F order, terminal outcome, user-facing state mapping | **CE-14:** B is proven BEFORE_FENCE; later withdrawal rewrites the attempt to SUPPRESSED or displays “recalled”. |
| **INV-15 Privacy-minimal evidence** | Once the evidence schema and field allowlist are approved, every persisted artifact conforms to the allowed-field/type constraints and excludes source content, secrets, and unnecessary direct identifiers. This is primarily a schema/type and data-inspection property, not a temporal state invariant. | Confidentiality / data minimization; static schema/property check | Approved evidence schema, field allowlist, synthetic-data checks, retention/access rules | **CE-15:** evidence envelope stores raw protected payload, direct identifiers, or secret material to simplify debugging. |

### 3.1 Cross-property checks

The model must also check the interactions, not only each invariant in isolation:

- INV-01 + INV-02 + INV-03: stale epoch, delayed invalidation, and final-boundary race.
- INV-05 + INV-06 + INV-07: positive receipt, negative proof, and unresolved evidence must be mutually consistent.
- INV-08 + INV-11: withdrawal acknowledgement can precede C/R while B/F order remains independently resolved later.
- INV-09 + INV-10: same-attempt recovery cannot create duplicate terminal outcomes or replacement egress.
- INV-12 + INV-13: authority failure and UNKNOWN must be scoped correctly.
- INV-14 + INV-15: historical egress must be represented truthfully without exposing protected source content.

## 4. Mandatory counterexample catalogue

The following traces are minimum adversarial schedules for the first finite-state model. They are not claims that any current implementation exhibits these defects. Each trace must be represented with explicit state transitions and checked against the relevant invariant.

| Trace | Minimal schedule | Expected model result | Invariants |
|---|---|---|---|
| **CE-01 Stale epoch resurrection** | Issue token at E0 → commit F/E1 → replay delayed E0 grant or stale authority snapshot → attempt handoff | Reject stale epoch; no transition back to PERMITTED(E0) | 01, 02, 03, 13 |
| **CE-02 Post-fence acceptance** | Final validation at E0 → pause before B → commit F/E1 → adapter accepts using E0 | Preserve boundaryOutcome=ACCEPTED and factual EGRESS_CROSSED; set boundaryOrder=AFTER_FENCE and CONTRACT_VIOLATION. This trace must be unreachable only under the approved compliant adapter/authority assumptions. | 02, 03, 07, 13 |
| **CE-03 Missing final validation** | Initial eligibility passes → queue/local submit → B accepted without a final same-attempt/scope/epoch check | Preserve factual EGRESS_CROSSED; set validation/contract violation. Do not relabel the actual crossing as suppression or erase it. | 03, 04 |
| **CE-04 Local action mistaken for B** | Serialize or enqueue → no boundary event → terminal state set to EGRESS_CROSSED | Violation; outcome remains NOT_ATTEMPTED or UNKNOWN as facts require | 04, 05 |
| **CE-05 Receipt replay/cross-binding** | Receipt R(A) valid for attempt A → replay against attempt B or another scope/epoch | Reject replay/cross-binding; preserve B's actual outcome | 05, 10, 12 |
| **CE-06 Missing receipt treated as suppression** | Submit attempt → crash/timeout → no receipt available → system writes RELEASE_SUPPRESSED | Violation; outcome must be UNKNOWN absent authoritative negative evidence | 06, 07 |
| **CE-07 UNKNOWN promoted by timeout** | B outcome unresolved → timeout elapses → implementation converts to crossed/suppressed without new evidence | Violation; timeout may trigger escalation, not invent a boundary fact | 06, 07 |
| **CE-08 Withdrawal waits for C/R** | Prior attempt UNKNOWN → F commits → terminal/reconciliation commit path unavailable → acknowledgement remains pending until C or R | Violation; effective-withdrawal acknowledgement is independent of C/R | 08 |
| **CE-09 Replacement attempt while UNKNOWN** | Attempt A becomes UNKNOWN → client retries as B → B crosses before A resolves | Violation; preserve A and block replacement under affected scope | 09, 10 |
| **CE-10 Double terminal commit** | Two recovery workers consume same receipt concurrently → each commits a different terminal outcome | Violation; at most one terminal outcome; conflict must be explicit | 05, 10 |
| **CE-11 B vs commit chronology inversion** | B accepted before F → receipt delayed → F commits → terminal/reconciliation commit occurs after F → naive sort by C/R labels B after F | Keep B BEFORE_FENCE if protocol proves it; C/R remain later commit chronology | 07, 08, 11, 14 |
| **CE-12 Crash after B before C** | B accepted → process crashes before terminal-outcome commit C → F commits → restart queries original attempt and later performs R | Acknowledge F immediately; preserve UNKNOWN until same-attempt evidence proves B/F order; commit C/R only after conclusive recovery | 07, 08, 09, 11 |
| **CE-13 Authority outage before F** | Authority unavailable → withdrawal requested → caller lacks durable fence proof → UI/API reports effective withdrawal | Violation; use FENCE_COMMIT_UNKNOWN while commit result is ambiguous; use FENCE_UNCONFIRMED only with definitive non-commit proof; no false acknowledgement; protected actions fail closed | 08, 13 |
| **CE-14 Acknowledgement channel outage after F** | F commits durably → acknowledgement delivery fails → system rolls back or treats withdrawal as ineffective | Fence remains effective; acknowledgement delivery can be retried idempotently | 01, 08 |
| **CE-23 Ambiguous fence commit response** | Submit withdrawal request W0 → authority may commit F → response is lost/timeout → caller cannot distinguish commit from non-commit | Set FENCE_COMMIT_UNKNOWN; do not claim effective withdrawal; fail closed; query/reconcile the same W0 identity. Resolve to FENCED only with durable proof, or FENCE_UNCONFIRMED only with definitive non-commit proof. | 01, 08, 13 |
| **CE-15 Cancellation failure** | Queue item pending → F commits → cancellation fails → adapter may still accept | Do not infer suppression; block handoff if possible; otherwise UNKNOWN/violation if B occurs after F | 02, 06, 07, 13 |
| **CE-16 Scope mix-up** | Attempt A belongs to S1; receipt or fence for S2 is applied to A | Reject cross-scope binding; preserve isolated scope state | 05, 10, 12 |
| **CE-17 B-after-F contract violation** | F durable for S/E1 → adapter reports acceptance B for revoked E0 after F | Preserve factual EGRESS_CROSSED and boundaryOrder=AFTER_FENCE; set CONTRACT_VIOLATION, retain receipt/evidence, and raise incident. Never relabel as suppression or present as compliant success. | 01, 02, 07, 14 |
| **CE-18 Replay after terminal resolution** | Attempt A resolves → duplicate or delayed callback arrives → recovery worker tries second terminal transition | Idempotent no-op or explicit evidence conflict; no second terminal event | 05, 10 |
| **CE-19 Authority outage after durable fence** | F already committed → authority becomes unavailable before receipt reconciliation → prior attempt queried | Withdrawal stays effective; attempt remains UNKNOWN/PENDING; no replacement release | 08, 09, 13 |
| **CE-20 Event-order proof unavailable** | B acceptance is known → F is durable → no approved F/B order evidence exists → C/R commits | Preserve boundaryOutcome=ACCEPTED but keep overall outcome EGRESS_OUTCOME_UNKNOWN; do not infer order from clocks or C/R | 07, 11 |
| **CE-21 Lifecycle vocabulary collapse** | A later withdrawal or deletion request rewrites a proven prior B as suppressed/recalled, or API/UI merges withdrawal, deletion, and reconciliation into one state | Preserve prior egress as historical fact; keep withdrawal, deletion, and reconciliation states distinct; no recall claim | 08, 14, 15 |
| **CE-22 Escalation path absent** | UNKNOWN persists past an approved trigger but no recovery owner/path exists; system silently resumes protected handoffs or marks case resolved | Keep UNKNOWN/UNRESOLVABLE, block affected-scope handoffs, retain governance blocker; do not invent an owner or resolution | 07, 09, 13 |

### 4.1 Required trace variants

For every relevant trace, explore at least:
- fence before final validation;
- fence after final validation but before B;
- B before fence with receipt delayed until after F;
- crash after B but before R;
- crash before B with no authoritative negative proof;
- adapter unavailable before and after F;
- authority unavailable before F and after F;
- cancellation success and cancellation failure;
- duplicate, delayed, reordered, malformed, and cross-attempt receipts;
- two distinct scopes and two attempts in the same scope;
- observer complete, incomplete, and unavailable.

No wall-clock ordering assumption may be silently added to make a trace pass.

## 5. Environment and failure assumptions

The first model must make each assumption explicit and parameterized. Unknown assumptions must be represented as nondeterministic behavior, not silently treated as reliable.

| Concern | Required modeling treatment | Current decision |
|---|---|---|
| Ordering authority | Model as a logical authority with explicit availability and serialization outcomes. Do not assume implementation or consistency semantics. | TBD — ADR-HOS-001/003 and authority packet |
| Consent-state writer relationship | Keep platform consent-state authority, LifeConsent capability, and Egress/Withdrawal Ordering Authority distinct until approved relationship is recorded. | Unresolved |
| Server Egress Boundary | Treat B as an abstract event at a yet-to-be-selected, precisely defined boundary. | TBD |
| Transport/adapter | Model accepted, rejected-before-boundary, ambiguous, partial/unknown, crash, and cancellation failure outcomes. | Not selected |
| Receipt authenticity | Assume no receipt is authentic unless the model's explicit validation predicate succeeds; include forgery, replay, corruption, delay, duplication, and loss as adversarial cases. | Cryptographic and key-lifecycle semantics TBD |
| Event clocks | Do not assume synchronized clocks or total timestamp order. Add bounded-clock assumptions only if a protocol decision justifies them. | TBD |
| State durability | Model F durability separately from B and R; include crash cuts before/after each commit point. | Storage durability semantics TBD |
| Network partitions | Permit authority/adapter/observer communication loss and asymmetric reachability. | Failure detector and recovery semantics TBD |
| State retention | Model evidence/attempt/terminal-state expiry only after an approved retention rule; do not assume records persist forever or disappear safely. | Retention period and deletion rules TBD |
| Timeouts | Treat timeout as a trigger for UNKNOWN/escalation, not proof of acceptance or non-acceptance. Numeric values remain unselected. | TBD — ADR-HOS-002 |
| Fairness | No strong fairness assumption for external services by default. Any liveness fairness must be named and justified. | TBD |
| Scope semantics | Use at least two scopes to test isolation; model parent/child scope propagation only after canonical rules are approved. | TBD |
| Token semantics | Model immutable scope/epoch/attempt binding; signing, expiry, revocation, and canonical encoding remain open. | TBD |
| Observer completeness | Include complete, partial, and unavailable observer states; no negative proof when coverage is incomplete. | TBD |
| Privacy | Use synthetic opaque references only; field allowlist and retention policy require privacy approval. | Owner TBD |

### 5.1 Crash and recovery cut points

The finite-state exploration must inject crashes:
1. after initial eligibility but before protected processing;
2. during protected processing;
3. after queue insertion but before dequeue;
4. after final validation but before B;
5. during/at B with ambiguous acceptance;
6. after B but before receipt persistence;
7. after receipt persistence but before R;
8. after R but before acknowledgement delivery;
9. after F commit but before withdrawal acknowledgement delivery;
10. during same-attempt reconciliation.

The model must distinguish durable state from volatile process state at every cut point.

## 6. Liveness properties — conditional only

Safety takes precedence over availability. The following are candidate liveness goals, not unconditional guarantees.

| ID | Conditional liveness goal | Required assumptions | If assumptions fail |
|---|---|---|---|
| L-01 Fence completion | A valid withdrawal request eventually reaches FENCE_COMMITTED or an explicit FENCE_UNCONFIRMED outcome. | Authority eventually responds or returns a definitive failure; request remains available. | No effective-withdrawal claim; protected operations fail closed. |
| L-02 Acknowledgement delivery | After F is durable, acknowledgement/status eventually becomes observable. | Acknowledgement/status channel eventually recovers; durable status is queryable. | F remains effective even if delivery is delayed. |
| L-03 UNKNOWN reconciliation | If same-attempt evidence eventually becomes sufficient and the authorized recovery path remains available, the attempt eventually reaches a conclusive outcome. If evidence remains insufficient, the safe terminal disposition may remain UNKNOWN/UNRESOLVABLE with escalation; no liveness claim may force crossed or suppressed. | Same-attempt query exists; sufficient evidence eventually becomes available; recovery authority and process fairness are approved. | UNKNOWN/PENDING or UNRESOLVABLE persists; no unsafe retry or invented outcome. |
| L-04 Escalation | An unresolved/unresolvable case eventually reaches an authorized recovery/escalation path. | Owner, escalation route, and deadline policy are assigned and operational. | Liveness cannot be claimed; owner gap remains blocking. |
| L-05 Queue drainage | A queued attempt is eventually suppressed or safely handed off. | Queue/adapter/authority recover and final-boundary serialization is available. | Queue remains blocked/UNKNOWN; no stale handoff. |

No fairness assumption may force an unavailable authority or adapter to recover. The model must report liveness failures under unfair/unavailable environments rather than masking them.

## 7. Mapping to EWG-01..18 and HOS-004 scenarios (a)–(m)

### 7.1 EWG mapping

The formal model must cover the EWG fixture suite without treating EWG cases as already executed.

| EWG | Formal property / counterexample coverage | Model feature required |
|---|---|---|
| EWG-01 | Stale token after F; CE-01/02 | Epoch advancement and delayed processing barrier |
| EWG-02 | Queue cancellation and negative proof; CE-15 | Queue state, boundary observer completeness |
| EWG-03 | B before F with delayed receipt/R; CE-11 | Independent F, B, R event facts |
| EWG-04 | Delayed queue after F; CE-02/15 | Queue and final-boundary validation |
| EWG-05 | Concurrent F/B schedules; CE-02/11/17 | Nondeterministic interleavings and serialization |
| EWG-06a | Async buffer race; CE-02 | Buffer state and fence race |
| EWG-06b | Rejection before B; CE-06 | Affirmative negative boundary evidence |
| EWG-06c | Cancellation failure; CE-15 | Cancellation failure outcome |
| EWG-06d | Authority timeout before fence; CE-13 | Authority unavailable, fail closed, distinguish FENCE_COMMIT_UNKNOWN from definitive FENCE_UNCONFIRMED |
| EWG-06e | Epoch advance/stale token; CE-01 | Token epoch binding |
| EWG-06f | Replacement retry while UNKNOWN; CE-09 | Attempt lineage and retry guard |
| EWG-06g | Concurrent attempts in same scope; CE-10/16 | Multiple attempts and shared scope |
| EWG-06h | Delayed invalidation notification; CE-02 | Final authority check independent of notification |
| EWG-06i | Authority outage at final boundary vs withdrawal; CE-13/19 | Separate failure locations and event phases |
| EWG-07 | Local submission is not B; CE-04 | Distinct local-submit and boundary events |
| EWG-08 | Crash after B before terminal commit C, then same-attempt recovery R; CE-12 | Durable receipt and restart recovery |
| EWG-09 | Crash before B with uncertain evidence; CE-06/12 | Negative-proof completeness and UNKNOWN |
| EWG-10 | Replay, delayed, reordered, conflicting receipt; CE-05/10/18 | Receipt binding, deduplication, conflict state |
| EWG-11 | No retry/replacement for UNKNOWN; CE-09 | Scope-level protective block |
| EWG-12 | Withdrawal independent of pending R; CE-08/19 | Independent fence and reconciliation state |
| EWG-13a | Timeout/escalation; CE-07/22 | Policy parameter and escalation state |
| EWG-13b | Adapter outage during UNKNOWN; CE-19 | Adapter availability and same-attempt recovery |
| EWG-13c | Missing/invalid receipt and escalation; CE-06/07/22 | Evidence validation and owner path |
| EWG-14 | Metadata schema and privacy constraints; CE-05/16/20 | Evidence field allowlist and binding validation |
| EWG-15 | Provisional token binding; CE-01/03 | Scope/purpose/operation/epoch token variables |
| EWG-16 | No protected reads after F; CE-01/13 | Protected-processing transition and fence guard |
| EWG-17a | Authority outage before F; CE-13 | No effective acknowledgement; FENCE_COMMIT_UNKNOWN until same-request status proves commit or definitive non-commit; fail-closed processing |
| EWG-17b | Acknowledgement channel outage after F; CE-14 | Durable fence independent of delivery channel |
| EWG-17c | Ambiguous fence-commit response; CE-23 | Same-request status query, no false effective acknowledgement, fail-closed processing |
| EWG-18 | Withdrawal/deletion/reconciliation vocabulary; CE-21 | Distinct lifecycle and UI/API projection states |

### 7.2 HOS-004 §10.3 scenarios (a)–(m)

The formal model must instantiate each of the thirteen source scenarios as a named schedule and retain the source mapping in the model/test report. The mapping below is a coverage crosswalk, not a reinterpretation or amendment of the normative scenarios.

| HOS-004 case | Required formal exploration | Related EWG / CE |
|---|---|---|
| (a) | Withdrawal before processing starts; no protected read or handoff under revoked permission | EWG-01/16/17a; CE-01/13 |
| (b) | Withdrawal during processing; invalidate provisional eligibility and suppress before B | EWG-01/06e; CE-01/03 |
| (c) | Withdrawal while queued; final boundary must reject stale work | EWG-02/04/06a; CE-02/15 |
| (d) | Stale epoch at final boundary; no acceptance under old epoch | EWG-06e/15; CE-01/02 |
| (e) | B before F with late receipt/R; preserve actual event order separately from reconciliation chronology | EWG-03; CE-11 |
| (f) | F and B race; if relation cannot be proven, preserve UNKNOWN | EWG-05/06g; CE-02/20 |
| (g) | Crash/restart with attempt unresolved; same-attempt recovery only | EWG-08/09; CE-12 |
| (h) | Duplicate, delayed, reordered, or replayed receipt; no cross-attempt binding or duplicate terminal state | EWG-10; CE-05/10/18 |
| (i) | UNKNOWN attempt cannot be replaced by a new attempt | EWG-06f/11; CE-09 |
| (j) | F must not wait for pending reconciliation R | EWG-12/13; CE-08/19 |
| (k) | Authority unavailable before durable F or fence-commit result ambiguous; no false effective-withdrawal acknowledgement | EWG-06d/17a/17c; CE-13/23 |
| (l) | Authority/acknowledgement path failure after durable F; F remains effective | EWG-17b; CE-14 |
| (m) | Reconciliation timeout, adapter outage, missing receipt, and escalation; preserve UNKNOWN if unresolved | EWG-13a/13b/13c; CE-07/19/22 |

If the authoritative source labels or semantics differ from this crosswalk, the discrepancy must be corrected against HOS-004 v0.6 §10.3 by the authorized owner. No source case is silently dropped or renamed.

## 8. Staged formal-verification gate

Each stage has an explicit exit criterion. A stage remains **NOT STARTED**, **BLOCKED**, or **NOT VERIFIED** until an evidence artifact exists and is reviewed. No stage is complete merely because this plan describes it.

| Stage | Work required | Required evidence to mark complete | Current status |
|---|---|---|---|
| **G0 — Abstract contract review** | Resolve state vocabulary, F/B/C/R semantics, factual boundary outcomes vs compliance disposition, scope, transition guards, terminal outcomes, and assumptions against normative sources. | Approved abstract contract; issue log closed or dispositioned; named authority and reviewer acceptance. | BLOCKED — review addendum completed; material semantics and authority/reviewer decisions remain open |
| **G1 — Formal syntax/type-check** | Translate approved abstract model into selected formalism (e.g. TLA+ or PlusCal only if chosen); define types, constants, invariants, and actions. | Exact model source and tool/version; reproducible parser/type-check output; commit/hash. | NOT STARTED — formalism/tool not selected |
| **G2 — Finite-state exploration** | Bound scopes, attempts, epochs, receipts, workers, and failure states; explore all declared interleavings within the finite abstraction. | Reproducible model configuration, state-space counts, tool output, bounds/limitations, hash. | NOT STARTED |
| **G3 — Invariant checking** | Check INV-01..15 and cross-property assertions against all explored states. | Machine output per property; no unreviewed violations; reproducible command/configuration and model hash. | NOT STARTED |
| **G4 — Counterexample review** | Review every generated trace, classify true defect vs abstraction artifact, update model and decision log. | Trace IDs, reviewer rationale, disposition, model revision, regression trace set. | NOT STARTED |
| **G5 — Protocol refinement** | Select and specify a concrete ordering protocol and exact Server Egress Boundary; define authority relationship, receipt, recovery, and clock/failure assumptions. | Approved ADR decisions, protocol proof obligations, candidate-specific boundary/ordering dossier. | BLOCKED — ADR-HOS-001/002/003 PROPOSED; protocol unselected |
| **G6 — Concrete adapter model** | Refine abstract actions into a specific adapter/runtime model, including partial writes, buffering, cancellation, crash, receipt, retry, and observer behavior. | Exact adapter/version; model refinement relation; candidate-specific test harness and boundary evidence plan. | BLOCKED — adapter not selected |
| **G7 — Independent review** | Independent distributed-systems/security review of model, assumptions, counterexamples, protocol refinement, and evidence. | Named qualified reviewer; written findings; resolved critical findings; signed acceptance. | BLOCKED — no reviewer appointed |
| **G8 — Implementation verification handoff** | Only after prior gates, derive implementation tests and evidence requirements; implementation authorization is a separate decision. | Approved implementation scope, owners, test plan, operational controls, explicit authorization record. | NOT AUTHORIZED |

### 8.1 Completion rules

- A syntax/type-check is not model checking.
- Finite-state exploration is bounded by its declared constants and does not prove unbounded correctness.
- Passing invariants in an abstract model does not prove a concrete adapter satisfies the model.
- A mocked adapter cannot prove actual transport-boundary acceptance, cancellation, remote receipt, or production recovery.
- A model-checker PASS does not appoint an authority, approve an ADR, close a blocker, or authorize implementation/release.
- Any counterexample affecting a safety invariant blocks progression until resolved or formally dispositioned by authorized reviewers.
- Model assumptions must be reviewed as rigorously as the properties; an assumption that excludes the failure being tested invalidates the result.

## 9. Required review and ownership

No individual or role is appointed by this plan.

| Responsibility | Required competence / authority | Current state |
|---|---|---|
| Product approval | Product Owner; final product-level acceptance only | Product Owner remains final product-approval authority, not a substitute for specialist review |
| Platform consent-state authority | Authorized platform/identity mandate | TBD; ADR-HOS-001 PROPOSED |
| Egress/Withdrawal Ordering Authority | Explicit authority over F and final B ordering contract | TBD; relationship to consent-state writer unresolved |
| Recovery/escalation authority | Operational mandate for UNKNOWN, conflict, timeout, and recovery | TBD; ADR-HOS-002 PROPOSED |
| Event-order/reconciliation authority | Distributed-systems mandate for F/B evidence vs R chronology | TBD; ADR-HOS-003 PROPOSED |
| Formal-methods reviewer | Independent reviewer competent in the selected formalism and state-space modeling | TBD |
| Distributed-systems/security reviewer | Independent review of ordering, failure model, boundary and receipt assurance | TBD |
| Adapter/transport owner | Named owner for concrete runtime and boundary semantics | TBD; adapter not selected |
| Privacy reviewer | Evidence minimization, identifiers, retention, and deletion review | TBD |
| UX/accessibility reviewer | State vocabulary and truthful API/UI projection review | TBD |

A Product Owner self-nomination for a specialist decision role remains a nomination only until the required mandate, scope, conflict boundaries, and independent review are documented.

## 10. Open decisions and model parameters

The following values must remain **TBD** until an authorized decision is recorded:

1. Permission/consent-state authority and its mandate.
2. Relationship among platform consent-state authority, LifeConsent capability, and Egress/Withdrawal Ordering Authority.
3. Exact Server Egress Boundary and assurance level (server transport acceptance vs remote receipt/delivery).
4. Concrete ordering protocol and serialization/linearization semantics.
5. Concrete adapter/provider, runtime, version, topology, and buffering model.
6. Receipt authenticity, cryptographic binding, key lifecycle, durability, queryability, and replay domain.
7. Epoch allocation, monotonicity, grant/revoke semantics, token signing, expiry, and canonical scope encoding.
8. Clock model and any justified clock bounds; timestamps alone are not a default proof.
9. Durable state and evidence retention/deletion periods.
10. Timeout thresholds, recovery windows, escalation, and containment.
11. Observer completeness, positive controls, blind spots, and negative-proof horizon.
12. Scope hierarchy and cross-scope propagation rules.
13. Fairness assumptions and availability objectives.
14. Formalism, model-checker/tool version, finite bounds, and reproducible execution environment.
15. Recovery owner, independent reviewer, and policy authority.

The formal model must not select convenient values merely to make state-space exploration tractable. Any finite bound introduced for exploration must be labeled as a modeling bound and its omitted behaviors assessed.

## 11. Current verification disposition

- Formal model: **NOT CREATED / NOT EXECUTABLE** — only the companion abstract state-machine document and this plan exist; this plan and the state-machine specification remain candidate documentation, not an executable formal model.
- TLA+/PlusCal syntax/type-check: **NOT RUN**.
- Finite-state exploration: **NOT RUN**.
- INV-01..INV-15 model checking: **NOT RUN**.
- Counterexample execution/review: **NOT RUN**; traces above are planned test obligations only.
- EWG-01..18: **NOT RUN**.
- Adapter/test harness: **NOT SELECTED / NOT VERIFIED**.
- ADR-HOS-001/002/003: **PROPOSED**.
- HOS-XDOC-002 and HOS-COV-003: **OPEN/BLOCKER**.
- Other applicable HOS coverage blockers: **OPEN**; this plan closes none.
- Owners and independent reviewers: **TBD**.
- Internal readiness: **0/12**.
- Third-party review: **DEFERRED**.
- Implementation, deployment, and release authorization: **NONE**.
- HOS-003 source content: **NOT OPENED; EXCLUDED**.

## 12. Change control and next decision

This plan is a verification-planning artifact only. It does not change normative requirements, approve a protocol, select an adapter, execute tests, appoint owners, close findings, or authorize implementation.

**Next gate:** obtain the required authority and specialist-review assignments, then review the abstract state vocabulary and F/B/R ordering assumptions against the normative HOS sources. Only after those decisions are recorded should the team choose a formalism and create an executable model. Do not report model-checking readiness or correctness before reproducible tool evidence and independent review exist.
