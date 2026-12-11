# HOS-007 — Independent Operations Research Review Request

**Document ID:** HOS-007-OR-REVIEW-REQUEST-001  
**Version:** 0.5  
**Date:** 2026-12-11  
**Status:** DRAFT — HANDOFF PACKAGE PREPARED; REVIEWER NOT APPOINTED  
**Related workstream:** PR #310 — `docs/hos-005-010-dependency-map`  
**Review target:** HOS-007 OR Mathematical Review Package, including findings F-01–F-12, its corrected candidate model, reference fixture, status contract, and OR-T15–OR-T37 test matrix  
**Implementation authorization:** NONE  
**Solver selection/execution:** NONE

> This document defines the requested independent review. It does not appoint a reviewer, represent that a review has occurred, approve the formulation, or authorize implementation.

## 1. Purpose and decision sought

Request an independent Operations Research (OR) review of the proposed mathematical formulation for the narrowly scoped synthetic-data PoC **Goal and Time Allocation**.

The reviewer is asked to assess mathematical validity, modeling suitability, constraint completeness for the stated boundary, status semantics, and adequacy of the planned test matrix. The reviewer must identify defects and unresolved assumptions, not merely endorse the proposal.

The requested disposition is one of:
- **ACCEPT** — the formulation is sound within the explicitly stated scope;
- **ACCEPT WITH CONDITIONS** — sound only after specified, testable changes;
- **REVISE** — material issues remain; provide required corrections;
- **REJECT** — the formulation is unsuitable for the stated use case.

A disposition does not constitute product-owner approval, solver selection, implementation authorization, or production approval.

## 2. Required reviewer qualifications

The reviewer should meet all of the following:

1. Demonstrable academic or professional expertise in Operations Research, Mathematical Optimization, or a closely related discipline.
2. Practical experience formulating and reviewing constrained optimization models, including objective functions, decision-variable domains, feasibility, boundedness, and multiple-optimum behavior.
3. Ability to independently verify a small integer optimization model and hand-check reference cases.
4. Familiarity with solver termination semantics, including optimality proof, feasible incumbent, infeasibility, unboundedness, timeout, cancellation, and numerical/model-validation concerns.
5. Ability to document assumptions, limitations, counterexamples, and reproducible review findings.

Preferred (not mandatory):
- Graduate-level OR/optimization education or equivalent applied experience;
- experience with integer linear programming / mixed-integer optimization;
- experience auditing optimization systems where user-entered preferences and human review are important.

The reviewer must disclose relevant qualifications and any limits on the scope of their expertise. A solver vendor or implementer may provide technical input, but vendor affiliation alone does not satisfy the independence requirement.

## 3. Independence and conflict-of-interest requirements

The reviewer must be independent of the authoring and internal review of this package.

Before review, disclose:
- employment, consulting, financial, or commercial relationships with the project owner, implementation team, or prospective solver vendor;
- authorship or prior material contribution to the model or documents under review;
- any incentive tied to selecting a particular solver, vendor, or implementation approach.

The reviewer must not be the sole author of the formulation, its implementation, or the internal review package. Any potential conflict must be recorded and assessed by the project owner before the review is treated as independent.

## 4. Exact review baseline

The review must identify and freeze the exact versions examined. The current baseline is:

- `audits/HOS-007_OPERATIONS_RESEARCH_ARCHITECTURE_2026-12-09.md` — HOS-007 v0.5;
- `audits/HOS-007_OR_FIRST_USE_CASE_DECISION_BRIEF_2026-12-11.md` — first-use-case decision brief v0.3;
- `audits/HOS-007_OR_INDEPENDENT_MATH_REVIEW_PACKAGE_2026-12-11.md` — mathematical review package v0.4, findings F-01–F-12, corrected candidate formulation, reference fixture, status contract, and planned tests OR-T15–OR-T37;
- this review request.

**Frozen review baseline commit:** `7d9f07b009e2d75ecd3508c4f308c74c865b8f2e` (PR #310 head containing HOS-007 v0.5, decision brief v0.3, and mathematical review package v0.4).  
**Reviewed-file blob SHAs at that baseline:**
- HOS-007 v0.5: `26958fd39ad40b69acc2e120604fc347b787e070`
- First-use-case decision brief v0.3: `7ee23ea1b4b2ad51d1158256c4e40c0beac32615`
- Mathematical review package v0.4: `5faf1edab43572956b9c42174a03b8177d783112`

The baseline is immutable and identifies the exact mathematical review targets, including the final editorially reconciled v0.4 review package. This request is the governing review instruction; its current revision is identified by the PR head, separately from the frozen model-source baseline. If the reviewer uses any later mathematical-source revision, record its exact commit and all corresponding blob SHAs; do not review a moving branch without recording the content examined.

## 5. Model boundary to preserve during review

The candidate model is a single-horizon allocation of integer minutes among a finite set of user-selected activities, using synthetic fixtures only.

Inputs:
- (I): finite, non-empty set of selected activities;
- (T): user-declared free/allocatable integer minutes after the user has accounted for fixed commitments;
- (r_i): the single user-declared requested-minute target and hard upper bound for activity (i) in P0; a separate target and cap are out of scope;
- (l_i): explicitly declared minimum integer minutes;
- (w_i): finite, strictly positive, user-approved numeric weight for unmet requested minutes; if absent/unknown, classify as INSUFFICIENT_INPUT; if supplied as zero, negative, or non-finite, classify as INVALID_FORMULATION.

Decision variables:
- (x_i in \mathbb{Z}_{\geq 0}): allocated whole minutes for activity (i).

Objective:
\[
\min \sum_{i\in I} w_i(r_i-x_i)
\]

Hard constraints:
\[
\sum_{i\in I}x_i\leq T
\]
\[
l_i\leq x_i\leq r_i\quad\forall i\in I
\]
\[
x_i\in\mathbb{Z}_{\geq0}\quad\forall i\in I
\]

Provisional working rules recorded by the Product Owner (not final mathematical approval and open to independent technical challenge):
- available time means net free/allocatable time after the user accounts for commitments;
- P0 accepts explicit numeric positive weights only; ordinal-only priority is unsupported;
- an active zero-weight activity is invalid; removal must be explicit;
- all time values use integer minutes; fractional values are rejected, not rounded;
- multiple optima must be disclosed; no hidden preference tie-break is permitted.

The reviewer should assess these rules critically and may recommend changes. Any proposed change must be explicit, justified, and accompanied by its implications for the model and tests.

Out of scope:
- production or personal user data;
- inferred traits, preferences, or priorities;
- calendar, health, financial, location, or other provider integrations;
- recurring schedules, activity dependencies, or automatic commitments;
- automatic reminders, external actions, or execution;
- service, database, API, or schema design;
- TECO Decision Core dependency;
- selecting or benchmarking a solver as part of this mathematical review.

## 6. Required review work and evidence

The reviewer is requested to provide the following evidence:

### E-01 — Formal model verification
- Restate the model in the reviewer's own notation.
- Verify objective direction and interpretation.
- Verify variable domains, units, finite bounds, and all constraints.
- Identify any missing constraints or ambiguous input semantics within the declared scope.
- Confirm or challenge feasibility condition (\sum_i l_i\leq T), given valid bounds.
- Confirm or challenge boundedness under finite (r_i).

### E-02 — Independent reference calculations
- Independently solve the synthetic reference fixture in the review package by transparent hand calculation or a separately documented mathematical method.
- Show the allocation, total allocation, unmet minutes, and objective value.
- Do not present a solver run unless one was actually performed; if software is used, identify the software/version, exact model, settings, and raw result.

### E-03 — Counterexamples and edge cases
Assess at minimum:
- empty activity set;
- (T=0);
- zero requested maxima;
- (l_i=r_i);
- (sum_i l_i=T);
- (sum_i l_i>T);
- (l_i>r_i);
- fractional or negative inputs;
- missing/unknown weights versus supplied zero, negative, NaN, or infinite weights;
- equal weights and multiple optima;
- unused time when all maxima are met;
- large but valid input values and numerical precision assumptions;
- negative T, all-zero requested maxima, and a finite 1:1,000,000,000 weight-ratio fixture (OR-T33–OR-T37); the empty activity set is already listed above.

For each issue, state expected classification and whether the proposed status contract is sufficient.

### E-04 — Objective and preference semantics
- Assess whether weighted unmet requested minutes is defensible for the stated narrow use case.
- Explain what weight ratios mean and what they do not mean.
- Assess whether strict-positive weights and explicit removal of unprioritized activities are appropriate.
- Identify any risk that the objective could be misunderstood as measuring personal value or importance.
- Do not invent weights or infer ordinal-to-cardinal conversions.

### E-05 — Status and failure contract
Assess OPTIMAL, FEASIBLE_NOT_PROVEN_OPTIMAL, INFEASIBLE, INSUFFICIENT_INPUT, INVALID_FORMULATION, UNBOUNDED, TIMEOUT, CANCELLED, ERROR, and APPROXIMATE_NOT_ALLOWED. Recommend precise distinctions and incumbent-validation requirements. In particular, explain why TIMEOUT is not equivalent to INFEASIBLE.

### E-06 — Test matrix review
Review OR-T15–OR-T37 for coverage, correctness, missing tests, and test oracles. Add test IDs and expected outcomes for any gaps. Mark proposed tests as recommendations; do not claim they were executed.

### E-07 — Final independent opinion
Provide a concise conclusion, material findings, required corrections, residual risks, and one of the four dispositions in §1.

## 7. Required deliverable format

Submit a signed or attributable review record containing:

1. Reviewer name or professional identifier (as agreed for publication), qualifications, and relevant experience;
2. conflict-of-interest declaration;
3. review date and exact baseline commit / file versions;
4. scope reviewed and any exclusions;
5. independent mathematical derivation and reference calculation;
6. findings, each with ID, severity (Critical / Major / Moderate / Minor), evidence, impact, and required action;
7. additional or amended test cases with expected results;
8. final disposition: ACCEPT / ACCEPT WITH CONDITIONS / REVISE / REJECT;
9. explicit statement of what the review does **not** approve (solver choice, implementation, production data, deployment, or external actions).

A review that only says “looks correct” or gives an unsupported approval is insufficient.

## 8. Acceptance criteria for closing the independent-review gate

The gate may be marked complete only when:
- reviewer qualifications and independence are documented;
- the exact reviewed baseline is recorded;
- all Critical and Major findings are resolved or explicitly accepted by the accountable owner with rationale;
- mathematical derivation and reference case are independently checked;
- test matrix gaps are addressed;
- the reviewer provides a reasoned disposition;
- the Product Owner separately records whether to accept the reviewed formulation.

A reviewer recommendation does not automatically change the model. Any change must be made in a versioned document, then re-reviewed if it affects mathematical semantics.

## 9. Governance state

| Item | State |
|---|---|
| First bounded use case selected | YES — Goal and Time Allocation |
| Five rules accepted as provisional working assumptions | YES — 2026-12-11 |
| Independent reviewer identified / appointed | NO |
| Conflict-of-interest declaration received | NO |
| Independent review performed | NO |
| Mathematical formulation finally approved | NO |
| Solver selected | NO |
| Solver executed | NO |
| Synthetic tests executed | NO |
| Implementation authorized | NO |
| Production use authorized | NO |

**Next action:** identify and appoint a qualified independent reviewer, freeze the exact revised file/commit baseline, provide the review package, and obtain the review record described above. The reviewer must assess O-01 through O-05 as provisional assumptions rather than treating them as final approvals. Until the review and separate Product Owner disposition are recorded, the independent-review gate remains OPEN.

---
**Source basis:** HOS-007 v0.5; HOS-007-OR-DEC-001 v0.3; HOS-007-OR-REVIEW-001 v0.4. This request operationalizes the review process; it does not appoint the reviewer, approve the mathematical model, or grant implementation authority.


## 10. Controlled reviewer handoff package

The handoff is a two-layer package: the immutable mathematical source baseline and the separately versioned review instructions / reporting template.

### 10.1 Handoff index

| Order | Artifact | Purpose | Version / immutable identifier |
|---:|---|---|---|
| 1 | `audits/HOS-007_OPERATIONS_RESEARCH_ARCHITECTURE_2026-12-09.md` | Normative HOS-007 OR architecture and boundaries | v0.5; blob `26958fd39ad40b69acc2e120604fc347b787e070` |
| 2 | `audits/HOS-007_OR_FIRST_USE_CASE_DECISION_BRIEF_2026-12-11.md` | Product Owner's bounded candidate and provisional rules | v0.3; blob `7ee23ea1b4b2ad51d1158256c4e40c0beac32615` |
| 3 | `audits/HOS-007_OR_INDEPENDENT_MATH_REVIEW_PACKAGE_2026-12-11.md` | Corrected model, F-01–F-12, hand-checkable fixture, status contract, OR-T15–OR-T37 | v0.4; blob `5faf1edab43572956b9c42174a03b8177d783112` |
| 4 | This request | Review scope, qualifications, independence, evidence and gate criteria | v0.5; separately versioned on PR #310 |
| 5 | `audits/HOS-007_OR_INDEPENDENT_REVIEW_REPORT_TEMPLATE_2026-12-11.md` | Structured report form for attributable reviewer findings and disposition | Template v0.1; blank by design |

**Frozen mathematical-source commit:** `7d9f07b009e2d75ecd3508c4f308c74c865b8f2e`.

The three source blobs in rows 1–3 are the controlling mathematical inputs. The request and report template are process artifacts and may receive editorial revisions; their exact revisions must be recorded in the reviewer's completed report. A process-artifact update does not silently change the mathematical-source baseline.

### 10.2 Reviewer execution checklist

Before starting:
- [ ] Confirm that the reviewer meets §2 and can independently assess integer optimization.
- [ ] Complete the conflict-of-interest declaration in §3.
- [ ] Record the exact source commit and verify all three source blob SHAs in §4 / §10.1.
- [ ] Record the exact request and report-template revisions received.
- [ ] Agree the publication form of reviewer attribution; do not omit attribution from the controlled record.

During review:
- [ ] Independently derive the model rather than merely paraphrasing it.
- [ ] Independently calculate the reference fixture and show every allocation/objective step.
- [ ] Assess all edge cases in §6 E-03, including the OR-T33–OR-T37 oracles.
- [ ] Assess all result statuses and incumbent-validation rules in §6 E-05.
- [ ] Review OR-T15–OR-T37 as test designs; identify oracle defects and coverage gaps.
- [ ] Challenge O-01 through O-05 as provisional assumptions.
- [ ] Record findings with severity, exact evidence, impact, and required correction.
- [ ] Distinguish mathematical defects, owner decisions, and implementation/solver concerns.

Before submitting:
- [ ] Complete the report template or provide an equivalent attributable report containing every required field.
- [ ] Select exactly one disposition and support it with reasoning.
- [ ] State all limitations, exclusions, and residual risks.
- [ ] Confirm that no solver, implementation, production use, or release is approved by implication.
- [ ] Identify whether any mathematical-source change requires a new baseline and re-review.

### 10.3 Handoff acceptance control

The package is considered **prepared for handoff**, not issued or accepted, when:
- the source baseline is immutable and the three source blobs match;
- the request identifies reviewer qualifications, independence, review evidence, and gate criteria;
- the report template is available;
- the receiving reviewer is subsequently identified and appointed through the applicable governance record.

Current state: package prepared; reviewer not identified or appointed; no conflict declaration received; no review performed; no report submitted.

## 11. Review sequencing and change control

1. Appoint a qualified independent OR reviewer under the OR-R01 / HOS-R08 role mapping. Do not treat an authoring-workflow re-read as independent review.
2. Provide the complete handoff package in §10 and record the exact versions delivered.
3. The reviewer submits an attributable report. Findings are triaged by the accountable owner; the reviewer must not silently edit the controlled model baseline.
4. Any accepted mathematical correction is made in a new versioned source artifact with a new commit/blob baseline. If semantics change, obtain targeted re-review of the changed model and affected tests.
5. The Product Owner records a separate disposition after the independent opinion and findings are addressed.
6. Only after the mathematical gate is closed may solver-candidate evaluation proceed under HOS-007 §14, subject to separate authorization. Solver selection, execution, implementation, production data, and deployment remain separate gates.

**No tests have been executed by preparing this handoff.** OR-T15–OR-T37 remain PLANNED — NOT EXECUTED. No reviewer is appointed, no solver is selected or run, HOS-COV-008 remains MAJOR / OPEN, and implementation / production authorization remains NONE.
