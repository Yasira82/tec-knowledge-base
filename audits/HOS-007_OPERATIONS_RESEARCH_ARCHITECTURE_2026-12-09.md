# TEC Life — Operations Research Architecture

> **Document ID:** HOS-007  
> **Version:** 0.5  
> **Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
> **Governance State:** Pending Explicit Owner Approval  
> **Date:** 2026-12-11  
> **Implementation Authorization:** None

## 1. Purpose

HOS-007 defines the bounded Operations Research (OR) capability proposed for TEC Life planning and resource-allocation use cases. It specifies how a natural-language problem is converted into a formal mathematical model, how constraints and objectives are handled, what solver outcomes mean, and how results return to human review and choice.

OR is a proposed analytical capability within TEC Life. It is not an existing verified deployed service and is not TECO Decision Core.

## 2. Scope and boundaries

### In scope
- Eligible classes of Life planning and resource-allocation problems.
- Problem definition and mathematical formulation requirements.
- Decision variables, objectives, hard constraints, soft preferences, units, and assumptions.
- Feasibility, infeasibility, insufficient input, unknown data, solver limits, and approximation semantics.
- Solver evaluation and proof-of-concept criteria.
- Explanation and human-choice boundaries.
- Privacy, provenance, and operational handoffs.

### Out of scope
- General-purpose decision intelligence or domain-agnostic decision ranking.
- TECO Decision Core functionality, code, database, APIs, or runtime dependencies.
- Automatic execution of a solver recommendation.
- Selecting a production solver or deployment platform in this document.
- Claiming optimization quality without an executed solver and validation evidence.
- Clinical, psychological, or moral scoring of a person.
- Universal causal inference.

## 3. Authority and source basis

| Source | Role |
|---|---|
| HOS-002 v0.5 | Defines OR as a proposed Life capability and identifies candidate methods/use cases |
| HOS-003 v0.4 | Defines Goal, Context, constraints, Human Decision, Action, and Outcome semantics |
| HOS-004 v0.6 | Defines evidence lineage, source eligibility, method traceability, and invalidation |
| HOS-005 v0.3 | Defines the human-development lifecycle and explicit choice boundary |
| HOS-006 v0.2 | Defines the OR solver as a bounded capability separate from AI reasoning and human choice |
| HOS-009 v0.3 | Defines permission, retention, deletion, and operator governance constraints |

All upstream HOS documents are drafts pending explicit owner approval. HOS-007 is a proposed specification and must be reconciled if an upstream baseline changes.

## 4. Product boundary

TEC Life OR exists to support bounded planning questions such as allocation, scheduling, and comparison of alternatives within a person's declared goals and constraints.

It does not:
- become a universal decision platform;
- create or rank a person's values on their behalf;
- decide which life goal is morally or objectively superior;
- infer consent or authorization;
- make a Human Decision;
- execute external actions;
- share a database, runtime dependency, or decision engine with TECO.

The conceptual flow is:

`User-declared goal/problem → Context and constraints → Formal model → Executed solver → Result validation and explanation → Human review and choice → Separately authorized action → Outcome/follow-up`

Each transition is explicit. A natural-language suggestion is not a solver result, and a solver result is not a human decision.

## 5. Eligible problem classes

Candidate problem classes, subject to product-owner approval and a bounded use case:

| Class | Example question | Candidate method family | Key modeling risk |
|---|---|---|---|
| Time allocation | How can available time be allocated across selected activities and constraints? | Linear/integer programming, goal programming | Invented capacity or unrealistic time estimates |
| Resource allocation | How can a finite declared resource be distributed among chosen goals? | Linear/integer programming, multi-objective optimization | Treating preferences as hard constraints without consent |
| Scheduling | Which feasible sequence fits declared availability and dependencies? | Scheduling, constraint programming | Missing duration, deadline, or dependency data |
| Alternative comparison | Which feasible alternatives best match explicitly selected criteria? | Multi-criteria decision analysis | Hidden weights or presenting a ranking as objective truth |
| Scenario exploration | How do outcomes vary under explicitly stated assumptions? | Simulation | Simulated outcomes mistaken for evidence or prediction |

The Product Owner selected **Goal and Time Allocation** as the first bounded TEC Life OR PoC candidate on 2026-12-11. This is a candidate-selection decision only; it does not approve the mathematical formulation, appoint an independent reviewer, select a solver, authorize a PoC execution, or authorize implementation/production use.

## 6. Problem formulation contract

An OR request must be formalized before solver execution. Minimum logical fields:

| Element | Required definition |
|---|---|
| Problem identity | Stable request/run identity and version |
| Decision question | Exact bounded question the model is intended to answer |
| Decision authority | User or authorized product context that requested the analysis |
| Scope | Included goals, activities, resources, period, and excluded areas |
| Decision variables | What the solver is allowed to choose |
| Domains | Valid range/type/unit for each variable |
| Objective(s) | Explicitly selected quantity or quantities to optimize |
| Hard constraints | Conditions that must be satisfied for a feasible solution |
| Soft preferences | Desirable conditions that may be traded off if the user permits |
| Parameters | Input values with source, time, unit, and permission basis |
| Assumptions | Explicit modeling assumptions and their rationale |
| Missing data | Unknown, insufficient, stale, conflicting, or unavailable inputs |
| Method | Model formulation and solver/method version |
| Limits | Time, size, precision, and termination limits |
| Result interpretation | Meaning and limitations of each solver status |

The model must be inspectable by a qualified reviewer. An LLM may help translate a request into a candidate formulation, but trusted application logic and a human-approved specification must validate variables, units, constraints, and objective semantics before execution.

## 7. Decision variables, objectives, and constraints

### 7.1 Decision variables

A decision variable represents a choice the solver may make within the approved problem boundary. It must have:

- a precise meaning;
- a domain (continuous, integer, binary, categorical, or another explicitly supported form);
- a unit or declared dimension where applicable;
- a scope and time horizon;
- a clear explanation that it is a model variable, not a fact about the person.

The solver must not introduce variables that represent sensitive personal attributes or inferred traits unless a separate necessity, privacy, and validity review explicitly authorizes them. Default design should avoid them.

### 7.2 Objectives

An objective states what the model is optimizing. It must be selected or explicitly accepted by the user for the problem at hand.

For multiple objectives, the specification must explain:
- whether objectives are prioritized lexicographically, combined through explicit weights, or handled by a Pareto/frontier approach;
- who selected the weights/priorities;
- how units and scales are normalized;
- how trade-offs are explained;
- how sensitivity to weights is reported.

No hidden objective weights are permitted. A model must not silently optimize engagement, retention, revenue, or provider cost when the user asked for a personal planning result.

### 7.3 Hard constraints

Hard constraints define feasibility. Examples may include user-declared availability, fixed deadlines, resource limits, or explicit exclusions.

Rules:
- A hard constraint must have an identifiable source or explicit user declaration.
- Its unit, scope, and validity period must be defined.
- A hard constraint cannot be silently relaxed to manufacture a solution.
- If a required value is unknown, the model cannot treat it as satisfied.
- Relaxing a hard constraint requires explicit user review and a new formulation/version.

### 7.4 Soft preferences

Soft preferences express desirable conditions that may be traded off. They must not be presented as non-negotiable constraints.

Rules:
- The person must be able to understand material trade-offs.
- Preference weights or priority order must be explicit and attributable.
- Unknown preference values remain unknown; they are not assigned a favorable default.
- A preference must not be inferred from prior behavior and treated as a declared value without confirmation.

## 8. Data eligibility and provenance

Every model input must be eligible for the stated purpose under HOS-009 and traceable under HOS-004.

Minimum input metadata:
- source reference and owning domain;
- value, unit, and relevant period where permitted;
- declared/observed/derived provenance class;
- permission/eligibility state and version;
- freshness or validity rule for that parameter;
- transformation/normalization method and version;
- missingness/conflict status;
- whether the value is user-editable or system-derived.

Requirements:
- Do not copy source content into a model artifact to bypass deletion/withdrawal.
- Do not use stale values as current facts without an approved method rule.
- Do not resolve conflicting values silently.
- Do not treat a solver's internally generated value as user evidence.
- If a source becomes ineligible, dependent model inputs and results must be invalidated, recomputed, or qualified under HOS-004/HOS-009.
- Simulation output remains simulated output and must not be added to evidence as if it were an observed outcome.

## 9. Model validation before solver execution

A model is not ready to run until the following checks pass:

1. The decision question is bounded and understandable.
2. Decision variables and domains are complete.
3. Units are consistent or conversion rules are explicit.
4. Every hard constraint is sourced or explicitly declared.
5. Objective(s) and trade-offs are explicit.
6. Required inputs are eligible and sufficiently complete.
7. Unknown/conflicting/stale inputs have an explicit handling rule.
8. Model assumptions are visible and reviewable.
9. The formulation does not exceed the user's requested scope.
10. The model version and solver configuration are recorded.

If any required check fails, return an input/model validation state. Do not run a partially defined model and present its output as a reliable recommendation.

## 10. Solver outcomes and semantics

The system must distinguish at least the following result classes:

| Result status | Meaning | Required interpretation |
|---|---|---|
| `OPTIMAL` | Solver established an optimum for the exact model under declared tolerances | Best result for this formulation only; not universally best for the person |
| `FEASIBLE_NOT_PROVEN_OPTIMAL` | A feasible incumbent exists, but optimality is not proven | Present only after independent validation of the incumbent and disclose the optimality limitation |
| `INFEASIBLE` | No solution satisfies the encoded hard constraints | Inspect the formulation/constraints; do not infer that the real-world goal is impossible |
| `INSUFFICIENT_INPUT` | Required inputs are missing, unknown, or unsupported | No allocation or solver conclusion |
| `INVALID_FORMULATION` | Structural, unit, domain, or semantic validation failed | Correct the formulation before execution |
| `UNBOUNDED` | Objective can improve without a finite bound | Treat as a model defect or missing-bound condition; no recommendation |
| `TIMEOUT` | Solver stopped before a conclusive status | Not infeasible. Return `FEASIBLE_NOT_PROVEN_OPTIMAL` only when a feasible incumbent is supplied and independently validated; otherwise return `TIMEOUT` with no allocation |
| `CANCELLED` | Run was cancelled before a valid terminal result | No allocation unless a separately validated incumbent is explicitly supported by the contract |
| `APPROXIMATE_NOT_ALLOWED` | Only approximate/heuristic output is available while exact P0 output is required | Reject the approximation; do not present it as an approved result |
| `ERROR` | Solver/runtime failed to produce a valid result | No result; retry only under an approved idempotent run contract |

A solver status must be bound to the exact model and solver version. A solver response alone does not establish that the model correctly represents the user's real-world situation.

## 11. Result verification and explanation

Before presenting a result:

- validate that the returned values satisfy the encoded hard constraints within the documented solver tolerances;
- independently check units, ranges, and business/domain invariants;
- identify which constraints are binding or materially shape the result where the method supports it;
- disclose objective values, trade-offs, and assumptions in understandable terms;
- distinguish optimality from feasibility;
- show material sensitivity to uncertain parameters or objective weights where appropriate;
- state what was not modeled;
- preserve the exact model/solver version and input lineage;
- avoid unsupported causal or predictive claims.

An explanation must not imply that a mathematically valid solution is automatically practical, desirable, safe, or accepted by the person.

## 12. Human review and action boundary

The OR result is an analytical artifact, not a Human Decision.

The user must be able to:
- inspect the question and scope;
- understand material inputs and constraints;
- correct user-controlled inputs;
- inspect assumptions and uncertainty;
- compare alternatives where supported;
- reject or ignore the result;
- modify objectives/preferences and request a new run;
- choose a different option.

The system must not:
- automatically change a goal or schedule;
- execute a payment, purchase, message, booking, or other external action;
- create a commitment or reminder without applicable permission;
- record a Human Decision without an explicit user action.

Where an action has external consequences, a separate confirmation and execution authorization is required. HOS-010 defines the interface contract; HOS-008 defines the user journey and interaction states.

## 13. Failure and uncertainty behavior

| Condition | Required behavior |
|---|---|
| Required input unknown | Do not treat it as satisfied; return insufficient input or request user clarification |
| Hard constraints conflict | Return infeasible and identify the conflicting set where supported |
| Soft preference missing | Leave unknown or omit under an explicit model rule; do not assign a favorable value |
| Units incompatible | Reject formulation until corrected |
| Input stale | Apply a documented parameter-specific rule or withhold result |
| Input permission denied | Exclude input; reassess whether the model remains valid |
| Source invalidated during/after run | Invalidate or recompute result under HOS-004/HOS-009 |
| Solver timeout | Return timeout/unknown; do not mislabel as infeasible |
| Solver unavailable | Return no result; no AI-generated substitute may be described as a solver output |
| Model version changed | New run identity/version; do not silently overwrite prior output |
| User changes objective/constraint | Re-formulate and execute a new run |
| No user choice | No Human Decision and no execution |

## 14. Solver evaluation and PoC requirements

No solver technology is selected by this document. Candidate technologies mentioned in HOS-002 are options for evaluation only.

A PoC must use one approved, narrow use case and include:

- representative, permission-safe test cases;
- independently reviewed mathematical formulation;
- known feasible and infeasible examples;
- boundary and missing-input cases;
- unit/scale validation;
- comparison against a trusted reference calculation or independently verified result;
- deterministic/repeatability analysis where the solver/method permits;
- runtime and resource measurements under declared limits;
- timeout, error, and cancellation behavior;
- sensitivity analysis for material parameters and weights;
- explanation review with representative users;
- provenance and invalidation checks;
- no production data unless separately authorized.

Synthetic test success establishes software behavior against the synthetic cases only. It does not establish real-world effectiveness or user benefit.

## 15. Bounded first-use-case selection

The Product Owner selected **Goal and Time Allocation** as the first bounded TEC Life OR PoC candidate on 2026-12-11. The initial candidate boundary is synthetic-data only and covers user-selected activities with a finite user-declared net free/allocatable integer-minute budget. The user accounts for fixed commitments before declaring that budget; P0 does not separately model, import, validate, or subtract commitments.

| Input | P0 boundary |
|---|---|
| Activity set | Finite, non-empty set of user-selected activities |
| Available time | User-declared net free/allocatable integer minutes |
| Requested duration | Integer minutes per activity, interpreted as a requested/max allocation |
| Minimum allocation | Optional explicitly declared integer-minute lower bound; zero where allowed |
| Priority | Explicit finite strictly positive numeric weight; ordinal-only priorities are insufficient |
| Allocation | Nonnegative integer minutes; fractional minutes are rejected, not rounded |

Resource scheduling and planning alternatives remain unselected candidate classes, not part of this first PoC. The selected candidate does not settle the objective's final mathematical approval, input eligibility, solver, or acceptance thresholds.

## 16. Relationship to TECO Decision Core

TEC Life OR and TECO Decision Core are separate.

| TEC Life OR | TECO Decision Core |
|---|---|
| Proposed capability within TEC Life | Independent decision platform |
| Bounded planning, allocation, scheduling, and scenario analysis | Domain-agnostic decision platform |
| Uses Life goals, context, and permitted records | Uses its own evidence, integrity, ranking, explanation, and execution architecture |
| Human review and choice remain central | Operates under its own decision and trust governance |

No shared database, runtime dependency, service call, SDK dependency, or shared decision engine is authorized or implied. Reuse of generic mathematical libraries, if ever considered, requires a separate dependency and security review and does not merge product architectures.

## 17. Dependencies and handoffs

| Document | HOS-007 handoff |
|---|---|
| HOS-003 — Domain Model & Ontology | Goal, Context, Decision, Action, Outcome, and semantic distinctions |
| HOS-004 — Evidence & Provenance | Eligible source manifests, lineage, method/version, invalidation |
| HOS-005 — Human Development Model & Lifecycle | Human choice, selected step, action/outcome semantics |
| HOS-006 — Engines Architecture | Solver responsibility and integration boundary |
| HOS-008 — UX/UI Detailed Architecture | Result explanation, infeasible/unknown states, comparison and choice journeys |
| HOS-009 — Privacy, Consent & Governance | Permission, retention, deletion, and processor restrictions |
| HOS-010 — System Integration & API Contracts | Run request/result contracts, idempotency, timeout, cancellation, and versioning |
| HOS-011 — Architecture Decision Records | Records material solver, model-governance, and unresolved architecture decisions; HOS-007 owns its acceptance criteria |

## 18. Unresolved decisions

| ID | Decision | Why unresolved | Owner / next step |
|---|---|---|---|
| OR-01 | First approved use case | Candidate selected: Goal and Time Allocation (2026-12-11); independent review and formulation/PoC gates remain open | Product Owner; qualified OR specialist for independent review |
| OR-02 | Objective(s) and user priority semantics | Depends on selected use case | Product owner and OR reviewer |
| OR-03 | Hard-constraint taxonomy and conflict explanation | Domain-specific | OR reviewer |
| OR-04 | Required input completeness and uncertainty policy | Depends on use case and sources | HOS-004/HOS-009 owners |
| OR-05 | Solver technology | No PoC or comparative evaluation performed | Engineering/OR reviewer |
| OR-06 | Acceptable solver tolerances and time limits | Must be justified for the selected problem | OR reviewer |
| OR-07 | Sensitivity and robustness reporting | Depends on model class and user value | OR reviewer and HOS-008 |
| OR-08 | Whether simulation is needed in first release | Not required by the current baseline | Product owner |
| OR-09 | Retention of model inputs/results | Privacy and user-value decision | HOS-009 |
| OR-10 | Runtime ownership and integration boundary | No service architecture approved | HOS-006/HOS-010 |

## 19. Risks and mitigations

| Risk | Consequence | Mitigation |
|---|---|---|
| Natural language mistaken for formal model | Hidden assumptions and invalid outputs | Explicit formulation and pre-solver validation |
| Unknown treated as satisfied | False feasibility | Fail closed for required unknown parameters |
| Hidden objective weights | Unexplained value trade-offs | Explicit user-approved objective/weights |
| Feasible solution called optimal | Misleading result | Preserve solver status and proof limitations |
| AI output called a solver result | Fabricated mathematical authority | Require executed solver identity and run evidence |
| Solver result auto-executed | Loss of user control | Separate human choice and execution authorization |
| Model output treated as real-world truth | Overconfidence | Explain model boundary and unmodeled factors |
| OR expands into TECO | Product/runtime coupling | Explicit Life-only scope |
| Synthetic tests presented as efficacy | Unsupported product claims | Separate software validation from real-world evaluation |

## 20. Acceptance criteria for HOS-007

HOS-007 is ready for owner review only when:

- [ ] OR is explicitly bounded to TEC Life planning use cases.
- [x] The Product Owner selected Goal and Time Allocation as the first bounded PoC candidate on 2026-12-11; independent review, formulation approval, PoC evidence, and owner acceptance remain separate open gates.
- [ ] Decision variables, domains, units, objectives, hard constraints, soft preferences, and assumptions are specified for the chosen use case.
- [ ] Unknown required inputs are not treated as satisfied.
- [ ] Solver outcomes distinguish optimal, feasible, infeasible, unbounded, insufficient, invalid, timeout, and error states.
- [ ] Model/solver version and input provenance are traceable.
- [ ] Result validation and explanation requirements are defined.
- [ ] Human review and explicit choice are separate from solver output.
- [ ] No external action can be executed automatically from a solver result.
- [ ] A PoC validation plan includes known feasible/infeasible, missing-input, boundary, and failure cases.
- [ ] Synthetic correctness is not represented as real-world effectiveness.
- [ ] No TECO dependency or shared decision engine is implied.
- [ ] HOS-008/010/011 handoffs and unresolved decisions are explicit.
- [ ] No implementation authorization is implied.

## 21. Approval record

**Document:** HOS-007  
**Version:** 0.4  
**Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
**Governance State:** Pending Explicit Owner Approval  
**Implementation Authorization:** None

- [ ] Product boundary and eligible OR problem classes accepted.
- [ ] Mathematical formulation and solver-result semantics accepted.
- [ ] Input eligibility, provenance, and uncertainty rules accepted.
- [ ] Human review and execution boundary accepted.
- [x] First bounded candidate selected by Product Owner: Goal and Time Allocation (2026-12-11); mathematical approval and implementation authorization remain absent.
- [ ] PoC and validation requirements accepted.
- [ ] HOS-008 UX, HOS-010 integration, HOS-011 decision-record, and HOS-012 verification-evidence handoffs accepted.

**Authorization boundary:** Approval of HOS-007 accepts a bounded OR architecture and specification approach only. It does not authorize solver deployment, new services, APIs, database/schema changes, AI-provider changes, frontend implementation, production use, or TECO changes. Any implementation requires a separate mathematical specification, technical design, and explicit authorization.


## Source baseline correction — 2026-12-09

The HOS-009 source baseline reference is corrected from v0.2 to current v0.3; no OR semantics, solver selection, or permission policy is changed. The HOS-003 source baseline reference is aligned to v0.4; this reference correction does not change OR semantics, solver selection, or permission policy.
This is a non-normative reference correction under HOS-012 cross-document reference consistency; it does not approve the upstream documents or authorize implementation.
