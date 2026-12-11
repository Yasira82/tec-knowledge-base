# HOS-007 — OR Mathematical Review Package

**Document ID:** HOS-007-OR-REVIEW-001  
**Version:** 0.4  
**Date:** 2026-12-11  
**Status:** DRAFT — FOR INDEPENDENT OR REVIEW  
**Related decision:** HOS-007-OR-DEC-001 — Goal and Time Allocation accepted as first bounded PoC candidate  
**Workstream:** PR #310 — docs/hos-005-010-dependency-map  
**Implementation authorization:** NONE  
**Solver selection/execution:** NONE  
**Tests:** PLANNED — NOT EXECUTED

> This is a pre-review package prepared by the current review workflow. It is not an independent third-party OR opinion, final mathematical approval, or implementation authorization.

## 1. Review disposition

**READY FOR INDEPENDENT OR REVIEW — NOT FINALLY APPROVED.**

The prior formulation inconsistencies identified in F-01–F-08 have been reconciled in the companion first-use-case decision brief v0.3 and this package's corrected candidate model/test matrix. This revision adds F-09–F-12 to resolve classification, parameter-semantics, test-oracle, and source-baseline gaps. O-01 through O-05 remain provisional working rules only. The qualified independent reviewer must critically assess the formulation, provisional rules, reference fixture, status contract, and test oracles before any final mathematical approval.

No solver is selected. No solver or test was executed.

## 2. Source-derived requirements

HOS-007 v0.5 requires an inspectable model with explicit variables, domains, units, objectives, hard constraints, soft preferences, assumptions, missing-data handling, model/solver version, limits, and result interpretation. It prohibits hidden weights and silent relaxation of hard constraints. Unknown required inputs cannot be treated as satisfied.

HOS-007 §10 also distinguishes optimal, feasible-not-proven-optimal, infeasible, unbounded, insufficient input, invalid formulation, timeout/resource limit, solver error/unavailable, and approximate/heuristic outcomes. Sections 11–14 require result validation, human choice, failure handling, and a PoC with independent formulation review, known feasible/infeasible cases, reference calculations, repeatability, timeout/error/cancellation, sensitivity, provenance, and no production data unless separately authorized.

## 3. Findings

### F-01 — Available time versus fixed commitments
**Severity: MAJOR**

The prior decision brief mentioned fixed commitments but did not define whether T was gross availability or net free time after commitments.

**Correction recommended for P0:** define T as user-declared allocatable/free minutes for the selected horizon, after the user has accounted for fixed commitments. Do not import calendars or model commitments separately. This avoids both allocating already-committed time and double-subtracting commitments.

### F-02 — Numeric weights versus ordinal priority order
**Severity: MAJOR**

The prior decision brief allowed numeric weights or an explicit priority ordering, but the weighted-sum objective only supports cardinal numeric weights. An ordinal order does not specify cardinal trade-off ratios. Converting A > B > C into weights such as 3, 2, 1 would invent preference intensity.

**Correction recommended for P0:** accept only explicit numeric weights for this weighted-sum model. An ordinal-only input returns INSUFFICIENT_INPUT. A lexicographic objective must be specified and reviewed as a separate model; do not convert order into weights.

### F-03 — Zero weights create arbitrary allocations
**Severity: MAJOR**

The prior decision brief permitted non-negative weights. An activity with zero weight does not affect the objective, so its allocation may be arbitrary and multiple optima can arise.

**Correction recommended for P0:** require finite, explicitly user-approved w_i > 0 for every activity in the active set. An activity the user does not wish to prioritize must be explicitly removed from the active set before model construction. Equal positive weights may still yield multiple optima; disclose non-uniqueness and do not invent a preference tie-break.

### F-04 — Integer-minute consistency
**Severity: MODERATE**

The prior decision brief defined integer decision variables but did not explicitly constrain T, r_i, and l_i to integer minutes.

**Correction recommended:** all time inputs are finite, non-negative integer minutes. Reject fractional minutes; do not silently round. Any future conversion rule requires separate versioned approval.

### F-05 — Feasibility pre-check and boundedness
**Severity: MODERATE**

For the proposed finite-bounds model, feasibility is equivalent to:
- T >= 0;
- 0 <= l_i <= r_i for each activity;
- sum(l_i) <= T.

Malformed bounds are INVALID_FORMULATION. If valid minima sum to more than T, return INFEASIBLE without invoking a solver. Since each x_i has a finite upper bound r_i, this model is bounded. A solver response of UNBOUNDED is therefore an abnormal model/translation/solver error requiring investigation.

### F-06 — Result status mismatch with HOS-007 §10
**Severity: MODERATE**

The decision brief omits UNBOUNDED and does not explicitly define cancellation or approximate/heuristic outcomes.

**Correction recommended:** include UNBOUNDED as an abnormal error state; include CANCELLED if cancellation is supported; reject approximate/heuristic output in the exact P0 path unless separately approved. TIMEOUT is not INFEASIBLE. A timeout may return FEASIBLE_NOT_PROVEN_OPTIMAL only if a feasible incumbent is supplied and independently validated; otherwise return TIMEOUT without an allocation.

### F-07 — Fixed-commitment wording consistency
**Severity: MODERATE**

The P0 scope now states that the user supplies net free/allocatable minutes after accounting for commitments. It must not imply that the PoC independently models, imports, validates, or subtracts fixed commitments.

### F-08 — Weight interpretation and sensitivity
**Severity: MODERATE**

Multiplying every weight by the same positive constant does not change the optimizer set; relative ratios matter. The UI must not describe weights as an objective measurement of a person's values. The user must confirm their intended interpretation. Synthetic tests should vary relative weights and T and record when allocations change.

### F-09 — Missing versus malformed active weights
**Severity: MODERATE**

The decision brief's input contract classified an unprovided weight as `INSUFFICIENT_INPUT`, while its interpretation and OR-T09 test grouped a missing weight with malformed supplied weights under `INVALID_FORMULATION`.

**Correction:** a weight that is absent or unknown is `INSUFFICIENT_INPUT` and the solver is not invoked. A supplied zero, negative, NaN, or infinite weight is `INVALID_FORMULATION`. OR-T05/OR-T33 cover missing weights; OR-T09 covers supplied invalid weights.

### F-10 — Requested target and hard upper-bound semantics
**Severity: MODERATE**

The notation described r_i as a requested duration or a maximum, leaving open whether P0 collected two separate values.

**Correction:** P0 uses one value r_i for both the user's requested-minute target in the unmet-time objective and the hard upper bound x_i ≤ r_i. It does not collect a separate target and cap. A future model with distinct target and cap must be separately specified and reviewed.

### F-11 — Missing synthetic edge-case oracles
**Severity: MODERATE**

The original matrix did not state deterministic expected classifications/results for an empty activity set, a negative time budget, all-zero requested maxima, or a deliberately large but finite relative-weight ratio.

**Correction:** add OR-T33–OR-T37 with explicit fixtures, expected statuses, allocation, and/or objective checks. These remain planned tests, not executed evidence.

### F-12 — Stale source-version references
**Severity: MINOR**

The earlier review-package source-basis footer referred to HOS-007 v0.4 and decision brief v0.1, while the then-frozen review-request baseline already identified HOS-007 v0.5 and decision brief v0.2. The mismatch was in the package footer, not the request's frozen source versions. This v0.4 package now identifies HOS-007 v0.5 and decision brief v0.3; the exact aligned source baseline is frozen in the independent review request. F-12 is resolved at the document-reference level.

**Correction:** the package source basis now identifies HOS-007 v0.5 and decision brief v0.3. The review request freezes the exact aligned model-source commit and blob SHAs, including this final package revision; do not rely on a moving branch.

## 4. Corrected candidate model — pending independent review

Let:
- I be the finite set of user-selected activities;
- T be user-declared free/allocatable minutes for one selected horizon, after accounting for fixed commitments;
- r_i be the single user-declared requested-minute target and hard upper bound for activity i in P0; a separate target and cap are out of scope;
- l_i be an explicitly declared minimum, defaulting to zero only where the approved contract permits;
- w_i be an explicitly user-approved strictly positive weight for unmet requested minutes.

All time parameters are finite non-negative integer minutes. Inputs must have provenance and permission metadata. The first PoC uses synthetic fixtures only.

Decision variable:
\[
x_i \in \mathbb{Z}_{\geq 0}
\]
where x_i is the whole number of minutes allocated to activity i.

Objective:
\[
\min \sum_{i \in I} w_i(r_i-x_i)
\]

Constraints:
\[
\sum_{i \in I}x_i \leq T
\]
\[
l_i \leq x_i \leq r_i \quad \forall i \in I
\]
\[
x_i \in \mathbb{Z}_{\geq0} \quad \forall i \in I
\]

Preconditions:
- I is finite and non-empty;
- 0 <= l_i <= r_i for each i;
- all included weights are finite and strictly positive; a missing/unknown weight is `INSUFFICIENT_INPUT`, while a supplied zero, negative, or non-finite weight is `INVALID_FORMULATION`;
- the user accepts the meaning of weighted unmet requested time;
- sum(l_i) <= T;
- ordinal-only priorities are not converted into numeric weights.

Mathematical properties:
- Feasibility is equivalent to sum(l_i) <= T, assuming valid finite bounds.
- The model is bounded because l_i <= x_i <= r_i.
- Minimizing weighted unmet time is equivalent to maximizing sum(w_i x_i), because sum(w_i r_i) is constant.
- Scaling all weights by the same positive constant preserves the optimizer set; relative weights drive trade-offs.
- Multiple optima may exist. Do not add a hidden preference tie-break.
- Unused time is permitted when all requested maxima are met. Do not invent activities or exceed requested maxima to consume it.

## 5. Hand-checkable synthetic reference case — not a solver run

| Activity | Requested target / hard upper bound r_i | Minimum l_i | Weight w_i |
|---|---:|---:|---:|
| A | 120 min | 0 min | 3 |
| B | 90 min | 0 min | 2 |
| C | 60 min | 0 min | 1 |

Free budget T = 180 minutes.

Candidate optimum:
- A = 120 minutes
- B = 60 minutes
- C = 0 minutes
- Total allocated = 180 minutes
- Unused time = 0 minutes
- Unmet: A = 0, B = 30, C = 60
- Objective = 3(0) + 2(30) + 1(60) = 120

Manual justification: each minute allocated to A reduces the objective by 3, B by 2, and C by 1. Allocate to A up to 120, then B for the remaining 60. Replacing a higher-weight minute with a lower-weight minute worsens the objective. This is a hand derivation only, not solver evidence.

## 6. Result contract additions

Include:
- immutable input snapshot or fixture identity;
- model and objective version;
- solver/method identity and version when a solver actually runs;
- raw solver termination status and normalized application status;
- independently validated feasibility;
- whether optimality was proven;
- objective value and weight interpretation;
- multiple-optimum status where supported;
- unused time and unmet requested minutes;
- assumptions and excluded dimensions;
- new run identity after any input/model change;
- SYNTHETIC_ONLY classification for the first PoC;
- explicit confirmation that no Human Decision or external action was created.

Proposed normalized statuses:

| Status | Meaning |
|---|---|
| OPTIMAL | Optimality proven for the exact model and tolerances; solution independently validated |
| FEASIBLE_NOT_PROVEN_OPTIMAL | Feasible incumbent validated, but optimality not proven |
| INFEASIBLE | Valid model has no allocation satisfying all hard constraints |
| INSUFFICIENT_INPUT | Required input missing/unknown; solver not invoked |
| INVALID_FORMULATION | Invalid units, domains, bounds, weights, or model contract |
| UNBOUNDED | Abnormal for this bounded model; critical investigation |
| TIMEOUT | No validated feasible incumbent before the limit |
| CANCELLED | Explicitly cancelled; no conclusive result unless a defined policy validates an incumbent |
| ERROR | Solver or validation failure |
| APPROXIMATE_NOT_ALLOWED | Approximate/heuristic output rejected by the exact P0 acceptance path |

## 7. Expanded synthetic test matrix

All cases below are PLANNED — NOT EXECUTED.

| ID | Case | Expected behavior |
|---|---|---|
| OR-T15 | User declares free time after accounting for commitments | Use net free time once; no second subtraction |
| OR-T16 | Fractional-minute T, r_i, or l_i | INVALID_FORMULATION; no silent rounding |
| OR-T17 | Ordinal priorities only, no numeric weights | INSUFFICIENT_INPUT; no manufactured weights |
| OR-T18 | Active activity has zero weight | INVALID_FORMULATION; explicit removal must occur before model construction and before the model receives the active set |
| OR-T19 | Equal positive weights create multiple optima | Disclose non-uniqueness; no preference tie-break |
| OR-T20 | Available time exceeds all requested maxima | Meet maxima and report unused time |
| OR-T21 | Sum of minimums equals T | Feasible boundary solution |
| OR-T22 | Sum of minimums exceeds T | INFEASIBLE; no relaxation |
| OR-T23 | l_i > r_i | INVALID_FORMULATION |
| OR-T24 | Solver reports UNBOUNDED for finite-bounds fixture | ERROR / critical investigation |
| OR-T25 | Timeout without validated incumbent | TIMEOUT; no allocation |
| OR-T26 | Timeout with validated feasible incumbent | FEASIBLE_NOT_PROVEN_OPTIMAL, only if contract supports incumbent return |
| OR-T27 | Explicit cancellation | CANCELLED; no conclusive allocation |
| OR-T28 | Multiply all weights by same positive factor | Same optimizer set; objective value scales |
| OR-T29 | Change relative weight | New run identity; record whether allocation changes |
| OR-T30 | Change T by one minute near a binding bound | Verify feasibility and marginal allocation |
| OR-T31 | Repeat identical fixture and model | Check repeatability; disclose alternate optima |
| OR-T32 | Returned allocation violates a hard bound | Reject as ERROR / validation failure |
| OR-T33 | An active activity has no supplied/known weight | INSUFFICIENT_INPUT; solver not invoked |
| OR-T34 | Empty activity set (I = ∅) | INSUFFICIENT_INPUT; no model/solver run |
| OR-T35 | Negative available-time budget (T < 0) | INVALID_FORMULATION; no rounding or coercion |
| OR-T36 | Every requested maximum is zero, with T = 30 and valid positive weights | OPTIMAL with x_i = 0 for all activities; report 30 unused minutes and zero unmet minutes |
| OR-T37 | Two activities have r = 1, l = 0, T = 1, and weights 1 versus 1,000,000,000 | Unique optimum allocates the minute to the higher-weight activity; independently verify objective and record numeric representation/tolerance |

## 8. Independent OR reviewer checklist

The independent reviewer must record qualifications, review date, exact document/model version, findings, and disposition, and answer:

1. Is weighted unmet requested time a valid objective for this use case?
2. Are user-entered weights understandable and attributable?
3. Is strict positivity appropriate, or should unprioritized activities use another formulation?
4. Is integer-minute granularity appropriate?
5. Are hard constraints complete for the narrow P0 boundary?
6. Are feasibility pre-check and infeasibility semantics correct?
7. Are multiple-optimum and tie-handling rules sound?
8. Is the worked reference fixture correct?
9. Are status, timeout, cancellation, and incumbent-validation semantics adequate?
10. Are sensitivity and repeatability tests OR-T28–OR-T31 sufficient, including the large finite weight-ratio case OR-T37?
11. Is the single dual-role r_i definition (requested target and hard upper bound) appropriate for P0?
12. Are missing/unknown weights consistently distinguished from supplied malformed weights?
13. Which assumptions need owner decisions?
14. Does the formulation meet HOS-007 §§6–14 without implying implementation approval?

The reviewer must be independent of this authoring/review workflow. No reviewer is appointed by this package.

## 9. Owner decisions and provisional dispositions

| ID | Decision | Recommendation | State |
|---|---|---|---|
| O-01 | Available-time semantics | Net free minutes after user accounts for commitments | Accepted as provisional working rule — 2026-12-11 |
| O-02 | Priority semantics | Numeric positive weights only in P0; ordinal-only unsupported | Accepted as provisional working rule — 2026-12-11 |
| O-03 | Zero-weight handling | Reject active zero weights; explicit removal only | Accepted as provisional working rule — 2026-12-11 |
| O-04 | Time granularity | Integer minutes; reject fractional values | Accepted as provisional working rule — 2026-12-11 |
| O-05 | Multiple optima | Disclose; no hidden preference tie-break | Accepted as provisional working rule — 2026-12-11 |

**Owner disposition — 2026-12-11:** The Product Owner confirmed “تمام” after the five proposed rules were presented as draft working assumptions. Accordingly, O-01 through O-05 are recorded as **ACCEPTED AS PROVISIONAL WORKING RULES** for the next review iteration. This is not final approval of the mathematical formulation, not approval of HOS-007, and not authorization to implement or select a solver.

These refinements do not change the accepted use-case selection. O-01 through O-05 are now recorded as provisional working rules only. The independent reviewer must assess them critically; any proposed deviation must be explicit, justified, and reflected in the model and test oracles before final mathematical approval.

## 10. Verification and authorization record

- Product Owner accepted first candidate: YES — 2026-12-11.
- Product Owner accepted O-01 through O-05 as provisional working rules: YES — 2026-12-11.
- Review package drafted: YES.
- Independent OR review: NOT PERFORMED; reviewer not appointed.
- Mathematical formulation approved: NO.
- Solver technology selected: NO.
- Solver executed: NO.
- Synthetic tests executed: NO.
- Repository preflight/CI executed: NO.
- Implementation authorized: NO.
- Production use authorized: NO.

**Next gate:** issue this exact v0.4 formulation and OR-T15–OR-T37 test matrix for independent OR review. O-01 through O-05 are provisional working rules, not final mathematical approval; the reviewer must assess them and record any required changes. After the review disposition and owner response, freeze the accepted mathematical baseline. Solver candidates may be compared only after that review under HOS-007 §14. Any implementation requires separate authorization under HOS-012.

---
**Source basis:** HOS-007 v0.5 and HOS-007-OR-DEC-001 v0.3. This companion review package does not amend or approve either source document.
