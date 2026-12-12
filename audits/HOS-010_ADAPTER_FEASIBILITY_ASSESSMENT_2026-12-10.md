# HOS-010 Adapter Feasibility Assessment

> **Document ID:** HOS-010-ADAPTER-FEASIBILITY-ASSESSMENT  
> **Version:** 0.1 — Proposed assessment  
> **Date:** 2026-12-10  
> **Status:** DOCUMENTATION-LEVEL FEASIBILITY REVIEW — NOT AN ADAPTER SELECTION  
> **Decision:** No candidate selected; no implementation or release authorization  
> **Evidence class:** Static architecture assessment only

## 1. Executive finding

The HOS-010 adapter evidence contract is **conditionally feasible as an architectural target**, but feasibility is not established for any concrete adapter, provider, framework integration, or deployment.

The principal risk is not the ability to send data. It is the ability to prove, for one immutable release attempt, all of the following as one coherent control contract:

1. the exact Server Egress Boundary;
2. final fencing/permission-epoch validation at that boundary;
3. whether protected bytes were accepted there;
4. a durable and queryable outcome bound to the original attempt;
5. same-attempt recovery after a crash or timeout;
6. defensible evidence of non-acceptance;
7. event ordering relative to withdrawal that is distinct from later reconciliation-commit chronology.

Ordinary application callbacks, HTTP success responses, queue acknowledgements, socket-buffer signals, logs, and missing receipts do not independently establish all these properties.

**Assessment outcome:** candidate transport patterns can support parts of the contract, but each has material limitations. No pattern can be declared eligible from protocol labels or framework semantics alone. The next valid step after this assessment is to obtain candidate-specific evidence and specialist decisions—not to implement a guessed adapter.

## 2. Scope and source baseline

This assessment evaluates transport-pattern feasibility against:

- HOS-004 v0.6 §10.3 — blob `b633cec4d1d8582c07c8c96eee1075fcc11687ac`;
- HOS-009 v0.3 §§8.3–8.4 — blob `fe1f7c06df3edfdd1ba77211f211e50d199484c2`;
- HOS-010 v0.5 §§13.1–13.11 — blob `fa333f042476fa034073536f0a9e305f299a9566`;
- Egress/Withdrawal Verification Matrix — blob `8b4f6cae1c363bd01a3dc48c30ea61a6a67a75b5`;
- HOS-010 Testability Audit Addendum — blob `f60d5110486687f5ff0b14dbb8b34cd2383350d4`;
- EWG Case Fixture & Assertion Specification — blob `c1b9f221f26dc8eec1177ca90ab041fb792bdffe`;
- HOS-010 Adapter Evidence Contract v0.1 — blob `09b28a9676be3cb05e4aa0e53c6cf978f2a89e5d`.

The assessment is limited to static document and architecture reasoning. It does not inspect or benchmark a running service, SDK, adapter, broker, database, network path, deployment, or provider account.

HOS-003 source content was not fetched, opened, or reviewed. No assumption about its content is used.

## 3. Feasibility criteria

A candidate pattern is assessable only against the following non-waivable criteria.

| ID | Criterion | Feasibility question |
|---|---|---|
| F-01 | Boundary precision | Can the candidate identify the exact point at which protected bytes leave application/server-controlled buffering and are accepted by the defined transport subsystem? |
| F-02 | Final fence | Can the same logical ordering authority revalidate the current permission epoch at the final handoff, not merely at request start, serialization, or queue insertion? |
| F-03 | Attempt-bound receipt | Can the adapter produce verifiable evidence tied to the original release_attempt_id, permission scope, and epoch? |
| F-04 | Durable query | Can the original attempt's outcome be queried after process/worker restart without relying on in-memory callbacks? |
| F-05 | Positive evidence | Can a positive control prove that genuine boundary acceptance is detected? |
| F-06 | Negative evidence | Can a complete observation/query path prove non-acceptance, with documented blind spots and positive controls? |
| F-07 | Cancellation | Can pre-boundary cancellation be distinguished from cancellation requested, cancellation acknowledged, and bytes already accepted? |
| F-08 | Recovery | Can recovery resolve the same attempt without resubmitting bytes or creating a replacement identity? |
| F-09 | Ordering | Can the candidate prove the boundary event's order relative to the durable withdrawal fence, independently of later reconciliation commit time? |
| F-10 | Idempotency | Can duplicate, delayed, reordered, and replayed evidence be handled without duplicate egress or cross-attempt binding? |
| F-11 | Privacy | Can evidence remain minimal, purpose-scoped, and free of protected source content, secrets, and unnecessary direct identifiers? |
| F-12 | Operational ownership | Are the adapter owner, authority owner, recovery/escalation owner, and independent reviewers named and authorized? |

A candidate is **NOT ASSESSED** where evidence is absent. It is not permissible to convert missing evidence into a positive feasibility finding.

## 4. Transport-pattern comparison

The patterns below are abstract candidate classes, not product recommendations or selected designs.

### 4.1 Direct synchronous server response (request/response)

**Typical flow:** application prepares a response and writes it through a server-side HTTP response/transport API.

| Dimension | Preliminary assessment |
|---|---|
| Boundary precision | **Conditional.** The adapter can potentially instrument the server-side handoff, but framework callbacks may represent local buffering, stream completion, or kernel acceptance rather than remote receipt. The exact boundary must be defined and proven for the selected server/runtime. |
| Final fence | **Conditional / high risk.** The final check must be serialized with the actual response handoff. A check immediately before a write still leaves a race unless the authority contract controls the write decision and its ordering. |
| Receipt and durability | **Weak by default.** A normal HTTP response does not automatically provide a durable, queryable, attempt-bound receipt to the server after a crash. A separate receipt/recovery mechanism would be required. |
| Cancellation | **Limited.** Before handoff, server-controlled response data may be suppressible. After bytes are accepted by the transport subsystem, application-level recall cannot be assumed. Partial writes create an ambiguous state unless the boundary contract resolves them. |
| Negative proof | **Difficult.** No response log or missing callback does not prove that no bytes crossed. A complete boundary observer/query path and positive control are required. |
| Recovery | **Weak by default.** Once the process loses the response context, standard request/response behavior may not expose a durable query for the original handoff. |
| Ordering | **Unproven by default.** Application event order or database commit order does not establish actual transport acceptance order. |
| Overall | **Plausible first candidate class for a narrowly defined synchronous response path, but not eligible without a durable attempt ledger, final-fence serialization, and boundary evidence design.** |

**Important limitation:** a successful write call, a stream-finished callback, a flushed buffer, or a client-facing HTTP status must not be described as proof that the remote client received or displayed the full protected response. The contract must state whether the assurance target is server-side transport acceptance or remote receipt; those are different claims.

### 4.2 Asynchronous queue / broker handoff

**Typical flow:** application places a message in a queue or broker; a worker later consumes and forwards it.

| Dimension | Preliminary assessment |
|---|---|
| Boundary precision | **Split boundary.** Broker acceptance and downstream transport acceptance are different events. The contract must identify which one is the protected Server Egress Boundary. |
| Final fence | **High risk.** A fence check at enqueue time is insufficient if the worker may deliver after withdrawal. The worker must revalidate at the final downstream handoff under the same logical ordering authority. |
| Receipt and durability | **Potentially stronger for broker persistence, not sufficient for downstream egress.** Broker acknowledgements can prove broker-level acceptance only under that broker's documented semantics; they do not prove downstream transport acceptance. |
| Cancellation | **Conditional.** A queued message may be cancellable before consumption, but a consumed/in-flight message may race with withdrawal. Queue deletion or cancellation acknowledgement is not boundary-negative evidence by itself. |
| Negative proof | **Difficult.** Queue absence, consumer acknowledgement, or dead-letter status does not prove that downstream bytes were not accepted. |
| Recovery | **Potentially strong for message identity and redelivery**, provided the original release_attempt_id is preserved and the downstream adapter supports durable outcome queries. |
| Ordering | **High risk.** Broker partition/order guarantees, authority commit order, consumer execution, and downstream acceptance are distinct ordering domains. No cross-domain total order can be assumed. |
| Overall | **Feasible only as a multi-stage contract with explicit separate queue and final-egress events. Not a shortcut to receipt, cancellation, or ordering guarantees.** |

A broker-backed design must prevent redelivery from creating a new release identity. If the downstream outcome is ambiguous, redelivery must query/reconcile the original attempt rather than blindly resend protected bytes.

### 4.3 Streaming response (SSE, WebSocket, or equivalent)

**Typical flow:** a long-lived connection emits multiple frames/chunks over time.

| Dimension | Preliminary assessment |
|---|---|
| Boundary precision | **Complex.** The protected unit must be defined: a complete response, one frame, a chunk, or a stream segment. A connection being open is not proof that a later protected frame crossed the boundary. |
| Final fence | **High risk.** Permission can change between frames. Every protected frame/segment may need its own attempt identity or an explicitly scoped parent/child attempt model and final revalidation. |
| Receipt and durability | **Weak by default.** Connection-level state or a send callback is not a durable per-frame acceptance receipt. |
| Cancellation | **Conditional.** The server may stop future frames after a fence, but cannot recall frames already handed off. Buffered frames and partial frame writes can leave ambiguous outcomes. |
| Negative proof | **Difficult.** Closing a connection does not prove that no buffered frame crossed before closure. |
| Recovery | **Complex.** Reconnect/resume semantics can duplicate or skip frames unless sequence and attempt identities are explicit and idempotent. |
| Ordering | **High risk.** Per-connection order does not automatically establish order relative to an external withdrawal authority or a later reconciliation commit. |
| Overall | **Not suitable as an initial proof target unless the product requires streaming and the protected unit, frame identity, buffering, and replay semantics are separately specified.** |

Streaming must not inherit a single response-level success flag if individual protected chunks can cross at different times.

### 4.4 Outbound webhook / external API call

**Typical flow:** the application sends a protected request to an external endpoint and receives a response or callback.

| Dimension | Preliminary assessment |
|---|---|
| Boundary precision | **Conditional.** The client-side transport handoff to the external endpoint can be defined, but a remote HTTP acknowledgement may represent receipt by an intermediary or application-level processing, depending on the endpoint contract. |
| Final fence | **High risk.** The last permission check must be coupled to the actual outbound handoff. A check before DNS/connect/request construction may leave a race. |
| Receipt and durability | **Potentially strong only if the remote endpoint supplies a durable idempotent receipt/query contract.** A generic 2xx response is insufficient unless its semantics are explicit and bound to the attempt. |
| Cancellation | **Very limited after request handoff.** Aborting the local request does not prove the remote endpoint did not receive or process it. |
| Negative proof | **Often unavailable by default.** Timeout, connection reset, or missing callback cannot prove non-acceptance. |
| Recovery | **Conditional on remote idempotency and query-by-original-attempt support.** Without that, safe same-attempt recovery may be impossible. |
| Ordering | **High risk.** The remote endpoint's acceptance chronology may not be observable or serializable with the local withdrawal authority. |
| Overall | **Ineligible by default for protected release unless the remote service contract explicitly supports attempt-bound durable receipts, idempotency, query, and ordering evidence.** |

## 5. Cross-pattern findings

### 5.1 No protocol-level shortcut

No transport pattern automatically satisfies HOS-004/HOS-010 merely because it provides an acknowledgement, durable queue, callback, or ordered stream. Each claim must be tied to the exact boundary and semantics.

### 5.2 The critical atomicity/ordering problem

HOS-010 §13.5 requires serialization across final permission validation, transport acceptance/rejection, and durable terminal-outcome commit. HOS-004 §10.3 also states that a distributed transaction is not assumed and that the commit sequence is not automatically proof of boundary-event order.

This creates a critical feasibility question:

- If the authority commits a terminal outcome before transport acceptance, a later transport failure can make the record false.
- If the transport accepts bytes before the authority commits the terminal outcome, a crash can leave the attempt ambiguous.
- If withdrawal commits between a final check and transport acceptance, a stale handoff may cross unless the ordering mechanism controls that race.
- A later receipt may resolve what happened, but only if it proves the original boundary event and its relation to the withdrawal fence.

A conventional database transaction around an application-level send call does not, by itself, make the external transport handoff atomic with the database commit. A candidate must provide a concrete protocol and evidence for the required ordering, or the system must preserve UNKNOWN and fail closed for subsequent protected handoffs in that scope.

### 5.3 Withdrawal and transport must fail independently

The withdrawal fence must not depend on adapter availability, cancellation completion, receipt reconciliation, or recovery. If the permission authority itself cannot commit the fence, the system must not claim effective withdrawal. If the fence commits but the adapter outcome remains ambiguous, withdrawal remains effective and the prior attempt remains UNKNOWN.

### 5.4 Negative evidence is the hardest proof obligation

Most candidate patterns can emit positive events more easily than they can prove the absence of a boundary event. A negative claim requires an authoritative query/observer with a defined completeness interval, documented blind spots, and positive controls. “No receipt” is not “no egress.”

### 5.5 The target assurance must be explicit

The architecture must not conflate:
- server-side acceptance by the transport subsystem;
- receipt by a remote network peer;
- application-level acceptance by a remote service;
- delivery to a user's device;
- rendering or display to the user.

The HOS-004 boundary currently describes server-side transport acceptance. Any stronger user-delivery claim needs a separate contract and evidence source.

## 6. Feasibility disposition by requirement

| Requirement | Current static finding | What is needed to change finding |
|---|---|---|
| Exact boundary definition | **OPEN** | Candidate-specific boundary diagram, runtime semantics, buffer ownership, and independent review |
| Final fence at handoff | **OPEN / CRITICAL** | Authority/adapter protocol showing race-free ordering at the actual handoff point |
| Attempt-bound receipt | **OPEN** | Concrete receipt schema and verifiable binding to attempt, scope, epoch, and adapter version |
| Durable query after crash | **OPEN** | Demonstrated query/recovery contract for original attempt |
| Positive evidence | **OPEN** | Positive-control capture at the defined boundary |
| Negative evidence | **OPEN / CRITICAL** | Complete observer/query coverage and demonstrated negative assertion |
| Cancellation semantics | **OPEN** | Pre-boundary cancellation proof plus ambiguous/partial-write behavior |
| Same-attempt recovery | **OPEN** | Crash/restart and retry design retaining original identity |
| Event ordering vs reconciliation | **OPEN / CRITICAL** | ADR-HOS-003 decision plus evidence-backed ordering protocol |
| Idempotency and replay | **OPEN** | Duplicate/reordered receipt and request contract with conflict handling |
| Privacy-safe evidence | **DESIGNABLE, NOT VERIFIED** | Approved metadata schema, retention policy, and privacy review |
| Ownership and independent review | **BLOCKED** | Named authorized owners and independent specialist reviewers |

No item is marked PASS or verified. “Designable” means that a requirement can be specified on paper; it does not mean an implementation exists or is compliant.

## 7. Candidate evaluation protocol — before selection

A future candidate must be evaluated using the same evidence pack. No candidate may be selected by convenience, familiarity, or a successful happy-path demo alone.

### 7.1 Required candidate dossier

For each candidate, record:

1. exact product/library/runtime and version;
2. deployment topology and all application-controlled buffers;
3. boundary definition and the event that constitutes acceptance;
4. exact semantics of write/send/flush/acknowledgement/cancellation callbacks;
5. whether a receipt is durable, queryable, authentic, and attempt-bound;
6. whether negative outcome can be established and how observer completeness is proven;
7. retry, idempotency, deduplication, and replay semantics;
8. process/worker restart and partial-write recovery behavior;
9. permission authority integration point and final-fence ordering proof;
10. event-time and reconciliation-commit separation;
11. privacy/security data captured and retention/deletion behavior;
12. documented limitations, unsupported cases, and failure modes;
13. named technical owner and independent reviewer;
14. source documentation, version-specific references, and test artifacts.

### 7.2 Evidence levels

| Level | Meaning | Permitted claim |
|---|---|---|
| L0 — Unknown | No candidate-specific evidence | No feasibility claim |
| L1 — Documented | Versioned product/runtime documentation explains relevant semantics | Documented capability only |
| L2 — Designed | Candidate-specific architecture and failure-state contract reviewed | Design plausibility only |
| L3 — Locally demonstrated | Reproducible isolated tests with synthetic data and captured evidence | Local behavior demonstrated within test limits |
| L4 — Independently verified | Independent reviewer validates positive/negative boundary evidence, recovery, and ordering | Candidate may be submitted for formal approval |
| L5 — Operationally accepted | Approved owners, runbooks, monitoring, retention, incident paths, and release gates exist | Eligible for separately authorized production consideration |

A candidate cannot skip levels. L3 test success is not production readiness; L4 does not itself authorize release.

### 7.3 Mandatory stop conditions

Stop candidate evaluation and retain NOT FEASIBLE / NOT PROVEN for protected release if any of the following holds:

- final-boundary permission revalidation cannot be demonstrated;
- the boundary cannot be defined unambiguously;
- a receipt cannot be bound to the original attempt and permission epoch;
- a timeout or crash may leave acceptance ambiguous with no same-attempt query path;
- cancellation acknowledgement is mistaken for proof of non-acceptance;
- the candidate cannot prove event order and the system attempts to infer it from timestamps or commit sequence;
- negative claims depend only on missing logs, missing callbacks, or queue absence;
- a retry can produce a second protected handoff while the first is unresolved;
- withdrawal depends on adapter availability or reconciliation;
- required specialist owners/reviewers remain unassigned.

## 8. EWG coverage implications

The assessment does not change the EWG fixture/specification or test status.

| EWG group | Feasibility dependency |
|---|---|
| EWG-01, 04, 15 | Final-boundary fence and stale-token rejection |
| EWG-02, 07, 16 | Boundary-negative observer and positive control |
| EWG-03, 05 | Actual event-order proof independent of reconciliation chronology |
| EWG-06a..06i | Per-fault adapter semantics and deterministic injection points |
| EWG-08, 09, 13a..13c | Durable receipt/query and same-attempt recovery across crash/outage |
| EWG-10, 11 | Attempt binding, idempotency, replay, and no replacement identity |
| EWG-12, 17a..17b | Withdrawal fence independence from adapter/reconciliation availability |
| EWG-14, 18 | Privacy-safe evidence and distinct lifecycle-state mapping |

All EWG cases remain **NOT RUN**. The adapter, executable harness, authority contract, test owner, and independent reviewer remain unselected/unassigned.

## 9. Decisions required before any implementation

| Decision | Required owner/reviewer | Current state |
|---|---|---|
| Define the assurance target: server-side transport acceptance vs remote receipt/delivery | HOS-004/HOS-010 architecture authority and product owner | Open |
| Confirm exact Server Egress Boundary for the selected transport class | Adapter/transport specialist | Open |
| Select/mandate the Egress/Withdrawal Ordering Authority and its relation to consent-state writer | Authorized platform/domain owners; ADR-HOS-001/003 | Unresolved |
| Decide event-order representation and recovery semantics | Distributed-systems specialist; ADR-HOS-003 | Unresolved |
| Assign recovery/escalation owner and policy | Operations/policy authority; ADR-HOS-002 | TBD |
| Approve receipt authenticity, key lifecycle, and evidence retention | Security and privacy specialists | TBD |
| Approve adapter candidate and version | Named technical owner plus independent review | Not selected |

No owner or reviewer is appointed by this assessment. The Product Owner's final product-approval role does not replace specialist review.

## 10. Current disposition and next gate

- Feasibility is **CONDITIONAL AT THE PATTERN LEVEL; NOT ESTABLISHED FOR ANY CANDIDATE**.
- No adapter/provider is selected, recommended, approved, or tested.
- Direct synchronous response is only a plausible narrow candidate class; it is not declared feasible or eligible.
- Queue/broker, streaming, and webhook patterns carry additional boundary, replay, cancellation, and ordering burdens.
- No implementation, benchmark, probe, fault injection, CI, runtime, or production verification was performed.
- EWG-01..18 remain **NOT RUN**.
- HOS-XDOC-002 and HOS-COV-003 remain **OPEN/BLOCKER**.
- ADR-HOS-001/002/003 remain **PROPOSED**.
- Owners and independent reviewers remain **TBD**.
- Internal readiness remains **0/12**.
- Third-party review remains **DEFERRED**.
- HOS-003 source content was not opened.
- No implementation, deployment, or release authorization is granted.

**Recommended next gate:** prepare a candidate-neutral *Boundary & Ordering Protocol Decision Record* that resolves the assurance target, required ordering semantics, and what evidence must exist before a concrete adapter candidate is even evaluated. Do not implement an adapter before those authority and ordering decisions are assigned and reviewed.
