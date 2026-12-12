# HOS G0 Specialist Reviewer Appointment Matrix

**Document ID:** HOS-G0-RAM-001  
**Version:** 0.1  
**Date:** 2026-12-10  
**Status:** PROPOSED GOVERNANCE WORKSHEET — NO PERSON APPOINTED  
**Parent workstream:** PR #310 — `docs/hos-005-010-dependency-map`  
**Related records:** HOS Authority Decision Packet; HOS G0 Decision Resolution Worksheet; HOS-010 Formal Abstract Contract Review  
**Implementation / release authorization:** None

> This matrix defines the competence, independence, evidence, and appointment requirements for the G0 specialist and independent-review roles. It does not identify, contact, nominate, appoint, or approve any person. All names remain TBD until the authorized governance process records an appointment.

## 1. Objective and boundary

The project currently has no appointed specialist reviewers or independent reviewers. G0 cannot be treated as approved merely because the decision questions and draft contracts have been documented.

This matrix makes reviewer acquisition actionable by defining:
- the expertise required for each decision area;
- the exact artifacts and claims each reviewer must inspect;
- independence and conflict-of-interest requirements;
- the durable evidence required to recognize an appointment and completed review;
- role-separation constraints so that authorship, product ownership, implementation, and independent review are not conflated.

A reviewer evaluates the decision and its evidence. A reviewer does not automatically become the decision owner, policy authority, release authority, or product approver.

## 2. Role and competence matrix

| Role ID | Required review role | Required competence / experience | Review scope | G0 decisions | Minimum review output | Appointment status |
|---|---|---|---|---|---|---|
| RV-01 | Identity and consent architecture specialist | Identity lifecycle, consent-state authority, authorization boundaries, revocation propagation, platform identity integration, threat modeling. | Authority separation between platform consent-state writer, LifeConsent capability, and egress/withdrawal ordering; identity and consent failure modes. | G0-D04, G0-D05 | Written semantic review; authority-boundary challenge; unresolved risks and required corrections. | TBD — not appointed |
| RV-02 | Privacy / data governance specialist | Privacy engineering, purpose limitation, data-flow governance, withdrawal, retention, lawful/contractual controls as applicable, privacy risk assessment. | Effective withdrawal semantics, post-fence processing/handoff restrictions, evidence retention, factual event vs compliance disposition, emergency policy safeguards. | G0-D03, G0-D05, G0-D08 | Privacy impact review; explicit acceptance conditions; unresolved privacy risks. | TBD — not appointed |
| RV-03 | Distributed-systems / transaction-consistency specialist | Distributed transactions, concurrency, linearization points, idempotency, durable state, crash recovery, event ordering, ambiguous commit outcomes. | F/B/C/R semantics; FENCE_COMMIT_UNKNOWN; same-request status query; event order versus later commit chronology; retry/replay safety. | G0-D01, G0-D03, G0-D04, G0-D06 | State/transition review; counterexample challenge; consistency assumptions and proof obligations. | TBD — not appointed |
| RV-04 | Integration / transport security specialist | Server-side transport boundaries, HTTP/streaming/queue semantics as relevant, delivery guarantees, TLS/security controls, observability and transport failure modes. | Exact Server Egress Boundary; assurance levels; positive/negative boundary evidence; candidate adapter evidence contract and blind spots. | G0-D02, G0-D03, G0-D07 | Boundary-specific review; evidence sufficiency assessment; candidate stop conditions. | TBD — not appointed |
| RV-05 | SRE / service recovery specialist | Production operations, incident response, recovery orchestration, queue/replay operations, idempotent retries, escalation, observability, service containment. | EGRESS_OUTCOME_UNKNOWN, same-attempt recovery, retry/resume authority, missed evidence, outage containment, operational runbooks. | G0-D01, G0-D04, G0-D06, G0-D08 | Recovery and escalation review; operational failure-path assessment; runbook requirements. | TBD — not appointed |
| RV-06 | Formal methods / verification specialist | State-machine specification, temporal logic, safety/liveness properties, refinement, model checking, counterexample analysis, assumptions management. | Formal ordering state machine, INV-01..15, CE catalogue, EWG fixture consistency, proof/model-checking readiness. | G0-D01 through G0-D07 as applicable | Independent specification critique; property/assumption review; executable-model readiness assessment. | TBD — not appointed |
| RV-07 | Governance / change-control specialist | Policy governance, delegated authority, controlled amendments, emergency change, approval records, auditability, separation of duties. | HOS-012 policy ownership, non-waivable controls, retrospective completion window, escalation/containment, release and incident authority. | G0-D08 and governance aspects of G0-D05/G0-D06 | Policy-control review; role/authority completeness; effective approval requirements. | TBD — not appointed |
| RV-08 | Independent cross-document assurance reviewer | Architecture assurance across identity, privacy, integration, operations, and requirements traceability; demonstrable independence from the reviewed work. | Cross-document consistency and evidence sufficiency across the selected G0 decisions, ADRs, state model, EWG, and RTM. | All applicable G0 decisions | Independent review report with findings, evidence references, limitations, and explicit disposition. | TBD — not appointed |

## 2A. Separate HOS-007 specialist gate — outside G0 role count

The HOS-007 independent Operations Research review is a **separate G3 specialist gate**, not one of the eight G0 decision-review roles and not a substitute for RV-08 independent cross-document assurance.

| Role ID | Cross-reference | Required review role | Required competence / experience | Review scope | Minimum review output | Appointment status |
|---|---|---|---|---|---|---|
| OR-R01 | HOS-R08 in the Specialist Reviewer Acquisition Plan | Independent Operations Research / Mathematical Optimization Reviewer | Demonstrable OR or mathematical-optimization expertise; constrained and integer/mixed-integer optimization; objective/constraint verification; feasibility, boundedness, multiple optima, solver termination semantics, numerical validation, and independent hand-checking | HOS-007 v0.5; first-use-case decision brief v0.3; mathematical review package v0.4; findings F-01–F-12; frozen reference fixture; status contract; planned OR-T15–OR-T37 matrix | Attributable independent review with conflict declaration, exact baseline SHAs, independent derivation/reference calculation, severity-ranked findings, test-oracle assessment, limitations, and reasoned ACCEPT / ACCEPT WITH CONDITIONS / REVISE / REJECT disposition | TBD — not appointed |

**Separation rule:** OR-R01 reviews the mathematical model and its OR evidence only. RV-08 remains responsible for the later independent cross-document assurance within its defined G0 scope. Neither role can satisfy the other's gate. The focused OR review may proceed before full-bundle third-party review because it is a prerequisite input to G3, not the deferred full-bundle assurance exercise. No solver selection, solver execution, test execution, implementation, or production authorization follows from the appointment or review alone.

**Competence rule:** A title, certification, employer, or self-description alone is not sufficient evidence of competence. The appointment record must summarize relevant project experience or demonstrable work samples appropriate to the review scope. Do not request or store unnecessary sensitive personal information.

## 3. Decision-to-review coverage

| Decision | Primary specialist review | Additional required review | Independent assurance |
|---|---|---|---|
| G0-D01 — C/R commit semantics | RV-03 | RV-05; RV-06 | RV-08 |
| G0-D02 — Server Egress Boundary | RV-04 | RV-03; RV-06 | RV-08 |
| G0-D03 — F/B ordering and post-fence truth | RV-03; RV-02 | RV-04; RV-06 | RV-08 |
| G0-D04 — ambiguous fence commit | RV-01; RV-03 | RV-05; RV-06 | RV-08 |
| G0-D05 — identity/consent/egress authority | RV-01 | RV-02; RV-04; RV-07 | RV-08 |
| G0-D06 — recovery/escalation/resume | RV-05 | RV-03; RV-02; RV-07 | RV-08 |
| G0-D07 — adapter eligibility/evidence | RV-04 | RV-03; RV-05; RV-06 | RV-08 |
| G0-D08 — emergency-change policy | RV-07 | RV-02; RV-05 | RV-08 |

The coverage table defines the minimum competence areas, not a requirement to appoint eight different individuals in every circumstance. Combining roles is permissible only where the person demonstrably meets each competence requirement and the combination does not compromise independence or create self-review. RV-08 must remain independent of the decision owner, artifact author for the reviewed decision, and implementation owner for the same subject.

## 4. Independence and conflict-of-interest rules

An independent reviewer must:
1. Not be the author of the decision proposal or the person whose work is being independently accepted.
2. Not be the accountable decision owner for the same decision.
3. Not be the sole implementer or operator whose own implementation is being evaluated.
4. Disclose relevant financial, reporting-line, delivery, vendor, or personal conflicts.
5. Have access to the exact versioned artifacts and evidence under review.
6. Be free to record dissenting findings without approval from the artifact author.
7. Record whether the review is independent, partially independent with stated limitations, or not independent.

A person may provide specialist consultation while not qualifying as the independent reviewer. Those two contributions must be labeled separately.

The Product Owner may provide product-level acceptance and nominate decision owners, but must not be represented as the independent reviewer of their own nomination or product decision. The Product Owner's Identity and Consent self-nomination remains nomination-only until the formal mandate and required specialist/independent reviews are recorded.

## 5. Appointment record — required fields

No appointment is effective for G0 until the following record is completed and stored in a durable governance location:

| Field | Required content |
|---|---|
| Appointment ID | Stable identifier linked to the role ID and decision IDs. |
| Appointee | Confirmed name and professional role; do not infer from GitHub identity. |
| Appointing authority | Name/role and durable mandate reference of the person authorized to appoint. |
| Competence evidence | Relevant experience, qualifications, or demonstrable work evidence matched to the required competence. |
| Scope | Exact G0 decisions, artifacts, and review boundaries. |
| Authority limits | Explicit statement that reviewer status does not grant decision, implementation, release, or policy authority unless separately appointed. |
| Independence statement | Authorship/implementation/decision-owner relationship and conflict disclosures. |
| Access and version baseline | Exact artifact versions/SHAs supplied for review. |
| Review deliverable | Required report format, findings severity, evidence references, and due date. |
| Acceptance of appointment | Explicit acceptance by the appointee. |
| Effective date and record location | Durable reference and date. |
| Replacement / recusal path | Who appoints a substitute and how conflicts are handled. |

## 6. Review deliverable requirements

Each specialist review report must identify:
- role ID, reviewer, appointment ID, and competence scope;
- exact document versions, blob SHAs, sections, and related RTM/EWG identifiers inspected;
- questions answered and evidence examined;
- findings with severity, rationale, and reproducible references;
- assumptions, exclusions, and unavailable evidence;
- whether the proposed decision is technically/policy coherent within the review scope;
- mandatory conditions before acceptance;
- explicit disposition: `NO OBJECTION WITHIN SCOPE`, `OBJECTION`, or `INCONCLUSIVE`.

These dispositions are review outcomes, not ADR approval states. A “no objection” cannot waive a required test, appoint an authority, close another reviewer's finding, or authorize implementation.

The independent cross-document report must additionally check that:
- the selected decision is consistent across normative HOS clauses and companion audit artifacts;
- no draft audit artifact silently becomes normative policy;
- F, B, C, R, UNKNOWN, and effective withdrawal retain consistent meanings;
- RTM source lineage and acceptance evidence match the actual governed document versions;
- all known dissent and residual risks remain visible.

## 7. Acquisition workflow

1. The Product Owner identifies an authorized appointing route and records the mandate source.
2. The appointing authority identifies potential candidates against the role competence criteria; no candidate is presumed available or qualified.
3. Competence evidence and conflicts are assessed against the exact role and scope.
4. The candidate explicitly accepts or declines the appointment.
5. The appointment record is created and reviewed for separation-of-duties compliance.
6. The reviewer receives a frozen version baseline and review questions.
7. The reviewer submits a signed or otherwise attributable report with evidence references.
8. Findings are dispositioned by the authorized decision owner; the reviewer does not self-close the decision.
9. RV-08 performs the independent cross-document assurance after specialist findings are reconciled.
10. G0 closure is considered only through the documented governance process and the G0 exit criteria.

Do not describe this workflow as executed until candidate identification, appointment, acceptance, and review artifacts actually exist.

## 8. Current appointment and acquisition status

| Role | Named appointee | Appointment accepted | Review completed | Current status |
|---|---|---|---|---|
| RV-01 Identity and consent | TBD | No evidence | No | NOT APPOINTED |
| RV-02 Privacy / data governance | TBD | No evidence | No | NOT APPOINTED |
| RV-03 Distributed systems | TBD | No evidence | No | NOT APPOINTED |
| RV-04 Integration / transport security | TBD | No evidence | No | NOT APPOINTED |
| RV-05 SRE / recovery | TBD | No evidence | No | NOT APPOINTED |
| RV-06 Formal methods | TBD | No evidence | No | NOT APPOINTED |
| RV-07 Governance / change control | TBD | No evidence | No | NOT APPOINTED |
| RV-08 Independent cross-document assurance | TBD | No evidence | No | NOT APPOINTED |
| OR-R01 Independent OR / mathematical optimization reviewer (separate G3 gate; not a G0 role) | TBD | No evidence | No | NOT APPOINTED |

No outreach, candidate screening, appointment, or completed review is claimed by this document.

## 9. G0 gate effect

Until the required roles are appointed and reviews completed:
- G0 remains BLOCKED / NOT APPROVED.
- ADR-HOS-001/002/003 remain PROPOSED.
- The eight G0 decision rows remain unresolved unless separately accepted with recorded evidence.
- EWG-01..18 remain NOT RUN; EWG-17c remains proposed and NOT RUN.
- No concrete adapter is selected or verified.
- No implementation, deployment, or release authorization is granted.
- Internal readiness remains 0/12.
- Third-party review remains deferred until the agreed internal-readiness condition is met.

**Scope exclusion:** HOS-003 source content remains outside this work. This matrix does not fetch, open, or review HOS-003 and makes no claim about its contents.

---

**Next controlled step:** use the role criteria to identify eligible candidates through the authorized project governance route. Do not populate names or mark appointments effective without the required mandate, competence, conflict, and acceptance evidence.
