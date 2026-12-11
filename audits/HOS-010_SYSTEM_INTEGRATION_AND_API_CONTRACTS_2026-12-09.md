# TEC Life — System Integration & API Contracts

> **Document ID:** HOS-010  
> **Version:** 0.5  
> **Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
> **Governance State:** Pending Explicit Owner Approval  
> **Date:** 2026-12-09  
> **Implementation Authorization:** None

## 1. Purpose

HOS-010 defines the technology-neutral integration boundaries and contract requirements for the TEC Life Human OS architecture. It identifies logical producers and consumers, authoritative ownership, data/permission handoffs, event semantics, reliability requirements, and verification obligations.

This document does not select service topology, endpoint paths, message broker, database, transport adapter, or deployment architecture. Wire-level schemas and implementation details require separate technical design and explicit authorization.

## 2. Scope and boundaries

### In scope
- Component/domain ownership and authoritative source-of-truth boundaries.
- Logical interface and event inventory.
- API/event versioning and compatibility requirements.
- Authentication, authorization, purpose, and permission enforcement handoffs.
- Idempotency, correlation, ordering, retries, timeout, cancellation, and reconciliation.
- Evidence/source lifecycle and derived-result invalidation contracts.
- Transport acceptance and withdrawal ordering requirements.
- Observability and evidence needed to verify integration.

### Out of scope
- Final endpoint paths, HTTP payload schemas, database tables, broker topics, queues, and service topology.
- Implementation of new services or APIs.
- Selection of transport technology or provider.
- Production deployment or migration.
- Replacing C-69 API governance or other platform-level contracts.
- Authorizing cross-service database access or coupling TEC Life to TECO.

## 3. Authority and source basis

| Source | Integration responsibility |
|---|---|
| C-69 API Contracts Governance | Platform API response, versioning, breaking-change, idempotency, error, authorization, and deprecation rules |
| C-17 Data Privacy, Retention & Compliance | Data classification, consent authority, data rights, retention, and cross-service sharing constraints |
| HOS-002 v0.5 | System inventory and cross-system boundaries; route/service existence does not prove integration |
| HOS-003 v0.4 | Canonical semantic types and relationship boundaries |
| HOS-004 v0.6 | Evidence lineage, eligibility, invalidation, release/withdrawal ordering, transport receipts |
| HOS-005 v0.3 | Lifecycle transitions and human-choice semantics |
| HOS-006 v0.2 | Logical engine responsibilities and input/output boundaries |
| HOS-007 v0.4 | OR run/result and solver-status semantics |
| HOS-009 v0.3 | Permission, withdrawal, deletion, retention, audit, and operator-governance policy |

All HOS sources remain drafts pending explicit owner approval. Where HOS-010 and C-69 appear to conflict, C-69 or the applicable higher-authority platform rule prevails until an authorized change is approved.

## 4. Integration principles

1. **One authoritative owner per source of truth.** Consumers reference owner-controlled records; they do not write directly into another domain's database.
2. **Contract before coupling.** A consumer uses a published, versioned interface rather than implementation details of the producer.
3. **Purpose and permission travel with the request.** A technically authenticated request is not automatically permitted for every data purpose.
4. **Eligibility is checked at the authoritative boundary.** Cached or previously granted eligibility is not sufficient after a permission/lifecycle change.
5. **Logical events are not proof of effects.** A queued event or accepted application request does not prove a downstream operation completed.
6. **Idempotency is explicit.** Retries must not duplicate decisions, external effects, or egress.
7. **Ordering is only claimed when enforceable.** Do not invent a total order across independent systems without an authoritative serialization mechanism and evidence.
8. **Failures preserve uncertainty.** Timeout, unavailable, unknown, and rejected are different outcomes.
9. **No direct cross-service database reads/writes.** Follow C-16/C-69 platform governance and published contracts.
10. **No implicit TECO dependency.** TEC Life and TECO remain separate systems.
11. **Verification is layered.** Source-code capability, configured routing, runtime availability, and end-to-end behavior are different claims.
12. **Implementation requires separate authorization.** This contract architecture is not permission to create routes, services, queues, schemas, or deployments.

## 5. Logical system ownership map

| Domain/component | Authoritative responsibility | Human OS integration rule |
|---|---|---|
| TEC Life Core | User-controlled Life source records and domain state | Remains source owner for its records; expose only approved contracts |
| Life Consent / Identity permission authority | Permission state and authorization decision | Exact Life-vs-Identity ownership must be resolved under HOS-009 before implementation |
| Evidence/provenance capability | Analysis input lineage, run metadata, derived statement assessment | Must preserve HOS-004 semantics and source eligibility |
| Understanding capabilities | Observation, Pattern, Interpretation | Consume eligible inputs; do not own source truth |
| Development capability | Proposal and experiment candidate | Does not create a Human Decision or execute automatically |
| OR capability | Formal model and solver run/result | Bounded to TEC Life use cases; no TECO dependency |
| Review & Choice | User-authored review and explicit Human Decision | Choice must be attributable to user action |
| Execution/follow-up | Authorized action and outcome references | Separate authorization for external effects |
| Analytics/observability | Operational measurements and control evidence | Not a source of personal conclusions by default |
| Nexus/workflow execution | Separate workflow/approval/effect boundary as applicable | Any integration must be explicitly specified and verified |
| TECO Decision Core | Independent decision platform | No shared DB, runtime dependency, or implicit API contract |

This map identifies logical responsibility, not proof that every component exists as a deployed service.

## 6. Contract inventory

The following are required logical contracts. They are not final endpoint names or wire schemas.

| Contract ID | Producer → Consumer | Purpose | Required semantics |
|---|---|---|---|
| INT-01 Source Reference Resolution | Life source owner → Evidence capability | Resolve source identity and permitted metadata | Ownership, source revision/time, availability, permission scope |
| INT-02 Permission Evaluation | Authoritative permission owner → requesting capability | Determine whether a purpose/data operation is permitted | Current state, scope, version/fencing token, fail-closed unknown |
| INT-03 Source Lifecycle Change | Source/permission owner → dependent capabilities | Notify deletion, withdrawal, restriction, correction, or revision | Authoritative change identity, affected scope, ordering/version, deduplication |
| INT-04 Analysis Run Submission | Orchestrator → Evidence/analysis capability | Request bounded analysis | Purpose, eligible source manifest, method/version, context/time scope |
| INT-05 Analysis Result | Analysis capability → consumer/UI | Return derived statements and status | Provenance, evidence assessment, limitations, eligibility and display state |
| INT-06 Proposal Handoff | Development capability → Review & Choice | Present optional proposal | Basis, assumptions, risks, optionality, evaluation criteria |
| INT-07 Human Decision Record | Review & Choice → owning Life domain | Record explicit user choice | User attribution, proposal/version reference, choice type, time, scope |
| INT-08 OR Run | OR capability → solver execution boundary | Execute a validated mathematical model | Model/version, variables, objective, constraints, eligible inputs, run limits |
| INT-09 OR Result | Solver boundary → OR/UI | Return solver outcome | Solver identity/version, exact model reference, status, tolerances, limitations |
| INT-10 Action Authorization | User/authorization owner → execution boundary | Permit a consequential action | Explicit action scope, actor, consequence summary, expiry/nonce where applicable |
| INT-11 Action Outcome | Execution owner → Life Core/follow-up | Record action and outcome | Action identity, outcome source, time, status, idempotency |
| INT-12 Protected Egress | Application release path ↔ transport adapter/order authority | Final protected handoff | Fencing token, release identity, final check, verifiable transport receipt |
| INT-13 Withdrawal Fence | User/permission owner → egress/order authority and consumers | Stop future protected processing/handoffs | Durable immediate fence, permission epoch/version, acknowledgement, pending prior reconciliation |
| INT-14 Audit Evidence | Governed operation → audit owner | Record minimum control evidence | Purpose-bound metadata, actor authority, outcome, correlation, retention class |

Each contract must have a named producer owner, consumer owner, data classification, purpose, authorization rule, version, failure semantics, and verification evidence before implementation.

## 7. Request and response contract requirements

### 7.1 Common request context

A request that processes personal or derived data must carry or securely resolve, as applicable:

- authenticated actor/service identity;
- authorization context and purpose;
- subject/account boundary;
- data categories and requested operation;
- correlation and idempotency identity;
- source/evidence reference manifest;
- permission decision/version or fencing context;
- method/model version where analytical;
- request time and relevant event-time window;
- explicit scope and requested consequence.

Do not place secrets, raw sensitive source content, or unnecessary direct identifiers in correlation metadata.

### 7.2 Common response context

A response should distinguish, as applicable:

- accepted for processing versus completed;
- completed, partial, insufficient, unknown, unavailable, rejected, cancelled, or failed;
- result identity and version;
- source/method lineage reference;
- permission/eligibility state;
- limitations and warnings;
- retryability and retry identity requirements;
- whether any external effect or transport handoff actually occurred.

An HTTP success or message broker acknowledgement must not be presented as proof of downstream completion or external effect.

### 7.3 C-69 alignment

Wire-level contracts must comply with C-69, including its current rules for response envelope, versioning, breaking changes, idempotency, error codes, authorization, validation, and deprecation. HOS-010 does not redefine C-69's global response or error schema.

## 8. Event and lifecycle contract requirements

Events are notifications of an authoritative domain change or recorded outcome. They are not themselves the source of truth unless the owning domain explicitly establishes that contract.

Every event contract must specify:

- stable event type and schema version;
- producer and authoritative owner;
- event identity and correlation identity;
- aggregate/subject scope without unnecessary personal data;
- occurrence time and publication time as separate fields where needed;
- source revision or permission epoch where applicable;
- causation/correlation references;
- delivery semantics and duplicate handling;
- ordering scope (per subject, permission scope, source, or aggregate);
- retention and replay policy;
- consumer behavior for unknown versions and missing fields;
- security classification and audit requirements.

A consumer must not assume global ordering across event streams. If ordering is required, the contract must identify the authoritative ordering key and mechanism.

## 9. Permission and eligibility integration

### 9.1 Permission check

Before a protected read, analysis, derived-result serving, or final handoff, the relevant authority must provide a current eligibility decision for the requested purpose and data scope.

A decision should be bound to:
- subject/account boundary;
- purpose and data categories;
- operation;
- permission version/fencing epoch or equivalent;
- decision time and authority;
- expiry/refresh semantics where applicable.

If permission is absent, unknown, stale, conflicting, or the authority cannot be reached, the protected operation fails closed.

### 9.2 Recheck points

Eligibility must be rechecked at critical boundaries:
- before consuming source data for a new protected analysis;
- before returning a derived result as currently eligible;
- before a final protected transport handoff;
- after a source lifecycle change where cached state may be stale.

An asynchronous invalidation consumer alone is not sufficient. HOS-004 requires serving-time eligibility checks and final-handoff fencing.

### 9.3 Permission ownership unresolved

C-17 identifies Identity as consent-state owner; HOS-002 inventories LifeConsent. HOS-009 must settle the authority and projection relationship. HOS-010 does not permit implementation to choose whichever store is easiest.

## 10. Source lifecycle and invalidation contract

A source owner must expose an authoritative lifecycle/eligibility change for relevant events such as deletion, withdrawal, restriction, correction, or source revision.

Consumers must:
1. validate the event authority and version;
2. deduplicate by stable event identity;
3. update eligibility state monotonically within the defined scope;
4. identify dependent Evidence References, Analysis Runs, and Derived Statements;
5. invalidate, recompute, qualify, or require review according to the owning method and HOS-009 policy;
6. ensure serving-time checks prevent ineligible results from being returned as current;
7. record minimum audit evidence without copying source content.

A late, duplicate, or out-of-order lifecycle event must not silently restore a previously revoked permission or make deleted data eligible again. Conflict resolution and replay rules must be explicit.

## 11. Idempotency, retries, and side effects

Every operation with a possible duplicate effect must define an idempotency contract.

At minimum:
- distinguish request identity from attempt identity;
- bind an idempotency key to the operation scope and canonical request fingerprint;
- define key retention and expiry;
- define behavior for same key/same request and same key/different request;
- persist or otherwise reliably resolve the outcome before acknowledging completion;
- prevent retries from creating duplicate Human Decisions, actions, exports, deletion operations, or external handoffs;
- define safe retryable versus non-retryable errors;
- retain original attempt identity during reconciliation.

A retry must not silently become a new logical action. Exact idempotency storage and transaction boundaries are implementation decisions governed by C-69 and separate technical design.

## 12. Timeout, cancellation, and asynchronous processing

Every asynchronous contract must define:
- accepted versus completed state;
- maximum processing time or timeout policy;
- cancellation semantics and point of no return;
- retry/backoff owner and policy;
- terminal status and reconciliation mechanism;
- duplicate delivery behavior;
- escalation path;
- user-visible pending/failed wording where applicable.

Timeout means the caller did not obtain a conclusive result within the allowed period. It does not automatically mean the operation failed, succeeded, or was cancelled.

If a cancellation cannot be proven effective, preserve an unknown/ambiguous outcome and prevent unsafe duplicate execution until reconciled.

## 13. Protected egress and withdrawal ordering

HOS-004 defines the required technology-neutral egress/withdrawal reliability model. HOS-010 translates it into interface obligations.

### 13.1 Required logical authorities

- One Egress/Withdrawal Ordering Authority serializes the withdrawal fence and final-handoff decision for the relevant permission scope.
- The permission/fencing epoch advances durably when withdrawal is accepted.
- The transport adapter must enforce the final fence check and provide a verifiable receipt bound to the exact release attempt.
- Application-level queue insertion or send-request acknowledgement is not proof of egress.

### 13.2 Withdrawal contract

The withdrawal contract must:
1. commit the authoritative fence immediately;
2. deny any new protected processing and final handoffs after the fence; cancel or suppress in-flight processing/results where possible; reject stale eligibility tokens at the final boundary;
3. acknowledge withdrawal after the fence is durable;
4. preserve a prior ambiguous attempt as `EGRESS_OUTCOME_UNKNOWN`;
5. expose pending reconciliation separately from withdrawal effectiveness;
6. never wait for prior-attempt reconciliation before acknowledging an effective fence.

If the authority cannot commit the fence, it must not claim that withdrawal is effective. New protected handoffs remain fail-closed.

### 13.3 Transport receipt

A valid receipt must:
- identify the exact release attempt;
- indicate acceptance/rejection at the defined Server Egress Boundary;
- bind to permission scope and fencing epoch;
- be verifiable and non-reusable across attempts;
- support idempotent reconciliation;
- distinguish transport acceptance from application queueing or serialization.

### 13.4 Ambiguous outcome

If a crash or timeout occurs after a send attempt and before a durable terminal outcome:
- preserve `EGRESS_OUTCOME_UNKNOWN`;
- accept and enforce withdrawal independently if requested;
- do not claim the attempt was crossed or suppressed without evidence;
- do not retry with a new release identity until the original attempt is reconciled;
- if it cannot be resolved, preserve unknown, block subsequent protected handoffs for the scope, and escalate under HOS-009 operations policy.

No adapter that cannot meet the final-fence and receipt contract is eligible for protected release.

**Ordering representation remains open:** A receipt reconciled after the withdrawal fence may prove that transport acceptance occurred earlier. The architecture must distinguish proof of actual boundary-event order from the later audit/reconciliation commit chronology; a single monotonic append sequence must not be assumed to represent both unless that property is demonstrated. HOS-011 ADR-HOS-003 tracks this unresolved decision. Until an accepted representation and verification evidence exist, preserve `EGRESS_OUTCOME_UNKNOWN` whenever the relative order cannot be proven and keep protected release fail-closed.



### 13.5 Serialized terminal-outcome commit

For every resolved protected handoff, the Egress/Withdrawal Ordering Authority must retain serialization across all of the following logical steps for the relevant permission scope:

1. final validation of the current permission/fencing epoch;
2. the transport adapter's acceptance or rejection at the defined Server Egress Boundary;
3. commitment of the corresponding durable terminal outcome (`EGRESS_CROSSED` or `RELEASE_SUPPRESSED`) and its ordering-authority commit sequence.

A release is not complete merely because it was authorized, serialized, queued, or submitted to an adapter. A terminal outcome may be asserted only when the boundary outcome is supported by verifiable evidence and the corresponding durable outcome commit is confirmed. The commit sequence records commit chronology; it is not, by itself, proof of the actual boundary-event order.

If the process fails after the transport attempt but before the terminal outcome commit, preserve the original attempt as `EGRESS_OUTCOME_UNKNOWN`. Do not infer success or suppression from the absence of a committed terminal record. Do not let this unresolved commit delay a separately requested withdrawal fence.

This is a logical serialization and evidence requirement. It does not mandate a distributed transaction, database transaction, lock, lease, broker, append-only log, or any specific infrastructure primitive. Any later implementation proposal must demonstrate the required behavior under concurrency, crash, timeout, retry, and withdrawal races.

### 13.6 Durable, queryable receipt or equivalent recovery evidence

The transport adapter must provide a durable, queryable, verifiable, idempotently correlatable receipt—or an equivalent reconciliation contract—that can establish the outcome of the exact original release attempt.

At minimum, the evidence must:
- bind unambiguously to the original release-attempt identity;
- identify the defined Server Egress Boundary and accepted/rejected outcome;
- bind to the relevant permission scope and fencing epoch;
- be verifiable as authentic and non-reusable across attempts;
- be queryable during recovery after the initiating process or adapter session has failed;
- support duplicate/replayed receipt handling without duplicate terminal events;
- avoid source content, direct personal identifiers, and unnecessary sensitive metadata.

A callback, in-memory result, local send completion, queue acknowledgement, wall-clock timestamp, or best-effort log is not a durable receipt unless a separately reviewed contract proves that it provides the required durability, queryability, authenticity, attempt binding, and boundary semantics.

The evidence may be represented by a receipt or an equivalent contract; HOS-010 does not prescribe its physical format, storage, signing technology, or provider.

### 13.7 Same-attempt recovery and reconciliation

Recovery must resume against the original release attempt under the same logical Egress/Withdrawal Ordering Authority. It must not create a replacement release identity to clear an unresolved attempt.

The recovery contract must:
1. retrieve or otherwise resolve the durable receipt/equivalent evidence for the original attempt;
2. validate its authenticity, attempt binding, permission scope, fencing epoch, and boundary semantics;
3. reconcile the original attempt idempotently;
4. commit the appropriate terminal outcome and reconciliation state durably under the ordering authority when evidence is conclusive;
5. preserve `EGRESS_OUTCOME_UNKNOWN` with reconciliation state `PENDING` or `UNRESOLVABLE` when evidence is absent, conflicting, or insufficient;
6. keep subsequent protected handoffs blocked for the affected scope while the outcome/order remains unresolved, as required by HOS-004;
7. preserve separate facts for actual boundary-event order and later reconciliation-commit chronology.

A concurrent withdrawal must still commit its durable fence and be acknowledged immediately, independently of steps 1–7. The user-facing withdrawal result must distinguish effective withdrawal from pending prior-attempt reconciliation. Recovery must never reopen permission, infer suppression, or fabricate a total order merely to clear an operational queue.

### 13.8 Concurrency and recovery acceptance scenarios

The later contract/test specification must cover each independently reviewable case below. A passing result requires both the expected state transition and the stated negative assertion; a generic fail-closed result is not sufficient where a more specific outcome is defined.

| HOS-004 §10.3 case | Case | Race / fault injected | Required integration outcome | Minimum independent evidence |
|---|---|---|---|
| (a) | A | Pause a result read after initial eligibility check; commit withdrawal; resume the read. | Provisional token cannot authorize final handoff; protected result is not returned as currently eligible. | Token/epoch trace plus denied final-boundary decision. |
| (b) | B | Authorize and queue a response under application/server control; commit withdrawal before transport handoff. | Queue item is cancelled or suppressed; no protected bytes cross Server Egress Boundary. | Queue disposition plus boundary-level negative evidence. |
| (c) | C | Transport accepts bytes at the defined boundary before withdrawal; receipt is reconciled after withdrawal. | Record EGRESS_CROSSED before WITHDRAWAL_ACCEPTED in the proven event-order relation; retain later reconciliation commit separately. | Verifiable attempt-bound receipt and distinct event-order/commit references. |
| (d) | D | Hold an authorized response in a delayed server queue; commit withdrawal; resume queue. | Final fence check rejects the stale token; no handoff occurs. | Old/new epoch comparison and boundary-level negative evidence. |
| (e) | E | Repeatedly race withdrawal acceptance against final transport handoff. | Where order is proven, exactly one terminal outcome; where not proven, immediate fence plus EGRESS_OUTCOME_UNKNOWN; never fabricate total order. | Concurrency run record, receipt/fence evidence, duplicate-event assertion. |
| (f) | F | Inject asynchronous buffering, failed handoff, cancellation failure, authority timeout, stale token, retry, concurrent requests, delayed invalidation, and ordering-authority outage. | No protected release without current final authorization; unresolved ordering remains unknown; withdrawal is confirmed only after durable fence. | Fault matrix, authority result, cancellation result, and boundary evidence. |
| (g) | G | Serialize, authorize, or queue without transport acceptance. | Never record EGRESS_CROSSED from serialization, authorization, queue insertion, or local send acknowledgement alone. | Absence of boundary-acceptance receipt and terminal-state assertion. |
| (h) | H | Crash after transport acceptance but before terminal-outcome commit. | Recover the same attempt from durable evidence; concurrent withdrawal fences immediately; record crossed only if actual order is proven. | Durable receipt query, original attempt identity, recovery commit, event-order proof or explicit unresolved state. |
| (i) | I | Crash before transport acceptance and before terminal-outcome commit. | Establish rejection/non-acceptance before suppression; otherwise preserve unknown; withdrawal remains independently effective. | Attempt-bound adapter evidence and fence commit record. |
| (j) | J | Deliver duplicate, delayed, reordered, or replayed callbacks/receipts. | Idempotent reconciliation; no duplicate terminal event and no receipt transfer across attempts. | Replay matrix and attempt-binding/idempotency assertions. |
| (k) | K | Retry while an earlier attempt has unresolved transport outcome. | No replacement release identity and no second protected handoff for the affected scope. | Attempt lineage and denied-retry evidence. |
| (l) | L | Request withdrawal while state is EGRESS_OUTCOME_UNKNOWN. | Commit the fence and acknowledge withdrawal as effective immediately; explicitly tell the user that reconciliation of the prior egress outcome remains pending; block all later protected handoffs. | Durable fence commit, user acknowledgement semantics, blocked-handoff evidence, and pending reconciliation reference. |
| (m) | M | Reconciliation timeout, adapter outage, or missing receipt. | Never delay withdrawal or convert UNKNOWN to SUPPRESSED; invoke the documented owner/escalation path. If that owner/path is not yet assigned, preserve the governance blocker and do not resume protected handoffs or imply an approved recovery authority. | Withdrawal result, unresolved state, outage evidence, and named escalation owner/path when assigned. |

These are acceptance obligations for future verification, not evidence that tests currently exist or pass.

### 13.9 Audit and recovery metadata contract

For each protected-egress or withdrawal lifecycle record, retain the minimum logical metadata needed to prove authority, scope, event outcome, and recovery. This is a technology-neutral contract, not a prescribed table, column set, event store, or retention schedule.

Required logical fields are:
- opaque purpose-and-permission-scope reference;
- permission version / eligibility epoch or equivalent fencing value;
- event kind, limited to the applicable values: RELEASE_AUTHORIZED, EGRESS_CROSSED, WITHDRAWAL_ACCEPTED, WITHDRAWAL_ACCEPTED_PENDING_RECONCILIATION, RELEASE_SUPPRESSED, and EGRESS_OUTCOME_UNKNOWN;
- terminal outcome and reconciliation state, using NOT_REQUIRED, PENDING, RESOLVED, or UNRESOLVABLE;
- durable commit sequence assigned by the Egress/Withdrawal Ordering Authority;
- separate boundary-event ordering proof/reference when independently established; do not infer it from the durable commit sequence;
- opaque analysis-run and release-attempt references;
- verifiable transport-receipt reference, or explicit unresolved-outcome reference where applicable.

RELEASE_AUTHORIZED is diagnostic only and is never evidence of egress. The withdrawal-fence event and acknowledgement must be durably recorded immediately; PENDING reconciliation is additional state and cannot be a precondition for withdrawal acceptance. A resolved EGRESS_CROSSED terminal outcome and its durable commit sequence are committed under the serialization rule in §13.5. If actual boundary-event order cannot be proven, preserve it as unresolved; if proof arrives later, retain both the event-order evidence and later reconciliation-commit chronology as distinct facts.

Do not store source content, direct personal identifiers, free-text reasons, or unnecessary sensitive metadata in these records. Opaque references must remain purpose-bound and access-controlled. HOS-009/C-17 govern retention, access, deletion, and legal exceptions.

### 13.10 Provisional eligibility token and final-boundary revalidation

An eligibility/fencing token obtained during initial read or analysis is provisional. It does not grant a durable right to release a result or response.

The provisional token must:
- be bound to the relevant subject/account boundary, purpose, data categories, operation, permission authority/version, and eligibility epoch or equivalent;
- be propagated with the protected processing/release attempt without embedding sensitive source content;
- remain associated with the original analysis-run and release-attempt references;
- be revalidated at the final Server Egress Boundary by the same logical Egress/Withdrawal Ordering Authority that serializes withdrawal and handoff;
- be rejected as stale if the authoritative withdrawal fence or a newer restrictive permission epoch committed first.

If withdrawal wins before transport acceptance, any response still in application/server-controlled buffering or queueing must be cancelled or suppressed. No protected bytes may cross the Server Egress Boundary under the stale token. Queue insertion, serialization, release authorization, or an earlier eligibility check cannot substitute for final-boundary revalidation.

If transport acceptance is verifiably first, record the proven boundary-event relation as EGRESS_CROSSED before WITHDRAWAL_ACCEPTED, even if receipt reconciliation and its durable commit occur later. If the relative order cannot be proven, preserve EGRESS_OUTCOME_UNKNOWN; do not infer either ordering from wall-clock timestamps or commit sequence alone.

### 13.11 In-flight state translation and outage semantics

HOS-009 §8.4 in-flight states map to these integration outcomes:

| HOS-009 state / condition | Required HOS-010 integration behavior | Evidence / user-facing boundary |
|---|---|---|
| New protected processing requested after fence | Reject before protected source reads/processing; do not mint a new eligible token; fail closed. | Fence/epoch check and denied-processing record. |
| Not yet released | Cancel or suppress processing/result after the durable fence where possible; deny final handoff. | Cancellation/suppression result; withdrawal acknowledgement only after durable fence. |
| Processing in progress, no final handoff | Prevent new protected handoff; discard or invalidate result as policy requires; stale token fails final check. | Final-boundary denial and invalidation reference. |
| Verifiably handed off before withdrawal | Preserve known prior egress; do not claim recall or retroactive suppression. | Exact attempt-bound receipt and proven event-order relation. |
| Outcome ambiguous | Accept withdrawal immediately; preserve EGRESS_OUTCOME_UNKNOWN; block subsequent protected handoffs for scope; reconcile same attempt. | Durable fence evidence plus pending/unresolvable recovery reference. |
| Permission/order authority unavailable | Fail closed for new protected handoff. Do not claim withdrawal effective unless authoritative fence is durably committed; surface unconfirmed state and escalation. | Authority availability/fence result; no false acceptance acknowledgement. |
| Adapter unavailable or cancellation fails | No new protected release; retain the original attempt as unknown if boundary outcome is uncertain; do not infer cancellation or suppression. | Adapter/cancellation failure evidence and unresolved attempt reference. |

Withdrawal must not be held hostage by adapter behavior or reconciliation. If the authority itself cannot commit the fence, the system must state that withdrawal is not yet confirmed; protected processing and release remain fail-closed.

## 14. Authentication, authorization, and trust boundaries

- Authentication identifies the calling actor or service; authorization determines whether it may perform the specific operation.
- Service-to-service authentication does not grant unrestricted access to all subject data.
- Authorization must include purpose, data scope, operation, and subject boundary where relevant.
- Consumers must validate producer identity and event authenticity.
- Cross-service data access must use published contracts and least privilege.
- No consumer may bypass the source owner by reading its database directly.
- Privileged operations such as export, erasure, permission changes, and audit access require explicit actor authority and audit evidence under C-17/HOS-009.
- No secrets or sensitive source payloads in event headers, logs, or correlation IDs.

## 15. Versioning and compatibility

C-69 governs platform API versioning and breaking changes. HOS-010 requires each Human OS contract to define:

- contract identity and version;
- backward-compatible additive change policy;
- breaking-change detection and version transition;
- producer/consumer compatibility window;
- deprecation notice and migration plan;
- unknown-field and unknown-version behavior;
- schema validation and contract tests;
- compatibility evidence before rollout.

Event contracts require particular care because producers and consumers may be deployed independently. A consumer must not silently interpret an unknown event version as a known one.

## 16. Observability and verification

Integration claims must be classified separately:

| Verification level | What it proves | What it does not prove |
|---|---|---|
| Source inspected | Code contains a relevant capability at an exact revision | That it is configured or deployed |
| Configuration verified | Intended route/secret/endpoint/configuration is present | That the remote component is available or successful |
| Runtime verified | Component was observed running/available in a defined environment/window | That the full user journey works |
| Contract tested | Producer/consumer behavior matches the specified contract in test scope | Production reliability under all conditions |
| End-to-end verified | A defined flow was exercised across the actual components in a named environment | Universal correctness beyond tested cases |

Operational evidence should include, as applicable:
- contract and schema version;
- producer/consumer identity;
- correlation and idempotency references;
- run/release identity;
- permission epoch/reference without sensitive payload;
- terminal status and timestamps;
- receipt verification outcome;
- retry/reconciliation state;
- environment and deployed revision;
- test scope and known limitations.

Do not claim successful integration based only on a route, service registration, unit test, or queued message.

## 17. Failure semantics

| Failure | Contract behavior |
|---|---|
| Producer/source unavailable | Return unavailable; do not fabricate source data |
| Permission authority unavailable | Deny protected processing/handoff |
| Unknown permission version | Fail closed |
| Invalid/unknown contract version | Reject or quarantine according to explicit compatibility policy |
| Duplicate event/request | Idempotent no-duplicate behavior |
| Same idempotency key with different request | Reject as conflict |
| Consumer timeout | Preserve pending/unknown until reconciled |
| Event arrives out of order | Apply version/order guard; do not regress authoritative state |
| Source deletion/withdrawal event | Invalidate dependent eligibility and block current-use serving |
| Transport receipt missing or not durably queryable | Preserve EGRESS_OUTCOME_UNKNOWN; no new release identity retry; keep protected handoffs blocked for the affected scope |
| Adapter cannot enforce fence | Protected release disabled; withdrawal remains independently effective |
| Terminal-outcome commit unavailable after transport attempt | Preserve original attempt as EGRESS_OUTCOME_UNKNOWN; recover same attempt from durable receipt/equivalent evidence; do not claim terminal outcome persisted |
| TECO endpoint encountered | No implicit call; require separately approved boundary (none is defined here) |

## 18. Dependencies and downstream handoffs

| Document | HOS-010 dependency / output |
|---|---|
| HOS-003 — Domain Model & Ontology | Canonical semantic types and relationship constraints |
| HOS-004 — Evidence & Provenance | Evidence lineage, invalidation, egress/withdrawal ordering and receipt requirements |
| HOS-005 — Human Development Lifecycle | Lifecycle event and decision/action boundaries |
| HOS-006 — Engines Architecture | Producer/consumer ownership and logical input/output contracts |
| HOS-007 — Operations Research | OR run/result/status contract requirements |
| HOS-008 — UX/UI Detailed Architecture | User-visible pending, failure, permission, and result states |
| HOS-009 — Privacy, Consent & Governance | Permission authority, retention, deletion, audit, and operator policy |
| HOS-011 — Architecture Decision Records | Records material integration, ordering, trust-boundary, and unresolved-ownership decisions; HOS-010 owns contract acceptance criteria and HOS-012 governs release evidence |

## 19. Unresolved decisions

| ID | Decision | Why unresolved | Owner / next step |
|---|---|---|---|
| API-01 | Authoritative Life permission source and API | C-17 Identity ownership and LifeConsent inventory require reconciliation | HOS-009/platform owner |
| API-02 | Actual service/component ownership for each logical capability | HOS-006 is conceptual; current topology needs exact-revision audit | Architecture review |
| API-03 | Final event delivery model and ordering scope | No broker/transport selected | Engineering design after approval |
| API-04 | Idempotency key scope and retention for each operation class | Depends on side-effect and platform C-69 rules | Contract-level ADR |
| API-05 | Transport adapter receipt and cancellation capabilities | Must be proven for selected adapter | Security/transport technical review |
| API-06 | Recovery owner, retry/backoff, timeout, alerting, escalation | Operational ownership not assigned | HOS-009 operations owner |
| API-07 | Exact API routes and wire schemas | Deliberately deferred until contract owners approve | Separate implementation specification |
| API-08 | Event retention and replay policy | Depends on purpose, data class, and C-17 | HOS-009 |
| API-09 | Audit sink outage policy per operation | Risk varies by operation | Governance/security |
| API-10 | Runtime topology and deployment boundaries | Not authorized by this document | Separate architecture decision |
| API-11 | Contract compatibility and rollout windows | Requires release/operations decision | Engineering owner |
| API-12 | TECO boundary, if ever needed | No integration is currently authorized | Separate owner decision; default is no dependency |

## 20. Risks and mitigations

| Risk | Consequence | Mitigation |
|---|---|---|
| Direct cross-service data access | Ownership and privacy bypass | Published contracts only |
| Queue acknowledgement treated as completion | False success state | Separate accepted, completed, and egress outcomes |
| Stale permission cache | Unauthorized processing | Authoritative checks and fencing epochs |
| Event reordering restores deleted/withdrawn data | Eligibility regression | Monotonic version/order checks |
| Retry duplicates an action | Duplicate external effect | Idempotency and stable attempt identity |
| Adapter lacks durable/queryable verifiable receipt or equivalent recovery contract | Unresolvable egress ambiguity | Disable protected release on that adapter |
| Withdrawal waits for reconciliation | User right delayed | Immediate independent fence and acknowledgement |
| API version drift | Producer/consumer incompatibility | C-69 versioning and contract tests |
| Logs expose sensitive content | Privacy breach | Content-free observability and access controls |
| Integration claimed from code alone | False production assurance | Layered verification evidence |

## 21. Acceptance criteria for HOS-010

HOS-010 is ready for owner review only when:

- [ ] Every logical interface has a producer, consumer, owner, purpose, and data classification.
- [ ] Source-of-truth ownership is explicit and direct cross-service DB access is prohibited.
- [ ] C-69 API governance is preserved.
- [ ] Authentication and purpose-scoped authorization are distinct.
- [ ] Permission evaluation is current and fail-closed when unknown.
- [ ] Source lifecycle and derived-result invalidation contracts are explicit.
- [ ] Event identity, schema version, ordering scope, duplicate handling, and replay behavior are specified.
- [ ] Idempotency rules prevent duplicate decisions, actions, and external effects.
- [ ] Timeout, cancellation, retry, and reconciliation semantics preserve unknown outcomes.
- [ ] Withdrawal fencing and acknowledgement are immediate and independent of prior-egress reconciliation.
- [ ] Transport acceptance receipts (or equivalent recovery evidence) are durable, queryable, verifiable, idempotently correlatable, and bound to the exact release attempt, permission scope, and fencing epoch.
- [ ] Final fencing validation, transport boundary acceptance/rejection, and durable terminal-outcome commit are serialized by the same logical ordering authority for resolved handoffs.
- [ ] Crash recovery reconciles the original attempt under the same ordering authority and never creates a replacement release identity while the prior outcome is unresolved.
- [ ] Actual boundary-event ordering proof is represented separately from later durable reconciliation-commit chronology.
- [ ] Audit/recovery metadata includes all event-kind and reconciliation-state values, durable authority commit sequence, distinct boundary-order proof, opaque run/attempt references, and receipt or unresolved-outcome reference.
- [ ] Initial eligibility/fencing tokens are explicitly provisional, scope-bound, propagated through processing, and revalidated by the same ordering authority at the final Server Egress Boundary.
- [ ] A withdrawal fence that wins before transport acceptance invalidates the token, cancels/suppresses queued work, and prevents protected bytes from crossing the boundary.
- [ ] HOS-009 in-flight states and authority/adapter/cancellation failures map to explicit integration outcomes and evidence.
- [ ] All HOS-004 §10.3 concurrency cases (a)–(m) have distinct acceptance outcomes and evidence expectations.
- [ ] An adapter unable to enforce the fence/receipt contract cannot perform protected release.
- [ ] Observability distinguishes source, configuration, runtime, contract, and end-to-end verification.
- [ ] TECO remains independent unless a separate explicit decision authorizes a boundary.
- [ ] Unresolved ownership and operational decisions have named owners before implementation.
- [ ] No implementation authorization is implied.

## 22. Approval record

**Document:** HOS-010  
**Version:** 0.5  
**Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
**Governance State:** Pending Explicit Owner Approval  
**Implementation Authorization:** None

- [ ] Ownership and logical contract inventory accepted.
- [ ] Permission, source lifecycle, and invalidation contracts accepted.
- [ ] Idempotency, ordering, retry, and failure semantics accepted.
- [ ] Egress/withdrawal and transport receipt contract accepted.
- [ ] Serialized terminal-outcome commit, durable/queryable receipt, and same-attempt recovery contract accepted.
- [ ] Boundary-event ordering proof is distinguished from reconciliation-commit chronology.
- [ ] C-69 alignment and verification levels accepted.
- [ ] Operational owners and unresolved decisions assigned.
- [ ] HOS-008 UX and HOS-011 decision-record handoffs accepted; HOS-012 verification-evidence gate acknowledged.

**Authorization boundary:** Approval of HOS-010 accepts a technology-neutral integration contract architecture only. It does not authorize endpoint creation, event broker changes, service/database changes, transport adapter implementation, frontend changes, deployment, or TECO integration. Any implementation requires separate wire-level specifications, security review, and explicit authorization.

## Source baseline correction — 2026-12-09

The HOS-007 source baseline reference is corrected from v0.3 to current v0.4. This is a non-normative source-reference correction only; no OR formulation, solver semantics, or integration contract is changed. It does not approve HOS-007 or authorize implementation.
