# HOS Specialist Reviewer Acquisition and Acceptance Plan — 2026-12-09

**Status:** PROPOSED — role profiles and selection criteria only; no person has been identified, contacted, appointed, or accepted.  
**Related work:** HOS Governance Model v1.0 (PROPOSED), Authority Decision Packet, Blocker Closure Register, HOS-010 Egress/Withdrawal Contract Verification Matrix.  
**Scope:** HOS-001 through HOS-012, while preserving the explicit exclusion of HOS-003 content from the current review.

> This plan is an acquisition and qualification aid. It does not appoint decision authorities, approve ADRs, constitute independent review, close findings, authorize implementation, or advance document readiness.

## 1. Current staffing position

There is currently no named specialist decision owner, independent reviewer, test owner, adapter owner, or policy/release authority available to this workstream.

The Product Owner remains the product-level acceptance authority under the previously approved governance direction. The Product Owner's self-nomination for Identity and Consent Decision Owner remains subject to a recorded mandate, explicit boundaries, specialist scrutiny, and independent verification. It is not treated as an independent review appointment.

No individual or organization is presumed to have agreed to participate.

## 2. Roles to source

| Role ID | Required role | Minimum competency profile | Primary assignment |
|---|---|---|---|
| HOS-R01 | Recovery / Escalation / Resume Decision Owner | Senior SRE, platform operations, or production reliability experience; incident command; distributed workflow recovery; idempotency; retry/reconciliation; operational risk and runbooks | ADR-HOS-002; recovery, escalation, ambiguous outcomes, resume authority and operational acceptance |
| HOS-R02 | Event-Order / Reconciliation Decision Owner | Principal-level distributed systems or systems architecture experience; event ordering, concurrency, linearizability/serialization concepts, durable receipts, replay, reconciliation and failure semantics | ADR-HOS-003; authoritative chronology and reconciliation decision |
| HOS-R03 | Privacy and Security Specialist Reviewer | Demonstrable privacy engineering and application/security architecture experience; consent and withdrawal controls; data lifecycle, minimization, retention/erasure, threat analysis, auditability and provider due diligence | Review HOS-009/HOS-010 and privacy/security implications across affected documents |
| HOS-R04 | Independent Architecture / Evidence Reviewer | Senior architecture/reliability assurance experience; requirements traceability, interface contracts, verification evidence, failure analysis and formal review reporting | Independent review of architecture claims, source traceability, test adequacy, evidence provenance and unresolved risks |
| HOS-R05 | Operations / Integration Test Owner | Hands-on integration and contract testing; async systems, transport/adapter behavior, fault injection, negative-path testing, reproducible test environments and evidence capture | Own test execution for EWG-01..18 after an adapter and test target are selected |
| HOS-R06 | HOS-012 Policy / Change-Control Owner | Experience governing software change, release management, emergency changes, separation of duties, rollback controls, evidence retention and policy lifecycle | Decide policy ownership and disposition of emergency-change control gaps |
| HOS-R07 | UX / Accessibility / Research Reviewer(s) | Relevant professional experience in usability research, accessibility evaluation, assistive technology, responsive/localized/RTL interfaces and research ethics | HOS-COV-004 and HOS-COV-009 evidence review and study design |
| HOS-R08 | Independent Operations Research / Mathematical Optimization Reviewer | Demonstrable OR, mathematical optimization, or equivalent applied expertise; constrained optimization formulation; integer/linear or mixed-integer programming; objective/constraint validation; feasibility, boundedness, degeneracy/multiple optima; solver termination and numerical-validation semantics; independent hand-checking of small reference cases | HOS-007 first-use-case formulation, decision brief, mathematical review package F-01–F-12, reference fixture, status contract, and OR-T15–OR-T37 planned test matrix |

A single person may cover more than one compatible specialist role only after conflict and competence assessment. A decision author cannot independently verify that same decision. The same individual must not be counted twice to satisfy a required independent-review gate.

**Cross-document role mapping:** HOS-R08 is the acquisition-plan identifier for the separate `OR-R01` role in `HOS_G0_SPECIALIST_REVIEWER_APPOINTMENT_MATRIX_2026-12-10.md`. OR-R01 is a focused G3/HOS-007 specialist gate outside the eight G0 roles; it is neither an additional G0 decision role nor a replacement for RV-08 independent cross-document assurance. The focused OR review may proceed before the deferred full-bundle third-party review, and its completion does not close G0 or authorize implementation.

## 3. Qualification evidence required from each candidate

Before appointment, request only evidence relevant to the proposed role:

1. A short professional profile or CV identifying relevant projects and responsibilities.
2. Two or three concrete examples of comparable work, with confidential details removed.
3. A short explanation of the candidate's proposed review/decision method for the assigned scope.
4. A declaration of current or recent relationships with the author, Product Owner, vendors, implementation providers, and other decision participants.
5. A declaration of any financial, employment, authorship, or delivery conflict affecting independence.
6. Confirmation of availability, expected turnaround, deliverables, and whether the engagement is advisory, decision-owning, testing, or independent assurance.
7. Agreement to record findings, evidence references, limitations, dissent, and residual risks in the repository.

Do not request confidential client material, credentials, production data, or personal information unrelated to qualification.

## 4. Candidate evaluation rubric

Score each criterion from 0 to 4:

- 0 — no evidence;
- 1 — assertion only or weakly relevant;
- 2 — partial evidence;
- 3 — strong, directly relevant evidence;
- 4 — independently verifiable, directly relevant evidence.

| Criterion | Weight |
|---|---:|
| Relevant technical/domain competence | 30% |
| Demonstrated work on comparable systems or assurance scopes | 20% |
| Ability to reason about failure modes and negative paths | 15% |
| Evidence quality, traceability and written review quality | 15% |
| Independence and conflict transparency | 15% |
| Availability and delivery commitment | 5% |

Weighted score = sum of (criterion score / 4 × criterion weight).

**Selection guidance:** 80% or higher is a shortlist threshold, not automatic appointment. Any score below 3/4 for competence or independence is a rejection/hold for a role requiring independent assurance. A conflict that compromises independence is disqualifying for the independent-review role regardless of total score. The Product Owner records the final appointment and scope; specialist decisions remain within delegated authority.

## 5. Independence and separation-of-duties rules

A reviewer is not independent merely because they are a different ChatGPT session, a different model, a second pass by the same author, or a repository collaborator.

For each review, record:

- reviewer identity and relevant qualifications;
- relationship to the document author and decision owner;
- employment, financial, vendor, delivery, or other conflicts;
- exact artifact revisions and evidence examined;
- review questions, findings, severity, and rationale;
- author/owner response and disposition;
- unresolved dissent and residual risk;
- reviewer conclusion and date.

The reviewer must not have authored the decision under review, be accountable for delivering the implementation being assessed, or have a material conflict that undermines impartiality. Any exception requires explicit governance review and cannot be used to satisfy a mandatory independence gate.

## 6. Initial sourcing order

To minimize cost and avoid engaging every specialist at once:

1. Source R08 as a focused, independent specialist gate for HOS-007 before any solver selection or implementation. This review can proceed against the frozen synthetic-only mathematical baseline and does not require a solver or runtime implementation.
2. Source R01 and R02 because ADR-HOS-002 and ADR-HOS-003 are authority dependencies for recovery and event chronology.
3. Source R03 and R04 for privacy/security and independent architecture/evidence assurance. Confirm independence before assigning review work.
4. Source R05 only after the accountable architecture/operations owners select an adapter and reproducible test target. Do not commission execution against an unspecified adapter.
5. Source R06 to resolve HOS-012 policy ownership and emergency/change-control questions.
6. Source R07 when the UX/research validation scope and artifacts are ready for meaningful evaluation.

This order is a procurement sequence, not a change in blocker severity or document priority.

## 7. Review request — reusable brief

**Subject:** Independent specialist review request — Human OS architecture and reliability controls

We are preparing a controlled specialist review of a Human OS architecture document set. We are seeking a reviewer for the specific role and scope described in the attached role profile.

The engagement is expected to produce:
- a revision-specific review of the assigned artifacts;
- a concise findings register with severity, rationale, and exact references;
- verification of relevant assumptions, failure modes, interface contracts, and acceptance evidence;
- a list of unresolved questions, limitations, and residual risks;
- a written recommendation stating whether the reviewed scope is acceptable, conditionally acceptable, or not acceptable, with reasons.

Please provide a brief profile of relevant experience, examples of comparable work, availability, estimated effort, and a conflict-of-interest / independence declaration. No access to production systems, credentials, or personal data is required for the initial qualification stage.

The engagement does not presume approval of any architecture decision or implementation. Any decision authority must be explicitly delegated and recorded separately from the reviewer appointment.

## 8. Engagement stages and deliverables

| Stage | Entry condition | Deliverable | Exit condition |
|---|---|---|---|
| S0 — Qualification | Candidate expresses interest | Profile, experience evidence, conflict declaration, availability | Candidate meets role threshold |
| S1 — Appointment | Product Owner accepts candidate and scope | Recorded role, mandate, boundaries, reviewer independence assessment | Appointment recorded; no implied ADR approval |
| S2 — Evidence handoff | Exact artifact revisions and evidence pack are frozen | Evidence index, source SHAs, questions and acceptance criteria | Reviewer confirms scope and evidence sufficiency |
| S3 — Review / verification | S2 accepted | Findings, test/review results, limitations and residual risks | Findings dispositioned; required retests completed |
| S4 — Decision and acceptance | Required reviews complete | Specialist decision/approval record and Product Owner acceptance record | Applicable governance gates satisfied |

## 9. No-shortcut rules

- Do not mark a role as filled until a named person accepts the appointment and the mandate is recorded.
- Do not call an author self-review an independent review.
- Do not close HOS-XDOC-002 or HOS-COV-003 based on the proposed EWG matrix alone; the adapter, test target, executed results, independent review and owner acceptance are still required.
- Do not change ADR-HOS-001/002/003 from PROPOSED without the authorized decision, rationale, affected-document reconciliation and required reviews.
- Do not change HOS-012 from DRAFT without its policy owner, approvals and evidence.
- Do not advance the 0/12 readiness count based on this plan.
- HOS-R08 must be a real, named, qualified person with a documented conflict/independence assessment; another model, assistant session, author self-review, or solver vendor affiliation alone does not satisfy the independent OR gate.
- The HOS-007 review must identify the exact frozen baseline, examine the objective/variables/constraints and all F-01–F-12 findings, independently hand-check the reference fixture, assess OR-T15–OR-T37 as planned oracles (without claiming they were executed), and return a reasoned ACCEPT / ACCEPT WITH CONDITIONS / REVISE / REJECT disposition with findings and limitations.
- Do not mark OR-T15–OR-T37 executed unless reproducible test artifacts are actually run and recorded. A mathematical review is not a substitute for execution evidence.
- HOS-003 content remains excluded; this plan does not inspect or interpret it.

## 10. Current disposition and next action

**Disposition:** Role profiles and candidate qualification criteria are prepared, including the newly explicit HOS-R08 independent OR / mathematical optimization reviewer role. No candidates are identified or appointed. No reviewer has accepted an engagement. No blocker is closed and no document is approved by this plan.

**Next action:** The Product Owner may use §7 to invite candidates and collect qualification evidence. For HOS-R08, issue the dedicated `HOS-007_OR_INDEPENDENT_REVIEW_REQUEST_2026-12-11.md` against its frozen commit/blob baseline. Once a candidate is supplied, assess the candidate against the relevant role profile and independence criteria before any appointment or repository status change.
