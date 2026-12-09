# TEC Life — Human OS Engines Architecture

> **Document ID:** HOS-006  
> **Version:** 0.1  
> **Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
> **Governance State:** Pending Explicit Owner Approval  
> **Date:** 2026-12-09  
> **Implementation Authorization:** None

## 1. Purpose

HOS-006 defines the logical responsibilities, boundaries, inputs, outputs, and failure behavior of the analytical and workflow capabilities that may support TEC Life Human OS.

It translates the HOS-003 ontology, HOS-004 evidence/provenance rules, HOS-005 lifecycle, and HOS-009 privacy constraints into a technology-neutral engine architecture. It does not prescribe one engine per service, create new database ownership, or authorize implementation.

## 2. Scope and non-goals

### In scope
- Engine/capability responsibility boundaries.
- Separation of deterministic computation, AI-assisted candidate generation, mathematical optimization, human choice, and execution.
- Inputs, outputs, preconditions, provenance, and failure behavior.
- Reuse boundaries for existing TEC Life capabilities.
- Cross-cutting privacy, consent, invalidation, and observability requirements.
- Handoffs to HOS-007 OR, HOS-008 UX, HOS-010 integration, HOS-011 architecture decisions, and HOS-012 change/release verification.

### Out of scope
- Physical microservice topology, deployment, queues, databases, and API endpoints.
- A mandatory engine inventory or one-engine-per-domain design.
- Specific model/provider selection, prompts, or routing configuration.
- Detailed mathematical formulations and solver selection; HOS-007 owns these.
- Detailed user journeys and screen layouts; HOS-008 owns these.
- Transport adapter implementation; HOS-004/HOS-010 own the relevant contracts.
- Claims of deployed/runtime behavior not supported by exact-revision evidence.

## 3. Architectural basis

HOS-002 defines six operational responsibility layers:

1. Life Core.
2. Evidence.
3. Understanding.
4. Development.
5. Review & Choice.
6. Execution & Follow-up.

These are conceptual responsibility boundaries, not six required services, tables, or navigation destinations.

HOS-003 defines the canonical concepts and explicitly states that logical concepts and relationships do not imply persistence structures. HOS-004 defines evidence lineage, Analysis Run semantics, eligibility, invalidation, and transport/withdrawal ordering. HOS-005 defines the human-development lifecycle. HOS-009 defines privacy and permission policy.

HOS-002's inspected Pattern and Friction implementations are narrow application capabilities. They are not proof that a complete generalized Human OS engine platform exists.

## 4. Governing architecture rules

1. Existing Life Core capabilities remain the source of truth for their owned records.
2. A logical engine is a responsibility, not necessarily a process, service, package, table, or queue.
3. Pure computation should remain pure where practical; persistence and orchestration are separate responsibilities.
4. Every derived output must identify its input lineage, method/version, scope, and eligibility state as required by HOS-004.
5. No engine may bypass HOS-009 permission evaluation or source invalidation.
6. Unknown, insufficient, stale, conflicting, and unavailable remain distinct conditions.
7. AI may generate candidate interpretations or proposals; it cannot verify its own output or make a Human Decision.
8. Deterministic rules must not be described as scientific validation of a broad human theory.
9. Mathematical solver outputs must come from an executed, identified solver and a defined mathematical model.
10. Human choice remains explicit; no proposal automatically becomes a decision or external action.
11. A result cannot be served as currently eligible if authoritative permission/invalidation state is unknown.
12. TEC Life OR remains bounded to Life use cases and independent from TECO Decision Core.
13. A route, module, event, or service registration does not prove configured or end-to-end integration.
14. No engine may turn a temporary observation into a permanent identity label.
15. No engine may preserve deleted source content through a derived copy.

## 5. Capability architecture

### 5.1 Layer 1 — Life Core and source ownership

**Responsibility:** Own user-controlled source records and product state, including existing goals, progress, measurements, skills, journey, memory, preferences, budget, consent, and audit capabilities where verified.

**Inputs:** Explicit user actions and authorized application records.

**Outputs:** Authoritative source records or references; lifecycle/eligibility changes; user-controlled state.

**Rules:**
- Existing domain ownership is preserved.
- Human OS consumes source references rather than duplicating source payloads.
- A record is not evidence of a conclusion merely because it exists.
- The exact owner and source revision must be reverified before implementation.

**Failure behavior:** If the source cannot be resolved or its current eligibility cannot be verified, downstream protected processing excludes it.

### 5.2 Layer 2 — Evidence and provenance capability

**Responsibility:** Resolve source references, determine eligibility, construct input manifests, preserve Analysis Run lineage, and associate output statements with their input evidence assessments.

**Inputs:** Source references, purpose/scope, permission decisions, method/version, relevant time/context.

**Outputs:** Eligible input manifest, Analysis Run record, derived-statement lineage, evidence assessments, traceability/reproducibility/display-eligibility dimensions.

**Rules:**
- HOS-004 is authoritative for operational provenance semantics.
- Input lineage and run-produced assessment are distinct.
- A missing assessment is not contradiction or non-support.
- Do not claim reproducibility without reconstructable inputs and method/configuration.
- Do not infer source independence from repeated records.

**Failure behavior:** Missing source, unknown permission, incomplete lineage, or unresolved eligibility prevents the affected protected analysis or causes an explicitly qualified result under an approved method.

### 5.3 Layer 3 — Understanding capabilities

Understanding may include several bounded capabilities. These are logical responsibilities and may share an implementation where appropriate.

#### Observation capability

Produces bounded descriptions from eligible sources using an identified method, period, and context.

- Must expose source lineage and method/version.
- Must distinguish direct records from computed summaries.
- Must not produce identity labels or causal claims by default.

#### Pattern capability

Assesses candidate recurrence across sufficiently independent observations.

- Requires method-specific independence rules.
- Must preserve contradictory evidence and scope.
- Existing Pattern Engine rules remain narrow; their thresholds are not universal.
- No universal Pattern threshold or lifecycle state machine is adopted.

#### Interpretation capability

Generates or organizes possible explanations for bounded observations/patterns.

- Must support competing interpretations.
- Must expose limitations and counter-evidence.
- AI-generated candidates remain proposed interpretations.
- User acceptance does not establish objective truth.

**Failure behavior for Understanding:** If evidence is insufficient, conflicting, stale, or unavailable, the capability returns that condition or withholds the conclusion. It must not fabricate a confident explanation to fill a UI slot.

### 5.4 Layer 4 — Development capability

**Responsibility:** Convert a reviewed understanding or user-declared goal into optional Development Proposals, experiments, or candidate next steps.

**Inputs:** Eligible observations/interpretations, user-controlled goals, constraints, and method limitations.

**Outputs:** Proposal with rationale, assumptions, expected outcome, evaluation criteria where practical, effort/risk/reversibility information.

**Rules:**
- A proposal is not a diagnosis, fact, obligation, or decision.
- A proposal must identify its evidence/goal basis.
- An experiment must define its intended outcome and evaluation criteria before execution where practical.
- The person may accept, modify, defer, reject, or create an alternative.
- No reminder or follow-up operation occurs without applicable permission.

**Failure behavior:** If no sufficiently supported or relevant proposal can be produced, return no proposal or a clear insufficiency state. Do not invent a proposal to meet a quota.

### 5.5 Layer 5 — Review and Choice capability

**Responsibility:** Present evidence, interpretation, uncertainty, and proposals for explicit human consideration and record the person's choice.

**Inputs:** Proposal/interpretation, source/evidence explanation, limitations, consequence information, user context.

**Outputs:** Review context and attributable Human Decision where the person acts.

**Rules:**
- Review is not itself consent to persist or execute a decision.
- A system recommendation is never a Human Decision.
- Acceptance, modification, deferral, rejection, and user-authored alternatives remain distinguishable.
- Permission to process data and choice to accept a proposal are separate controls.
- External execution may require an additional authorization.

**Failure behavior:** If the user has not made an explicit choice, the system records no Human Decision. Timeout, dismissal, or silence is not acceptance.

### 5.6 Layer 6 — Execution and Follow-up capability

**Responsibility:** Coordinate only separately authorized actions and record reported/observed outcomes and user-authored reflections.

**Inputs:** Selected Step, execution authorization, relevant constraints, and applicable permission.

**Outputs:** Action record, Outcome reference, Reflection, and follow-up reference where available.

**Rules:**
- Selected Step does not prove execution.
- Reminder delivery does not prove action.
- Action does not prove intended outcome.
- Outcome following an action does not prove causation.
- User reflection must be user-authored or explicitly confirmed.
- External effects require a clear consequence and confirmation boundary.
- Follow-up may be absent; the system must not fabricate completion.

**Failure behavior:** If execution authorization is absent, no external action is taken. If outcome evidence is unavailable, outcome remains unknown/unavailable.

## 6. Cross-cutting capabilities

| Capability | Responsibility | Boundary |
|---|---|---|
| Consent and eligibility | Authoritative permission evaluation and processing eligibility | HOS-009 defines policy; HOS-010 defines integration contract |
| Provenance and invalidation | Input lineage, method traceability, dependency invalidation | HOS-004 defines architecture |
| AI orchestration | Candidate generation, language understanding, summarization | Cannot grant consent, verify its own output, decide for the person, or bypass deterministic gates |
| OR solver capability | Mathematical optimization for bounded Life planning problems | HOS-007 owns mathematical model; not TECO Decision Core |
| Audit and observability | Minimum control and operational evidence | Must not log source content; HOS-009 governs audit policy |
| UX presentation | Make evidence, uncertainty, choices, and permissions understandable | HOS-008 owns detailed UX architecture |

These capabilities may be implemented within existing modules or services. Their presence in this architecture does not imply a new runtime component.

## 7. Engine responsibility matrix

| Capability | Primary input | Output | Computation class | Persistence implication |
|---|---|---|---|---|
| Life Core source ownership | User/application actions | Source records | Domain operations | Existing owning records; no duplicate Human OS store |
| Evidence/provenance | Eligible source references and method | Run lineage and assessment | Deterministic orchestration + recorded metadata | Logical records required by HOS-004; physical model deferred |
| Observation | Eligible source manifest | Bounded description | Deterministic/rule-based or validated method | Output may be transient or retained under policy |
| Pattern | Independent observations | Scoped recurrence candidate | Method-specific computation | No persistent Pattern entity implied |
| Interpretation | Observations, patterns, evidence | Competing possible explanations | AI-assisted and/or deterministic reasoning | Must retain provenance if persisted |
| Development | Reviewed understanding and user goal | Optional proposal | Rules, templates, AI assistance | Proposal persistence only if approved and necessary |
| OR solver | Formal variables, objective, constraints | Feasible solution, infeasibility, or solver status | Executed mathematical solver | Solver inputs/results subject to consent and provenance |
| Review/choice | Proposal and explanation | Explicit Human Decision | Human action | Record only after explicit user action |
| Execution/follow-up | Selected Step and authorization | Action/outcome/reflection references | Workflow + user/system events | Existing ownership preferred; no automatic new service |

## 8. AI and deterministic responsibility boundary

AI may:
- normalize user language while preserving original source references;
- propose candidate observations or interpretations;
- identify possible missing context or conflicting statements;
- explain a solver result using the actual solver output;
- draft an optional proposal for user review.

AI must not:
- declare a source verified solely because a model said so;
- assign consent or infer permission;
- convert an inferred intention into a declaration;
- independently decide evidence eligibility;
- fabricate timestamps, source references, or outcomes;
- silently resolve material contradictions;
- turn a proposal into a Human Decision;
- authorize external execution;
- claim a solver ran when only a language model generated a suggestion;
- claim causal proof from temporal sequence.

Trusted application logic and authorized domain owners must enforce permission, eligibility, provenance, lifecycle transitions, and execution authorization. Model/provider selection does not change these rules.

## 9. Input/output contract minimums

HOS-006 defines logical contract fields only. HOS-010 owns wire-level API/event schemas.

Every engine invocation should be able to identify, as applicable:

- invocation/run identity;
- requesting actor and authorized purpose;
- source/evidence reference manifest;
- permission/eligibility decision and version/fencing context;
- method identifier and version;
- relevant time window and context;
- input completeness and known limitations;
- output semantic type;
- output provenance and assessment references;
- traceability, reproducibility, and historical display eligibility as separate dimensions;
- status: completed, partial, insufficient, unknown, unavailable, failed, or not applicable as semantically appropriate;
- invalidation/reassessment trigger where applicable.

Do not convert this conceptual list directly into an API payload or database schema without HOS-010 and separate implementation approval.

## 10. Failure, degradation, and invalidation

| Failure condition | Required behavior |
|---|---|
| Permission absent/unknown | Exclude input; deny protected processing |
| Source unavailable | Do not infer source content |
| Lineage incomplete | Do not claim complete provenance |
| Duplicate origin | Do not count as independent evidence |
| Independence unknown | Preserve unknown; apply conservative method-specific rule |
| Evidence insufficient | Return insufficient/no conclusion |
| Evidence stale | Apply method-specific rule; do not call it false |
| Sources conflict | Preserve conflict and qualify or withhold output |
| AI provider unavailable | Use only an explicitly approved equivalent path; no privacy downgrade |
| Solver not executed | Do not present a mathematical solution |
| Solver infeasible | Return infeasibility and relevant constraints; do not fabricate a feasible answer |
| Human choice absent | No Human Decision and no action |
| Execution authorization absent | Do not execute |
| Source withdrawn/deleted | Apply HOS-004 invalidation and HOS-009 policy |
| Invalidation authority unavailable | Do not serve affected output as currently eligible |
| Withdrawal during ambiguous egress | Fence immediately; keep prior attempt unknown; no new protected handoffs |
| Method version changed | Mark reassessment requirement; do not silently overwrite history |

## 11. Existing capability reuse and verification limits

HOS-002 identifies existing Life capabilities for goals, progress, measurements, skills, journey records, memory, preferences, consent, audit, conversations, budget, Pattern, Friction, and عدسة.

The architecture adopts a reuse-first rule:

- Do not create a parallel Goal, Memory, Consent, Audit, or Progress store without a proven gap and approved ownership decision.
- Existing Pattern and Friction logic remains bounded to inspected behavior and must not be generalized without validation.
- Existing observation/application contracts do not prove full provenance or persistence.
- LifeConsent's authoritative role must be reconciled with C-17 and HOS-009.
- Source-code presence does not establish deployed runtime or end-to-end operation.

Before any implementation decision, re-fetch exact source revisions and record SHA, inspection date, verification scope, and deployment evidence where relevant. HOS-002/HOS-004 verification registers remain the source for current claim limitations.

## 12. Security, privacy, and operational constraints

- Every engine that reads personal data must enforce the applicable purpose and permission scope.
- Derived outputs inherit restrictions from their input sources and method.
- No engine may use a derived copy to bypass source deletion or withdrawal.
- Sensitive payloads must not appear in application logs, traces, analytics, or provider metadata.
- Cross-service access must use approved contracts; no direct database access across service ownership boundaries.
- Engine invocation and result delivery must be idempotent where retries are possible; exact semantics belong to HOS-010.
- A timeout or worker retry must not create duplicate Human Decisions or duplicate external actions.
- An unresolved egress attempt must not be retried under a new release identity until the original attempt is reconciled under HOS-004/HOS-010.
- Operational telemetry must distinguish code capability, configured route, runtime availability, and verified end-to-end behavior.

## 13. Dependencies and handoffs

| Document | HOS-006 dependency / output |
|---|---|
| HOS-003 — Domain Model & Ontology | Consumes canonical semantic types and relationship boundaries |
| HOS-004 — Evidence & Provenance | Consumes lineage, eligibility, assessment, and invalidation semantics |
| HOS-005 — Human Development Model & Lifecycle | Consumes lifecycle transitions, user-choice boundaries, and correction semantics |
| HOS-007 — Operations Research Architecture | Provides solver integration boundary and engine ownership |
| HOS-008 — UX/UI Detailed Architecture | Provides user-facing capability/state descriptions without internal service assumptions |
| HOS-009 — Privacy, Consent & Governance | Enforces permission, retention, deletion, audit, and operator policy |
| HOS-010 — System Integration & API Contracts | Provides component ownership and logical input/output contracts |
| HOS-011 — Architecture Decision Records | Records material engine-boundary, method, and unresolved-ownership decisions |

## 14. Unresolved decisions

| ID | Decision | Why unresolved | Owner / next step |
|---|---|---|---|
| EN-01 | Which logical capabilities should remain in existing modules versus new packages? | Requires current code ownership audit and runtime constraints | Architecture review after approval |
| EN-02 | Whether any engine output must be persisted | Depends on product purpose, retention, and user value | HOS-009 and data-owner review |
| EN-03 | Method-specific independence rules | Different sources and questions require different rules | HOS-006 method specification owner; verification evidence under HOS-012 |
| EN-04 | Pattern lifecycle and freshness rules | No universal thresholds adopted | Per-method specification and validation |
| EN-05 | Which interpretation tasks require AI | Must justify necessity, privacy, cost, and user value | Product/AI architecture review |
| EN-06 | Exact OR solver integration boundary | Mathematical model and solver are not selected | HOS-007 |
| EN-07 | Retry/idempotency boundaries for asynchronous work | Depends on interfaces and side effects | HOS-010 |
| EN-08 | Authoritative permission service for Life | C-17 and current Life inventory require reconciliation | HOS-009 and platform owner |
| EN-09 | Which results are retained versus transient | Retention and deletion consequences unresolved | HOS-009 |
| EN-10 | Operational SLOs and recovery ownership | Requires operations decision and evidence | HOS-010, accountable operations owner (TBD), and HOS-011 ADR where architecture changes |

## 15. Risks and mitigations

| Risk | Consequence | Mitigation |
|---|---|---|
| One engine per concept | Unnecessary service and operational complexity | Logical capabilities first; deployment topology deferred |
| Duplicate source ownership | Conflicting records and deletion gaps | Reuse Life Core and reference sources |
| AI becomes authority | Unsupported or unsafe personal conclusions | Deterministic permission/provenance gates and explicit human choice |
| Existing narrow rules generalized | False claims of scientific validity | Scope and validate each method independently |
| OR confused with TECO | Product and runtime boundary violation | Explicit Life-only scope and no shared dependency |
| Invalidation treated as eventual-only | Stale/ineligible output remains visible | Serving-time eligibility check |
| Retry duplicates side effects | Duplicate actions or egress | HOS-010 idempotency and release identity contract |
| Internal architecture leaks into UX | Confusing mandatory navigation | HOS-008 task-based presentation |

## 16. Acceptance criteria for HOS-006

HOS-006 is ready for owner review only when:

- [ ] Six operational layers are mapped to logical responsibilities without implying six services.
- [ ] Each capability has a bounded responsibility, input, output, and failure behavior.
- [ ] Deterministic computation, AI-assisted candidate generation, OR solving, human choice, and execution are separate.
- [ ] Existing Life Core ownership is reused and duplication is explicitly justified or rejected.
- [ ] Pattern/Friction implementations are bounded by inspected behavior and validation evidence.
- [ ] Every derived output preserves HOS-004 provenance and eligibility requirements.
- [ ] HOS-009 permission and invalidation requirements apply across all capabilities.
- [ ] Unknown, insufficient, stale, conflicting, unavailable, and failed states remain distinct.
- [ ] AI cannot verify itself, grant consent, make Human Decisions, or authorize actions.
- [ ] OR is bounded to TEC Life and does not couple to TECO.
- [ ] No service, table, API, queue, provider, or deployment is implied by a logical capability.
- [ ] Handoffs to HOS-007/008/010/011 are explicit.
- [ ] No implementation authorization is implied.

## 17. Approval record

**Document:** HOS-006  
**Version:** 0.1  
**Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
**Governance State:** Pending Explicit Owner Approval  
**Implementation Authorization:** None

- [ ] Capability boundaries and six-layer mapping accepted.
- [ ] AI/deterministic/solver/human/execution boundaries accepted.
- [ ] Reuse and verification constraints accepted.
- [ ] Privacy, provenance, failure, and invalidation rules accepted.
- [ ] Unresolved decisions and downstream handoffs accepted.

**Authorization boundary:** Approval of HOS-006 accepts a logical engine architecture only. It does not authorize new services, packages, database/schema changes, APIs, queues, AI-provider changes, frontend implementation, deployment, or TECO changes. Any implementation requires separate technical specifications and explicit authorization.
