# HOS-010 — Boundary & Ordering Protocol Decision Record

> **Document ID:** HOS-010-BOUNDARY-ORDERING-DECISION  
> **Version:** 0.1 — Proposed  
> **Date:** 2026-12-10  
> **Status:** PROPOSED — NOT APPROVED  
> **Decision class:** Cross-domain authority / security / integration contract  
> **Scope:** TEC Life / Human OS — protected egress and withdrawal ordering  
> **Implementation authorization:** None  
> **Protocol selection:** None  
> **Adapter selection:** None  
> **Verification state:** Design decision framework only; no protocol, adapter, runtime, or transport behavior verified.

## 1. Decision purpose

This record defines the decisions and evidence required before a concrete transport adapter or implementation protocol can be evaluated for protected egress after withdrawal.

It addresses six questions:

1. What assurance claim must the system make: server-side transport acceptance, remote peer receipt, remote application acceptance, device delivery, or user-visible display?
2. Where exactly is the Server Egress Boundary for the protected handoff?
3. What ordering relation must hold between the durable withdrawal fence and transport acceptance?
4. What state and restrictions apply when that ordering cannot be proved?
5. What evidence is required before a concrete adapter candidate can be selected?
6. Which authorities and independent specialists must approve the decision?

This record is a decision framework, not a decision. It does not select an assurance level, protocol, serialization mechanism, clock model, cryptographic scheme, adapter, provider, storage design, or numeric timeout.

## 2. Normative basis and scope controls

This record is intended to be reconciled with:

- HOS-004 v0.6 §10.3 — withdrawal fence, provisional eligibility, final handoff, transport acceptance, ambiguity, and event ordering.
- HOS-009 v0.3 §§8.3–8.4 — withdrawal behavior, in-flight processing, outage handling, and fail-closed constraints.
- HOS-010 v0.5 §§13.1–13.11 — protected egress, fencing, cancellation/suppression, receipt, retry, recovery, and failure states.
- HOS-010 Adapter Evidence Contract v0.1 — minimum attempt-bound evidence semantics.
- HOS-010 Adapter Feasibility Assessment v0.1 — pattern-level feasibility limitations and evidence requirements.
- EWG-01..18 verification matrix, EWG testability audit, and EWG fixture/assertion specification — proposed scenario and evidence coverage.
- ADR-HOS-001/002/003 and the Authority Decision Packet — unresolved authority boundaries and decision ownership.

If these sources conflict, the conflict must be recorded and resolved by the authorized owners under the applicable change-control process. This record does not silently override any HOS source.

**Scope exclusion:** HOS-003 source content is intentionally excluded from this review and was not opened for this record. No inference about its content, requirements, or approval state is made.

**Evidence limitation:** All statements here are proposed design requirements. No adapter, provider, protocol, implementation, test harness, test, CI run, runtime behavior, or production property has been verified.

## 3. Assurance target — decision required

### 3.1 Distinct claims

The following claims are not interchangeable:

| Level | Claim | What it proves | What it does not prove |
|---|---|---|---|
| A0 | Application prepared a response | An application-side artifact exists | No transport handoff |
| A1 | Local submission accepted | A local adapter/queue accepted a submission request | No crossing of the defined egress boundary unless boundary semantics say so |
| A2 | Server transport accepted | Protected bytes/frames crossed the defined server-controlled boundary | No remote receipt, application processing, device delivery, or display |
| A3 | Remote peer received | A remote endpoint acknowledged receipt under a defined protocol | No remote application acceptance or user display |
| A4 | Remote application accepted | A remote application confirmed acceptance under a defined contract | No device delivery or user display |
| A5 | User device delivered/displayed | Device or client evidence supports delivery/display | No proof that a person read or understood it |

The eventual decision must select the minimum assurance claim required by the product and privacy contract. It must not claim a stronger level based on evidence that proves only a weaker level.

### 3.2 Decision options

- **Option A — A2 server transport acceptance.** Defines egress at the final server-controlled transport handoff. This is the narrowest candidate assurance target consistent with the current adapter evidence proposal. It still requires a precise boundary, attempt-bound evidence, ordering proof, and independent assurance.
- **Option B — A3 remote peer receipt.** Requires a remote acknowledgement contract, attempt correlation, authenticity, replay semantics, and a defined remote peer. A server-side acceptance receipt alone is insufficient.
- **Option C — A4 remote application acceptance.** Requires a remote application-level acknowledgement and a defined meaning of acceptance, including retries and duplicate processing.
- **Option D — A5 device delivery/display.** Requires a device/client delivery or display evidence model and explicit handling of offline devices, client telemetry gaps, and user privacy. It must not be inferred from transport acceptance.

No option is selected by this record. Product, privacy, security, and platform owners must state which claim is required and why. If different destinations or integration classes require different levels, the decision must define those classes explicitly rather than silently mixing assurance levels.

### 3.3 Required decision record

The authorized decision must record:

- selected assurance level and exact claim wording;
- protected payload unit covered (response, frame, message, or another explicitly defined unit);
- destination/integration classes in scope and exclusions;
- evidence source and trust assumptions;
- failure and ambiguity semantics;
- privacy impact and metadata minimization;
- rationale, rejected alternatives, residual risks, and review evidence.

## 4. Server Egress Boundary — definition must be concrete

### 4.1 Candidate-neutral definition

For this decision process, the Server Egress Boundary means the final server-controlled handoff at which the protected payload unit is accepted by the transport subsystem and leaves application-controlled buffering, as precisely defined for the selected transport and integration.

The final definition must identify the actual component and transition. It must state which buffers, queues, proxies, gateways, kernel/network stages, and remote stages are inside or outside the boundary. The definition must not rely on a generic method name such as `send`, `write`, `publish`, or `enqueue`.

### 4.2 Events that do not independently prove boundary crossing

Unless the selected contract explicitly and verifiably defines otherwise, none of the following alone proves that the boundary was crossed:

- response construction or serialization;
- application authorization or a provisional eligibility token;
- insertion into an application-controlled queue;
- queue acceptance or dequeue;
- invocation or return from a local send function;
- local socket scheduling or buffering;
- generic HTTP success or broker acknowledgement;
- a callback without attempt and boundary semantics;
- a process log, dashboard state, or reconciliation timestamp.

### 4.3 Boundary decision checklist

The candidate boundary definition must answer all of the following:

1. What exact component accepts the payload unit?
2. What event is the authoritative acceptance event?
3. Which bytes/frames/messages are covered by that event?
4. Which buffers remain under application/server control immediately before and after it?
5. Can the event be bound to the immutable release attempt and permission scope/epoch?
6. Can the event be queried after process restart and delayed callback delivery?
7. Can an independent observer corroborate the event?
8. What are the observer's blind spots, sampling limits, clock uncertainty, and retention limits?
9. What is the precise difference between accepted, rejected-before-boundary, cancelled-before-boundary, and unknown?
10. Does the claimed boundary match the assurance target selected in §3?

A candidate that cannot answer these questions is not eligible for protected release evaluation.

## 5. Ordering invariant — required semantics

### 5.1 Three distinct events

The implementation contract must preserve three separate facts:

- **F — Withdrawal fence commit:** the authoritative permission epoch/fence becomes durable and effective.
- **B — Boundary event:** the protected attempt is accepted at the defined Server Egress Boundary, or is verifiably rejected/cancelled before it.
- **R — Reconciliation commit:** the system later persists its understanding of F and B.

R is not F or B. Database commit chronology for reconciliation does not establish the original event order.

### 5.2 Required safety property

The decision must establish a linearizable or otherwise rigorously specified ordering rule for the relevant permission scope:

- If F wins before the final boundary decision, the stale attempt must not cross the boundary.
- If B is proven to have occurred before F under the approved ordering relation, the system may record prior egress and apply the separately approved post-egress privacy/retention policy.
- If the relation between F and B cannot be established, the outcome remains UNKNOWN; timestamps or reconciliation order must not be used to guess.
- Withdrawal acknowledgement must be based on the durable fence semantics defined by the authority contract and must not wait for adapter cancellation, receipt reconciliation, or recovery of a prior attempt.
- An unresolved prior attempt must not be silently replaced with a new protected attempt in the same affected scope.

### 5.3 Ordering evidence

The chosen protocol must provide an auditable relation between F and B. Acceptable evidence is not prescribed here, but the decision must specify which of the following classes it relies on and why:

- a single authoritative serialization/ordering authority that mediates both fence commit and final handoff;
- a fencing epoch/token checked atomically at the final boundary by an authority with defined consistency guarantees;
- a transport/adapter contract that participates in the same ordering protocol and produces durable, attempt-bound terminal evidence;
- an independently verifiable event-order mechanism with explicit clock bounds and failure assumptions.

A combination may be required. A design must explain why the chosen mechanism remains correct during concurrent withdrawal, process crash, partition, retry, adapter outage, and reconciliation delay.

**Prohibited shortcut:** wall-clock timestamps, application log order, callback arrival order, or later reconciliation commit order must not be treated as a total-order proof unless the approved protocol explicitly establishes the required synchronization bounds or serialization semantics.

## 6. UNKNOWN and fail-closed behavior

### 6.1 UNKNOWN is a first-class outcome

UNKNOWN means the available evidence cannot establish whether the original protected attempt crossed the defined boundary, or cannot establish its order relative to the withdrawal fence.

UNKNOWN is not equivalent to success, failure, rejection, cancellation, or proof of non-egress. A timeout, missing callback, missing receipt, query outage, process crash, or absent log is not sufficient to convert UNKNOWN into non-acceptance.

### 6.2 Required behavior while UNKNOWN

Until an authorized resolution is supported by sufficient evidence:

1. Preserve the original immutable release_attempt_id and all known evidence.
2. Do not mint a replacement attempt to bypass the unresolved outcome.
3. Block subsequent protected processing and handoffs in the affected permission scope where required by the approved fail-closed policy.
4. Do not represent the attempt as definitely delivered or definitely suppressed.
5. Do not delay the durable withdrawal fence or effective-withdrawal acknowledgement while reconciling the attempt.
6. Route the case through the approved recovery/escalation authority; that authority is currently unresolved.
7. Record later resolution as a new reconciliation fact without erasing the historical UNKNOWN interval.

### 6.3 EVIDENCE_CONFLICT

If receipt, observer, authority, or reconciliation evidence conflicts, or attempt/scope/epoch integrity checks fail, use an explicit conflict state. Do not resolve conflicts by last-write-wins, callback arrival order, or operator guess. Preserve evidence and invoke the approved escalation path.

### 6.4 Resolution criteria

UNKNOWN may be resolved only when authentic evidence is bound to the original attempt and scope, has adequate query/observer completeness, proves the relevant boundary outcome, and establishes the required ordering relation. The decision must specify who can authorize resolution and what independent review is required for disputed or security-significant cases.

## 7. Authority boundaries — no conflation

The decision must preserve these logically distinct responsibilities:

| Responsibility | Meaning | Current state |
|---|---|---|
| Platform consent-state authority (C-17 / Identity domain) | Authoritative writer/owner of permission state and durable withdrawal fence | Unresolved; ADR-HOS-001 PROPOSED |
| LifeConsent capability | Life-domain capability that consumes or represents consent state under an approved contract | Role/authority relationship unresolved |
| Egress/Withdrawal Ordering Authority | Authority/protocol that serializes fence state against final protected handoff and establishes ordering | Unresolved; ADR-HOS-003 PROPOSED |
| Recovery/escalation authority | Owns unresolved attempts, recovery decisions, escalation, and containment | Unresolved; ADR-HOS-002 PROPOSED |
| Adapter/provider owner | Owns adapter contract, operation, evidence, and failure semantics | Not appointed |
| Independent security/integration reviewer | Reviews authority separation, boundary correctness, ordering proof, and negative evidence | Not appointed |

These responsibilities may eventually be implemented in shared infrastructure, but shared implementation does not justify conflating decision rights. The final record must identify whether the consent-state writer and ordering authority are the same authority, delegated authorities, or separate authorities coordinated by an explicit protocol. No option is selected here.

The Product Owner's prior self-nomination for Identity & Consent Decision Owner remains a nomination only, subject to formal mandate, bounded scope, and independent specialist review. It is not an appointment or approval.

## 8. Protocol decision options — comparison framework

The following are protocol families for analysis, not recommendations or selections.

| Family | Potential benefit | Principal proof obligation / risk | Minimum evidence before selection |
|---|---|---|---|
| P1. Single authority serializes fence and final handoff | Clear single ordering point if truly authoritative | Availability, authority scope, atomicity with actual transport acceptance, bottleneck/failure behavior | Formal state/transition model, failure semantics, boundary integration proof, independent review |
| P2. Epoch/fencing-token protocol | Stale work can be rejected by epoch at final boundary | Token check may be stale or separated from actual handoff; token issuance is not final-boundary proof | Authority contract, token lifecycle, atomic final validation, race/fault tests, evidence of enforcement at boundary |
| P3. Transactional outbox/inbox or broker-mediated flow | Durable intent and replayable processing | Database commit and external transport acceptance are not automatically atomic; broker acceptance may not be the defined boundary | Explicit boundary mapping, terminal-outcome protocol, durable attempt ledger, replay and crash evidence |
| P4. Distributed event-order / consensus mechanism | Can provide ordering across components under defined assumptions | Complexity, partition/availability trade-offs, membership and quorum assumptions, boundary participation | Protocol specification, threat/failure model, quorum and partition behavior, independent security review |
| P5. Hybrid protocol | Can combine authority serialization, fencing, and durable evidence | More state transitions and cross-component failure modes; risk of inconsistent sources of truth | Unified state machine, single source-of-truth rules, conflict handling, end-to-end evidence and fault testing |

A database transaction surrounding an application send call does not, by itself, make external transport acceptance atomic with the database commit. Any candidate relying on this assumption must be rejected unless it proves a stronger mechanism at the actual boundary.

No numeric timeout, retry window, token lifetime, retention duration, clock tolerance, or idempotency period is established by this table.

## 9. Evidence required before a concrete adapter candidate can be evaluated

A candidate dossier must include all of the following before it can enter a controlled selection review:

### 9.1 Contract and boundary
- exact transport and integration class;
- boundary definition and payload unit;
- component-level sequence/state diagram;
- mapping of local submission, queueing, transport acceptance, remote receipt, and reconciliation;
- documented buffering and proxy stages.

### 9.2 Authority and ordering
- approved consent-state authority and scope;
- approved relationship between LifeConsent and platform consent state;
- approved Egress/Withdrawal Ordering Authority;
- formal ordering invariant and failure assumptions;
- proof that final-boundary validation cannot be bypassed by stale tokens, queued work, retries, or alternate paths.

### 9.3 Evidence and recovery
- immutable attempt identity and scope/epoch binding;
- durable receipt or equivalent terminal evidence;
- positive acceptance proof and affirmative non-acceptance proof;
- query completeness, retention, and outage behavior;
- replay/idempotency semantics;
- crash/restart and same-attempt recovery;
- observer independence, positive controls, and documented blind spots;
- separation of original event order from reconciliation commit.

### 9.4 Verification plan
- executable mapping for EWG-01..18 and required subcases;
- deterministic fixtures and fault schedules;
- exact pass/fail/inconclusive assertions;
- negative-path and race coverage;
- repeatability and environment/version capture;
- independent review of test design and evidence interpretation.

### 9.5 Operational and governance
- named adapter, operations, recovery, privacy, and security owners;
- incident and escalation path;
- monitoring and evidence-retention policy;
- rollback/containment behavior;
- change-control and approval record.

Mocks and in-process fakes may validate local contract behavior but cannot establish real transport acceptance, external durability, independent observation, or production recovery.

## 10. Mandatory stop conditions

Do not select, implement, or authorize a candidate for protected production egress if any of the following applies:

1. Assurance target or boundary is ambiguous.
2. Consent-state and ordering authorities are not formally identified and scoped.
3. Final-boundary fence/epoch validation is not enforceable or not evidenced.
4. F and B ordering cannot be established under the stated failure model.
5. UNKNOWN is collapsed into success, rejection, or cancellation.
6. Missing receipt/log/callback is used as proof of non-egress without complete independent evidence.
7. A replacement attempt can bypass an unresolved original attempt.
8. Receipt identity, scope, epoch, integrity, or replay behavior is unspecified.
9. Recovery/escalation authority is unassigned.
10. Required specialist review or owner acceptance is absent.
11. EWG scenarios remain unexecuted while the decision relies on their outcomes.
12. The candidate's evidence path shares an unexamined common failure mode with the system being verified.

A stop condition may be removed only by evidence and an authorized, traceable decision. Documentation edits alone do not close it.

## 11. Decision workflow and required signatories

The sequence is deliberately gated:

1. **Product assurance decision:** Product Owner defines the product claim and affected integration classes.
2. **Authority mandate:** formally appoint and scope the platform consent-state authority.
3. **LifeConsent contract:** decide whether LifeConsent is a capability, authority, or consumer, and define its interface without conflating responsibilities.
4. **Ordering authority decision:** appoint the Egress/Withdrawal Ordering Authority and define its relationship to the consent-state writer.
5. **Specialist review:** security/identity, distributed-systems, transport/integration, privacy, and operations review the proposed authority and ordering model.
6. **Protocol decision:** compare candidate protocol families against the approved assurance target and failure model.
7. **Adapter dossier:** evaluate a concrete adapter only after the protocol decision is accepted.
8. **Executable verification:** implement and run the approved EWG test plan with evidence capture and independent review.
9. **Cross-document reconciliation:** update HOS-002/004/009/010/011, ADRs, RTM, and change-control records as applicable.
10. **Implementation authorization assessment:** separate approval from the decision to release or deploy.

Required roles/signatures (all currently TBD unless separately appointed in a controlled record):

| Role | Required decision/review | Assignee | Status |
|---|---|---|---|
| Product Owner | Assurance target, product scope, final product acceptance | Existing Product Owner role | Scope-specific decision pending |
| Platform consent-state authority | C-17 state ownership and fence semantics | TBD | Not appointed |
| LifeConsent owner | LifeConsent role and contract | TBD | Not appointed |
| Egress/Withdrawal Ordering Authority | Ordering protocol and final-boundary rule | TBD | Not appointed |
| Recovery/escalation owner | UNKNOWN/conflict handling and incident escalation | TBD | Not appointed |
| Security/identity specialist | Authority separation, token/receipt integrity, threat model | TBD | Not appointed |
| Distributed-systems specialist | Linearization/ordering and failure model | TBD | Not appointed |
| Transport/integration specialist | Boundary semantics and adapter evidence | TBD | Not appointed |
| Privacy specialist | Metadata minimization, post-egress handling, retention | TBD | Not appointed |
| Independent reviewer | Independent challenge of decision and evidence | TBD | Not appointed |

No person is assigned by this table. The Product Owner's product-level authority does not substitute for specialist approval of identity, security, transport, or distributed-systems claims.

## 12. Decision record template — intentionally unfilled

The authorized decision record must complete every field:

- Decision ID:
- Decision date:
- Status:
- Assurance target (A0–A5):
- Exact assurance claim:
- Protected payload unit:
- Integration classes included/excluded:
- Server Egress Boundary definition:
- Consent-state authority and mandate:
- LifeConsent role:
- Egress/Withdrawal Ordering Authority and mandate:
- Ordering invariant:
- Protocol family and selected mechanism:
- Failure/partition assumptions:
- UNKNOWN and EVIDENCE_CONFLICT policy:
- Receipt/evidence trust model:
- Independent observer and coverage:
- Recovery/escalation authority:
- Privacy/retention implications:
- Rejected alternatives and rationale:
- Residual risks:
- Required tests and evidence:
- Specialist reviewers and findings:
- Product Owner acceptance:
- Independent approval:
- HOS/ADR/RTM reconciliation references:
- Implementation authorization (separate decision):
- Release authorization (separate decision):

Blank fields are unresolved decisions, not implicit defaults.

## 13. Current disposition

| Item | Current disposition |
|---|---|
| Assurance target | OPEN — no level selected |
| Server Egress Boundary | OPEN — candidate-neutral definition only |
| Consent-state authority | OPEN — ADR-HOS-001 PROPOSED |
| LifeConsent role | OPEN |
| Egress/Withdrawal Ordering Authority | OPEN — ADR-HOS-003 PROPOSED |
| Recovery/escalation authority | OPEN — ADR-HOS-002 PROPOSED |
| Protocol family | NOT SELECTED |
| Adapter/provider | NOT SELECTED |
| EWG-01..18 | NOT RUN |
| Test harness / adapter feasibility | NOT VERIFIED for a concrete candidate |
| Independent specialist reviewers | NOT APPOINTED |
| Owner acceptance | PENDING |
| HOS-XDOC-001 | OPEN / BLOCKER |
| HOS-XDOC-002 | OPEN / BLOCKER |
| HOS-COV-003 | OPEN / BLOCKER |
| Internal readiness | 0/12 |
| Third-party review | DEFERRED |
| Implementation / release authorization | NONE |

This record does not close any blocker, change any ADR status, approve a protocol or adapter, or authorize implementation, deployment, or release.

## 14. Change control

Any change to the assurance target, boundary, authority relationship, ordering invariant, UNKNOWN policy, or evidence acceptance criteria is material and must be versioned and reviewed under HOS-012. This proposal does not make HOS-012 effective or fill its unresolved emergency-change policy gaps.

---

**End of proposed decision record.**
