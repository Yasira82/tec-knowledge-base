# TEC Life — Adapter Evidence Contract

> **Document ID:** HOS-010-ADAPTER-EVIDENCE-CONTRACT  
> **Version:** 0.1 — Proposed  
> **Date:** 2026-12-10  
> **Status:** DESIGN PROPOSAL — NOT APPROVED  
> **Scope:** TEC Life / Human OS — protected egress and withdrawal  
> **Implementation Authorization:** None  
> **Adapter Selection:** None  
> **Verification State:** Documentation proposal only; no adapter, runtime, or transport behavior verified.

## 1. Purpose

This contract defines the minimum evidence an eventual transport adapter must expose so TEC Life can distinguish:

- application-side preparation from actual transport-boundary acceptance;
- a queued or locally submitted attempt from a handoff that crossed the Server Egress Boundary;
- conclusively suppressed attempts from attempts whose outcome remains unknown;
- original transport event order from later durable reconciliation-commit order;
- replay of the same attempt from a genuinely new release attempt.

It translates HOS-004 §10.3 and HOS-010 §13 into an adapter-evidence contract for evaluating a future candidate. It does not select or approve an adapter, define a wire protocol, authorize implementation, or claim that any current integration meets these requirements.

## 2. Normative source alignment

| Source | Relevant contract |
|---|---|
| HOS-004 v0.6 §10.3 | Server Egress Boundary, immediate withdrawal fence, provisional eligibility, transport acceptance receipt, ambiguous outcome, event order |
| HOS-009 v0.3 §§8.3–8.4, 14 | Withdrawal policy, in-flight cases, authority outage, fail-closed behavior |
| HOS-010 v0.5 §§11–13, 16–17 | Idempotency, retry, cancellation, asynchronous processing, protected egress, recovery, observability, failure semantics |
| EWG-01..18 verification matrix | Required scenario coverage |
| EWG Testability Audit (2026-12-10) | Evidence gaps, observer limitations, adapter-dependent blockers |
| EWG Case Fixture & Assertion Specification (2026-12-10) | Synthetic fixture, global assertions, deterministic schedules, case assertions |

All referenced HOS documents remain drafts pending governance approval. Higher-authority platform rules prevail if a conflict exists, until the authorized owners resolve it.

HOS-003 content was not opened or reviewed for this artifact. No inference about its contents or approval state is made here.

## 3. Terms and boundary model

### 3.1 Server Egress Boundary

The Server Egress Boundary is the final server-controlled handoff at which protected response bytes are accepted by the transport subsystem and leave application-controlled buffering.

The following are not, by themselves, proof that this boundary was crossed:

- response construction or serialization;
- application authorization or release approval;
- insertion into an application-controlled queue;
- enqueue/dequeue acknowledgement before transport acceptance;
- a local send-function invocation or return value without documented boundary semantics;
- a callback reporting only local scheduling or buffering;
- generic HTTP success, broker acknowledgement, or process log without attempt-bound boundary semantics.

The selected adapter must document exactly where its acceptance event occurs, which bytes/frames/messages it covers, and which buffering stages remain under application/server control at that point.

### 3.2 Logical actors

The contract distinguishes logical responsibilities without requiring separate services:

1. **Permission / Consent Authority:** commits authoritative permission state and the withdrawal fence.
2. **Egress/Withdrawal Ordering Authority:** serializes the fence and final-handoff decision for the applicable permission scope.
3. **Application / Orchestrator:** creates and manages the release attempt but cannot self-certify transport acceptance.
4. **Transport Adapter:** performs the transport handoff and produces verifiable, attempt-bound evidence.
5. **Evidence Reconciler:** resolves the original attempt from durable adapter evidence; it cannot invent or rewrite original event order.
6. **Independent Observer:** supplies boundary-level observations or an independently validated query path for the claims under test.

The relationship between the consent-state writer and Egress/Withdrawal Ordering Authority remains unresolved under ADR-HOS-001/003. This proposal does not appoint an authority.

### 3.3 Attempt identity

Every protected handoff has one immutable logical release_attempt_id created before transport submission. It is distinct from a user request ID, analysis-run ID, queue-message ID, callback-delivery ID, or reconciliation-job ID.

A duplicate delivery or replay of evidence for the same attempt retains the original release_attempt_id. A genuinely new release attempt must not be created to bypass an unresolved prior attempt in the same protected scope.

## 4. Required adapter evidence capabilities

A candidate adapter is not eligible for protected release until its design and evidence demonstrate all applicable capabilities.

| Capability | Minimum required behavior | Insufficient substitute |
|---|---|---|
| Boundary definition | Precisely define transport acceptance and when protected bytes leave application-controlled buffering | “Send succeeded” without documented semantics |
| Attempt binding | Bind every receipt, rejection, callback, query result, and terminal disposition to one immutable release_attempt_id | Uncorrelated logs or timestamps |
| Scope binding | Bind evidence to the permission scope and epoch without exposing source content or unnecessary identifiers | Generic success receipt |
| Final fence enforcement | Revalidate the current fencing epoch at final handoff under the approved ordering authority | Request-start or pre-serialization check |
| Cancellation / suppression | Distinguish cancellation while still controllable from post-acceptance outcome | Best-effort cancellation request treated as proof |
| Durable outcome evidence | Retain a queryable, authentic outcome across process restart and recovery | In-memory callback state |
| Non-acceptance proof | Support a bounded conclusion that the attempt did not cross the boundary, including query/observer coverage and blind spots | Absence of receipt or log |
| Idempotent evidence handling | Make duplicate callbacks and receipt replays safe; reject cross-attempt evidence | Last-write-wins updates |
| Same-attempt recovery | Query and reconcile the original attempt without minting a replacement identity | Re-submit under a new identity |
| Event-order evidence | Establish boundary acceptance relative to the withdrawal fence, or preserve UNKNOWN | Reconciliation commit timestamp alone |
| Failure transparency | Distinguish unavailable, timeout, rejected, cancelled, ambiguous, and integrity-failure outcomes | One generic failure state |

A candidate may pass local contract tests while failing to prove a real transport-boundary property. Mocked adapters and in-process fakes cannot establish actual transport acceptance, cancellation, durable receipts, or production recovery.

## 5. Minimum evidence record

This is a logical evidence envelope, not a finalized JSON schema, database model, or API payload. Exact names, types, encoding, and cryptographic mechanisms remain open.

### 5.1 Required logical fields

| Field | Meaning | Constraint |
|---|---|---|
| release_attempt_id | Immutable identity of the original handoff | Required; unique in the approved identity domain |
| adapter_identity | Adapter/provider implementation identity | Required for attribution |
| adapter_version | Adapter build or contract version | Required |
| boundary_contract_version | Version of the acceptance-boundary definition | Required |
| permission_scope_ref | Opaque reference to affected permission scope | Purpose-scoped; no direct personal identifier |
| permission_epoch | Fencing epoch/version used by the attempt | Required where defined by authority contract |
| provisional_token_ref | Opaque reference/digest of provisional eligibility token | No raw secret or bearer token |
| release_payload_ref | Opaque reference to exact release manifest/attempt payload | Must not copy protected source content |
| submission_ref | Adapter-local submission identity | Required when distinct from attempt ID |
| boundary_event_ref | Adapter/observer reference to actual boundary event | Required for claimed crossed outcome |
| boundary_event_time | Time attributed to boundary event, with declared clock/source semantics | Timestamp alone is not ordering proof |
| outcome | Typed adapter outcome | ACCEPTED_AT_BOUNDARY, REJECTED_PRE_BOUNDARY, CANCELLED_PRE_BOUNDARY, or UNKNOWN |
| outcome_reason_code | Controlled, non-sensitive classification | No unrestricted source-content text |
| receipt_ref | Reference to durable receipt/evidence object | Required for verified crossed outcome |
| receipt_integrity_ref | Reference to integrity/authenticity validation | Mechanism not selected |
| query_completeness | Whether query covers original attempt and relevant acceptance window | Required for non-acceptance conclusion |
| observer_ref | Independent boundary observer/control reference | Required where claim relies on observer |
| authority_decision_ref | Reference to final-boundary authority decision | Required for protected handoff |
| reconciliation_commit_ref | Reference to later durable reconciliation | Separate from boundary event |
| observed_at | Time evidence was retrieved/observed | Not a substitute for event time |
| evidence_version | Version of logical evidence envelope | Required for schema evolution |

Fields may be omitted only where explicitly conditional and where the outcome does not rely on them. Missing evidence must not be silently normalized into success or suppression.

### 5.2 Prohibited evidence content

Unless a separately approved requirement establishes necessity and safeguards, the evidence envelope must not contain raw protected response bytes or source text, secrets or credentials, direct personal identifiers, unrestricted user-entered reasons, copied analytical content, or reusable authorization tokens that grant release rights.

Use opaque, purpose-scoped references and the minimum metadata needed to prove control behavior.

## 6. Outcome semantics

| State | Meaning | Permitted conclusion |
|---|---|---|
| PREPARED | Application created an attempt; no boundary outcome established | No egress claim |
| SUBMITTED | Adapter accepted a local submission request; boundary outcome not established | No egress claim |
| ACCEPTED_AT_BOUNDARY | Verifiable evidence establishes transport acceptance at defined boundary | EGRESS_CROSSED may be recorded, subject to ordering proof |
| REJECTED_PRE_BOUNDARY | Verifiable evidence establishes rejection before boundary acceptance | No egress for this attempt |
| CANCELLED_PRE_BOUNDARY | Verifiable evidence establishes cancellation/suppression before boundary acceptance | No egress for this attempt |
| UNKNOWN | Evidence cannot establish whether boundary acceptance occurred | Preserve EGRESS_OUTCOME_UNKNOWN |
| EVIDENCE_CONFLICT | Evidence conflicts or integrity/binding validation fails | Preserve unresolved state and escalate |

TIMEOUT, PROCESS_CRASH, ADAPTER_UNAVAILABLE, CALLBACK_MISSING, and QUERY_UNAVAILABLE are observations/failure conditions, not terminal transport outcomes. They must not automatically become REJECTED_PRE_BOUNDARY or CANCELLED_PRE_BOUNDARY.

Later evidence may resolve UNKNOWN only when authentic, attempt-bound, and sufficient under the approved contract. It must not erase the historical fact that the outcome was previously unknown to the system.

## 7. Receipt contract

### 7.1 Receipt meaning

A Transport Acceptance Receipt is evidence that the adapter/transport subsystem accepted the protected handoff at the precisely defined Server Egress Boundary.

A receipt must establish, directly or through a verifiable reference chain:

1. the original release_attempt_id;
2. adapter identity and boundary-contract version;
3. permission scope and epoch;
4. whether the boundary accepted the attempt;
5. boundary event identity and event-time basis;
6. authenticity and non-rebinding to another attempt;
7. whether the receipt is final, provisional, superseded, or invalid under documented semantics.

A receipt for local queue insertion, local socket scheduling, or request acceptance before the defined boundary is not a Transport Acceptance Receipt.

### 7.2 Attempt and scope binding

Receipt validation must reject a receipt for attempt A presented as evidence for attempt B; a receipt for another scope or epoch; an unrecognized adapter/version; invalid or integrity-failed evidence; duplicate delivery that creates a second terminal event; and conflicting receipts resolved solely by arrival order.

Cryptographic format, signature scheme, key lifecycle, canonicalization, retention, and trust roots remain undecided. They require security review and explicit authority approval before implementation.

### 7.3 Durability and query

The adapter must define how the original attempt's outcome can be queried after application/worker restart, delayed or duplicated callback delivery, temporary adapter/provider unavailability, reconciliation failure, and loss of in-memory request context.

A query must identify the attempt and state its coverage: relevant time interval, transport subsystem, regions/partitions, acceptance stages, and remaining gaps.

“Not found” is not proof of non-acceptance unless the adapter contract proves query completeness for the attempt/window and a positive control demonstrates that accepted attempts are discoverable through the same evidence path.

## 8. Cancellation and suppression contract

### 8.1 Before boundary acceptance

If the attempt remains under application/server control when the withdrawal fence commits, the adapter must support a documented cancellation/suppression path that:

- references the original release_attempt_id;
- checks the current authoritative fencing epoch at final handoff;
- prevents the stale attempt from crossing the boundary;
- returns cancellation/rejection evidence only when non-acceptance is established;
- preserves UNKNOWN if acceptance may have raced with cancellation.

Cancellation request acceptance is not cancellation completion. A cancellation API returning success is not proof unless its semantics and evidence establish that the boundary was not crossed.

### 8.2 After boundary acceptance

After boundary acceptance, cancellation must not be described as recall or erasure of bytes already handed to transport. Record verified prior egress and apply separately approved privacy, retention, and incident policies.

### 8.3 Fence priority

Withdrawal acceptance must not wait for adapter cancellation, receipt reconciliation, or recovery of an earlier attempt. The authority commits the durable fence and acknowledges effective withdrawal according to HOS-004/HOS-009. An unresolved adapter outcome remains independently UNKNOWN.

## 9. Ordering and reconciliation evidence

Three distinct facts must be recorded:

1. **Boundary event:** when transport accepted or verifiably rejected the original attempt.
2. **Withdrawal fence event:** when the authority durably committed the permission epoch/fence.
3. **Reconciliation commit:** when the system later persisted its resolved understanding of the attempt.

The reconciliation commit is not a substitute for either original event time. A later database write does not prove that the transport event happened later; an earlier database write does not prove it happened earlier.

The approved ordering authority/protocol must define how it establishes a valid relation between boundary acceptance and the withdrawal fence. If evidence cannot establish that relation, preserve UNKNOWN even if both events are eventually known to have occurred.

Required logical ordering evidence includes authority decision reference and epoch, boundary event reference and clock semantics, adapter receipt, a verifiable ordering relation or serialization result, separate reconciliation commit reference, and explicit clock uncertainty/observer blind spots.

No total order across independent clocks may be inferred from timestamps alone unless the approved protocol establishes synchronization/error bounds or provides stronger serialization proof.

## 10. Retry, replay, and idempotency

1. Receipt retrieval, callback delivery, or reconciliation retries continue to reference the original release_attempt_id.
2. Duplicate receipt/callback delivery must not create duplicate terminal events or duplicate egress.
3. A receipt must never be reusable across attempts, scopes, or epochs.
4. If the original attempt is UNKNOWN, a replacement protected handoff in the same affected scope is blocked until safe resolution under an approved policy.
5. The adapter must expose whether a submission is a replay of the same attempt or a new attempt; it must not silently convert one into the other.
6. Conflicting evidence enters an explicit conflict state and escalation path; it is not resolved by arbitrary arrival order.
7. Idempotency retention and deduplication windows must be specified by the eventual adapter owner and approved before implementation. This proposal sets no numeric duration.

## 11. Positive and negative evidence

### 11.1 Positive proof of boundary acceptance

A claim of EGRESS_CROSSED requires a valid receipt or equivalent verifiable adapter evidence, exact attempt binding, scope/epoch binding, defined boundary semantics, integrity/authenticity validation, event-order evidence when material, and independent observer or independently validated query evidence at the assurance level required by the test.

A local log line or application success response is insufficient by itself.

### 11.2 Proof of non-acceptance

A claim of REJECTED_PRE_BOUNDARY or CANCELLED_PRE_BOUNDARY requires affirmative evidence that the attempt did not cross the defined boundary. Depending on the adapter, this may require a complete attempt query, a pre-boundary terminal rejection/cancellation record, and an independently validated observer with demonstrated coverage.

The following are not sufficient negative evidence on their own: no receipt found, no callback received, no application log entry, queue item absent after cleanup, timeout, process crash, adapter/provider outage, dashboard inactivity, or cancellation request issued.

If evidence cannot exclude boundary acceptance, preserve UNKNOWN.

### 11.3 Observer assurance

Every observer used for a negative claim must document the boundary/stages observed, continuous or sampled coverage, gaps/blind intervals, event identity and attempt correlation, clock source/uncertainty, retention/query completeness, positive-control behavior, and independence from the adapter state store.

An observer sharing the same failure mode or state source as the adapter may not provide independent corroboration. Independence must be assessed, not assumed.

## 12. Recovery contract

After restart or outage, recovery must:

1. load the original release_attempt_id and last durable known state;
2. query the adapter for that exact attempt;
3. validate receipt integrity, identity, scope, epoch, and adapter version;
4. compare boundary evidence with the authoritative withdrawal-fence record;
5. establish event order only through approved ordering proof;
6. persist reconciliation as a separate event/commit;
7. retain UNKNOWN or EVIDENCE_CONFLICT if evidence is incomplete or contradictory;
8. prevent a replacement attempt while the original remains unresolved;
9. expose actual withdrawal status independently of reconciliation status;
10. retain an audit reference sufficient for independent review.

Recovery must not re-submit protected bytes to discover whether the original attempt succeeded. It must not synthesize a receipt, infer non-acceptance from missing data, or rewrite original event chronology.

## 13. Adapter failure modes and required disposition

| Failure condition | Required disposition |
|---|---|
| Adapter unavailable before final handoff | Fail closed for new protected release; withdrawal fence remains independently available through approved authority path |
| Adapter unavailable after submission, outcome unknown | Preserve UNKNOWN; query/reconcile same attempt later |
| Receipt missing | UNKNOWN unless complete authoritative non-acceptance evidence exists |
| Receipt malformed or integrity check fails | EVIDENCE_CONFLICT/invalid evidence; block new protected release and escalate |
| Callback delayed or duplicated | Query same attempt; idempotent processing; no new attempt |
| Cancellation fails before boundary result is known | UNKNOWN; do not claim suppression |
| Final authority check unavailable | Deny protected release |
| Authority unavailable before fence commit | Do not claim withdrawal effective; fail closed and escalate |
| Fence committed but acknowledgement channel unavailable | Withdrawal remains effective; acknowledgement/status retrieval is recoverable |
| Observer has a coverage gap | No negative proof across that gap; preserve UNKNOWN where relevant |
| Event-order relation cannot be established | Preserve UNKNOWN ordering; do not infer from reconciliation commit |
| Adapter cannot enforce final fence or provide required evidence | Adapter is ineligible for protected release |

## 14. Mapping to EWG verification cases

| EWG case | Adapter evidence obligation |
|---|---|
| EWG-01 | Reject stale provisional token at final boundary after epoch advance |
| EWG-02 | Prove queued attempt did not cross boundary after fence, or preserve UNKNOWN |
| EWG-03 | Prove pre-withdrawal acceptance and separate event order from reconciliation commit |
| EWG-04 | Cancel/suppress delayed queued attempt using final-boundary fence |
| EWG-05 | Provide per-attempt ordering evidence under deterministic concurrent schedules |
| EWG-06a..06i | Expose buffering, rejection, cancellation failure, authority timeout, stale epoch, unresolved retry, concurrency, delayed invalidation, and authority-outage behavior |
| EWG-07 | Distinguish local serialization/queue/submission from boundary acceptance using positive control |
| EWG-08 | Persist and query receipt for same attempt after process restart |
| EWG-09 | Prove pre-boundary crash outcome or preserve UNKNOWN |
| EWG-10 | Enforce receipt authenticity, attempt binding, replay idempotency, and conflict handling |
| EWG-11 | Prevent replacement handoff while original attempt remains UNKNOWN |
| EWG-12 | Keep immediate withdrawal independent of prior-attempt reconciliation |
| EWG-13a..13c | Support same-attempt recovery, adapter outage, missing/invalid receipt, and named escalation |
| EWG-14 | Validate minimal metadata and reject prohibited sensitive content |
| EWG-15 | Enforce exact token scope/epoch at final boundary; cryptographic choice remains open |
| EWG-16 | Supply evidence for final fence checks and protected-read/processing observer coverage |
| EWG-17a..17b | Distinguish authority outage before durable fence from acknowledgement outage after fence |
| EWG-18 | Preserve distinct withdrawal, deletion, and reconciliation states in adapter/API mapping |

This mapping does not change the EWG test plan or test status. All EWG cases remain NOT RUN until a selected adapter, approved authority contract, executable harness, owners, and evidence reviewers exist.

## 15. Open decisions and ownership

| Decision | Required authority/reviewer | Current state |
|---|---|---|
| Exact Server Egress Boundary for chosen transport | Adapter/transport owner and independent distributed-systems reviewer | TBD |
| Candidate adapter/provider and feasibility | Technical owner plus security/architecture review | Not selected |
| Consent-state authority and mandate | Platform/Identity and Life domain authorities | Unresolved; ADR-HOS-001 PROPOSED |
| Egress/Withdrawal Ordering Authority and relationship to consent writer | Authorized platform/domain owners | Unresolved; ADR-HOS-003 PROPOSED |
| Recovery/escalation owner and timeout policy | Named operational owner and policy authority | TBD; ADR-HOS-002 PROPOSED |
| Receipt authenticity, cryptography, key lifecycle | Security reviewer and authorized platform owner | TBD |
| Receipt durability, query coverage, retention | Adapter owner and privacy/data-governance owner | TBD |
| Event-order representation and clock assurance | Independent distributed-systems reviewer | TBD |
| Negative observer assurance and positive-control design | Independent test/observability reviewer | TBD |
| Privacy, audit, and metadata-minimization acceptance | Privacy/governance owner | TBD |

The Product Owner's governance role does not substitute for specialist review of transport, distributed ordering, security, or privacy. No reviewer is appointed by this proposal.

## 16. Acceptance gates for a future adapter

A future candidate may be considered for protected-release eligibility only after all applicable gates are satisfied:

- **G1 — Boundary semantics:** exact acceptance boundary documented and independently reviewed.
- **G2 — Attempt binding:** receipt/query/callback/recovery bound to immutable original attempt and scope/epoch.
- **G3 — Final fence:** final-boundary authority revalidation and fail-closed behavior demonstrated.
- **G4 — Cancellation:** pre-boundary cancellation/suppression semantics demonstrated without equating request acceptance to completion.
- **G5 — Positive evidence:** boundary acceptance receipt authenticity, durability, and query behavior demonstrated.
- **G6 — Negative evidence:** non-acceptance proof and observer coverage demonstrated with positive controls.
- **G7 — Ordering:** actual event order distinguished from later reconciliation commit; unresolved order remains UNKNOWN.
- **G8 — Recovery:** process/adapter restart resolves the same attempt without re-submission or replacement identity.
- **G9 — Idempotency:** duplicate/reordered/replayed evidence cannot create duplicate effects or cross-attempt resolution.
- **G10 — Governance:** named owners, independent reviewers, privacy/security acceptance, and retention policy are recorded.

Passing a mocked contract test may support local logic verification but cannot alone satisfy G1, G4, G5, G6, or G8 for a real transport adapter.

## 17. Current disposition

- This file is a proposed evidence contract, not an approved specification.
- No adapter/provider has been selected or verified.
- No transport-boundary, cancellation, durable receipt, recovery, or observer behavior has been tested.
- EWG-01..18 remain **NOT RUN**.
- HOS-XDOC-002 and HOS-COV-003 remain **OPEN/BLOCKER**.
- ADR-HOS-001/002/003 remain **PROPOSED**.
- Owners and independent reviewers remain **TBD**.
- HOS-003 source content remains outside this review and was not opened.
- Internal readiness remains **0/12**.
- Third-party review remains **DEFERRED**.
- No implementation, deployment, or release authorization is granted.

## 18. Change control

Any change that weakens boundary semantics, permits acceptance without attempt-bound evidence, treats missing receipts as proof of suppression, conflates event order with reconciliation commit, or allows a new attempt to bypass an unresolved attempt is a material security/privacy contract change. It requires explicit owner review, independent specialist review, traceability updates, and applicable HOS-012 change-control evidence before it can be treated as an accepted requirement.
