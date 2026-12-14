# HOS-007 — First OR Use-Case Decision Brief

**Document ID:** HOS-007-OR-DEC-001  
**Version:** 0.3  
**Date:** 2026-12-11  
**Status:** OWNER ACCEPTED — PROVISIONAL MODEL RULES RECORDED; INDEPENDENT OR REVIEW PENDING  
**Parent:** HOS-007 Operations Research Architecture v0.5  
**Workstream:** PR #310 — `docs/hos-005-010-dependency-map`  
**Decision authority:** Product Owner — explicit acceptance recorded on 2026-12-11  
**Implementation authorization:** None

 > This brief records the Product Owner's acceptance of the bounded first Operations Research (OR) PoC candidate. It does not approve HOS-007 as a whole, approve the mathematical formulation, select a solver technology, or authorize implementation or production use.

## 1. Decision requested

The Product Owner has accepted that the first TEC Life OR proof of concept should be limited to:

**Goal and Time Allocation:** allocate a user-declared finite time budget across a small set of user-selected goals or activities, subject to a user-declared net free-time budget after the user accounts for fixed commitments, integer-minute minimum/maximum allocation bounds, and explicit positive numeric priority weights.

**Recorded disposition: ACCEPT.** This acceptance authorizes progression to the synthetic-data PoC specification and independent mathematical review only. It does not authorize solver selection, implementation, production data use, or production deployment.

## 2. Recommendation and rationale

**Owner decision: ACCEPT.** Goal and Time Allocation is selected as the first bounded PoC candidate, subject to independent mathematical review.

Reasons:
1. **Bounded scope:** one finite time budget, a small user-selected activity set, and a defined planning period.
2. **Measurable outputs:** allocated minutes per activity, unused time, unmet requested time, and constraint validation.
3. **Synthetic testability:** known feasible, infeasible, boundary, and missing-input cases can be constructed without production or personal records.
4. **Reversibility:** the result is a planning proposal only; no calendar, reminder, commitment, or external action is created.
5. **Human-choice boundary:** the user reviews, edits, rejects, or chooses the allocation. The solver does not create a Human Decision.
6. **Privacy boundary:** the first PoC can use synthetic data only. It does not require historical Life records, sensitive attributes, inferred traits, or external processors.

The use case has been selected by the Product Owner; it has not yet been mathematically validated.

## 3. Candidate comparison

| Candidate | Scope / evidence burden | Main risk | Initial assessment |
|---|---|---|---|
| Goal and time allocation | Finite time budget, selected activities, availability, requested durations, explicit priorities | Invented capacity or hidden priority weights | **Recommended** — simplest bounded mathematical pilot |
| Resource scheduling | Resource/time windows, dependencies, deadlines, duration estimates | Missing dependencies and schedule feasibility complexity | Defer until schedule data ownership is established |
| Planning alternatives | Small alternative set, criteria, units/scales, user-approved priorities | Hidden weights and misleading objective ranking | Defer until criteria and comparison semantics are approved |

The comparison is qualitative and does not claim measured user value or solver performance.

## 4. Proposed P0 scope

### Included
- One user-initiated planning request.
- A bounded planning horizon explicitly selected by the user.
- A small set of user-selected goals or activities.
- User-declared net free/allocatable integer minutes for the horizon, after the user accounts for fixed commitments; commitments are not separately imported or subtracted by P0.
- User-declared requested minutes or maximum allocation per activity.
- Explicit finite, strictly positive numeric weights approved by the user for every active activity; ordinal-only priority input is insufficient for this weighted-sum model.
- Optional minimum allocations only where the user explicitly declares them.
- A result showing allocations, unused time, unmet requested time, assumptions, and solver status.
- A review/edit/reject/choose interaction; choosing remains a separate human action.

### Excluded
- Automatic import of calendar, health, financial, location, or behavioral data.
- Inferred availability, priorities, motivation, ability, or personal traits.
- Recommendations about which life goal is morally or objectively superior.
- Multi-period optimization, recurring schedules, dependencies, deadlines, or resource scheduling.
- Simulation, prediction, stochastic optimization, or machine-learning ranking.
- Automatic creation of reminders, commitments, calendar events, or external actions.
- Production data, provider integrations, persistent storage, or a new service/database.
- Any TECO Decision Core dependency or shared decision engine.

## 5. Proposed mathematical formulation

This is a candidate formulation for independent OR review, not an approved normative model.

### Sets and parameters

Let:
- (i \in I) identify each user-selected activity.
- (T\) be the user-declared net free/allocatable integer minutes for the selected horizon, after the user accounts for fixed commitments. P0 does not import or separately subtract commitments.
- (r_i\) be the single user-declared requested-minute target and hard upper bound for activity (i) in P0. P0 deliberately uses one value for both roles; it does not collect a separate requested target and independent cap. If a later use case needs distinct target and cap values, it requires a separately specified and reviewed model.
- (w_i\) be a finite, explicitly user-approved strictly positive numeric weight for unmet requested minutes for activity (i).
- (l_i\) be an explicitly declared minimum integer allocation; zero is permitted only where the user has not requested a positive minimum and the model contract allows zero.

All values must have a source, timestamp, unit, and permission basis. Unknown required values remain unknown; they are not treated as satisfied.

### Decision variables

(x_i\) = minutes allocated to activity (i).

For an integer-minute P0:
- (x_i \in \mathbb{Z}_{\geq 0}\).
- (l_i \leq x_i \leq r_i\).

### Candidate objective

Minimize weighted unmet requested time:

\[
\min \sum_{i\in I} w_i(r_i-x_i)
\]

subject to:

\[
\sum_{i\in I}x_i \leq T
\]

and:

\[
l_i \leq x_i \leq r_i,\quad x_i\in\mathbb{Z}_{\geq0}
\]

This formulation is valid only if the user explicitly accepts the meaning of the weights and the interpretation of unmet requested time. It must not silently infer weights or optimize engagement, retention, revenue, or provider cost.

P0 accepts explicit numeric weights only for this weighted-sum objective. If only an ordinal priority order is provided, return **INSUFFICIENT INPUT**; never convert an ordinal order into invented numeric weights. A lexicographic objective would be a separate model requiring its own specification and review.

### Interpretation limits

- A feasible allocation is optimal only for this exact mathematical formulation and solver configuration.
- The result does not establish that requested durations are realistic or that the selected activities are beneficial.
- The solver cannot determine the user's true priorities.
- If required availability, duration, or priority data is unknown, no positive feasibility assumption is allowed.
- If minimum allocations exceed the declared budget, the model is infeasible; it must not silently relax minima.
- Every activity in the active set must have a finite, strictly positive weight. A weight that is not supplied or remains unknown is **INSUFFICIENT INPUT**; do not invoke the solver. A supplied zero, negative, or non-finite weight is **INVALID FORMULATION**. If the user does not wish to prioritize an activity, it must be explicitly removed before model construction. Equal positive weights may still produce multiple optima; disclose non-uniqueness and do not invent a tie-break.

## 6. Input and validation contract

Before solver execution, validate:
1. The user explicitly initiated the request and selected the planning horizon.
2. The available-time budget is declared as net free/allocatable time after the user accounts for fixed commitments; it must be finite, non-negative, and an integer number of minutes. P0 does not import or separately subtract commitments.
3. Each activity belongs to the user-selected scope.
4. Each requested/maximum duration is declared, finite, non-negative, and an integer number of minutes.
5. Each active activity has a finite, strictly positive numeric weight explicitly supplied and accepted by the user; ordinal-only priorities return INSUFFICIENT_INPUT.
6. Minimum allocations are declared as finite non-negative integer minutes and do not exceed corresponding maximums.
7. Units and time horizon are consistent.
8. Required input permission/eligibility is established; the P0 synthetic pilot uses no personal source records.
9. The model version, objective, assumptions, limits, and solver identity are recorded.

If a required value is missing or unknown, return **INSUFFICIENT_INPUT** and do not run the solver. If a supplied value violates a domain, unit, finiteness, or bounds rule, return **INVALID_FORMULATION** and do not run the solver. If valid hard constraints cannot be jointly satisfied, return **INFEASIBLE**.

## 7. Required result contract

The result must include:
- run ID and model version;
- solver/method identity and version;
- status: OPTIMAL, FEASIBLE_NOT_PROVEN_OPTIMAL, INFEASIBLE, INSUFFICIENT_INPUT, INVALID_FORMULATION, UNBOUNDED, TIMEOUT, CANCELLED (if supported), ERROR, or APPROXIMATE_NOT_ALLOWED;
- allocated minutes per activity;
- unused available minutes;
- unmet requested minutes per activity;
- binding constraints where supported;
- objective value and explicit weight interpretation;
- input provenance, units, assumptions, and limitations;
- whether the result is synthetic-test-only or based on separately authorized inputs.

UNBOUNDED is abnormal for this finite-bounds model and requires investigation. TIMEOUT is not INFEASIBLE; a timeout may return FEASIBLE_NOT_PROVEN_OPTIMAL only when a feasible incumbent is supplied and independently validated, otherwise return TIMEOUT without an allocation. CANCELLED is distinct from timeout when cancellation is supported. Approximate/heuristic output is rejected in the exact P0 path unless separately approved. The UI must never call an AI-generated suggestion a solver result. A solver result must never be represented as a Human Decision.

## 8. Synthetic PoC acceptance plan

All tests below are **planned and NOT RUN**.

| ID | Case | Expected result |
|---|---|---|
| OR-T01 | Available time exceeds total requested time | All requested allocations can be met; unused time is reported |
| OR-T02 | Available time is less than total requested time, with explicit unequal weights | Allocation satisfies all hard bounds and objective is independently checked |
| OR-T03 | Minimum allocations exceed available time | INFEASIBLE; no silent relaxation |
| OR-T04 | Missing available-time budget | INSUFFICIENT_INPUT; solver not executed |
| OR-T05 | Missing priorities/weights where required | INSUFFICIENT_INPUT; no inferred ranking |
| OR-T06 | Negative duration or invalid unit | INVALID_FORMULATION |
| OR-T07 | Zero available time and zero minimum allocations | Valid zero allocation, if the model contract permits it |
| OR-T08 | Boundary: allocation equals a declared maximum | Feasible and within tolerance |
| OR-T09 | Active activity has a supplied zero, negative, or non-finite weight | INVALID_FORMULATION; explicit removal must occur before model construction |
| OR-T33 | An active activity has no supplied/known weight | INSUFFICIENT_INPUT; solver not invoked |
| OR-T34 | Empty activity set (I = ∅) | INSUFFICIENT_INPUT; no model/solver run |
| OR-T35 | Negative available-time budget (T < 0) | INVALID_FORMULATION; no rounding or coercion |
| OR-T36 | Every requested maximum is zero, with T = 30 and valid positive weights | OPTIMAL with x_i = 0 for all activities; report 30 unused minutes and zero unmet minutes |
| OR-T37 | Two activities have r = 1, l = 0, T = 1, and weights 1 versus 1,000,000,000 | Unique optimum allocates the minute to the higher-weight activity; independently verify objective and record numeric representation/tolerance |
| OR-T10 | Solver timeout/error | No allocation presented as a conclusive result |
| OR-T11 | Independent reference calculation | Solver output matches independently verified result within declared integer/solver tolerance |
| OR-T12 | User edits an input and requests a new run | New run/model-input identity; prior result is not silently overwritten |
| OR-T13 | User rejects the result | No Human Decision or external action is created |
| OR-T14 | Synthetic fixture contains unknown required data | Unknown is not treated as satisfied |

Acceptance requires recorded execution artifacts, not a checklist marked complete by assertion. Synthetic success proves only behavior on those synthetic cases.

## 9. Independent review and evidence gates

Before any implementation or solver selection:
1. A qualified OR reviewer independently reviews the objective, variables, constraints, edge cases, and interpretation.
2. The Product Owner explicitly accepts or rejects the candidate and objective semantics.
3. HOS-004/HOS-009 owners confirm input provenance and permission requirements for any later non-synthetic pilot.
4. HOS-008 UX review confirms presentation of assumptions, trade-offs, insufficient input, infeasibility, timeout, and user choice.
5. HOS-006/HOS-010 owners confirm that no runtime/service/API boundary is implied by this brief.
6. Solver candidates are compared only after the formulation and acceptance cases are approved.
7. Any implementation requires a separate authorization under HOS-012.

No named reviewer or owner is appointed by this brief.

## 10. Open decisions mapped to HOS-007

| HOS-007 decision | Proposed disposition | Authority / evidence still required |
|---|---|---|
| OR-01 First use case | Recommend Goal and Time Allocation | Explicit Product Owner decision |
| OR-02 Objective and priority semantics | Weighted unmet requested time, only with explicit user-approved weights | Product Owner and qualified OR reviewer |
| OR-03 Hard constraints | Declared time budget, per-activity bounds, optional explicit minimums | Qualified OR reviewer |
| OR-04 Input completeness and uncertainty | Fail closed for unknown required inputs; synthetic P0 first | HOS-004/HOS-009 owners |
| OR-05 Solver technology | No selection | Comparative PoC after formulation review |
| OR-06 Tolerances and limits | Integer minutes proposed; runtime limits not yet set | OR reviewer and engineering |
| OR-07 Sensitivity/robustness | Test sensitivity to declared weights and available-time changes | OR reviewer and HOS-008 |
| OR-08 Simulation | Not required for this P0 | Product Owner may revisit separately |
| OR-09 Retention | No production persistence proposed for synthetic P0 | HOS-009 owner |
| OR-10 Runtime/integration | No new runtime or service authorized | HOS-006/HOS-010 owners |

## 11. Decision and approval record

**Decision:** ACCEPT — Goal and Time Allocation as the first bounded PoC candidate  
**Product Owner:** ACCEPTED explicitly on 2026-12-11 (recorded from the owner's confirmation in this conversation)  
**Independent OR reviewer:** NOT APPOINTED  
**Mathematical formulation:** PROPOSED — NOT APPROVED  
**Solver technology:** NOT SELECTED  
**PoC tests:** PLANNED — NOT RUN  
**Implementation authorization:** NONE  
**Production authorization:** NONE

| Decision field | Record |
|---|---|
| Disposition | ACCEPT |
| Rationale | Bounded, measurable, synthetic-testable, reversible planning proposal with a separate human-choice boundary |
| Accepted scope | Goal and Time Allocation as the first bounded PoC candidate; synthetic data only |
| Accepted objective semantics | Candidate weighted unmet-requested-time formulation remains subject to independent OR review; not approved as final |
| Required reviewers | Qualified independent OR reviewer still to be appointed |
| Date / evidence reference | 2026-12-11 — explicit Product Owner confirmation recorded in the project conversation |

**Gate status:** OR-01 candidate selection is ACCEPTED. O-01 through O-05 are accepted only as provisional working rules for the next review iteration. Mathematical formulation approval and independent OR review remain open. No solver technology, solver implementation, new service, schema, API, provider integration, or production data use is authorized. Any implementation requires separate authorization under HOS-012.

---
**Source basis:** HOS-002 v0.5, HOS-006 v0.2, HOS-007 v0.5, HOS-008 v0.4, HOS-009 v0.3, HOS-011 proposed ADR process, and HOS-012 change/approval gates. This brief does not amend or approve those source documents.
