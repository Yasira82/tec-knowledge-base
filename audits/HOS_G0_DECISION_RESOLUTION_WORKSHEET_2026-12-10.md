# HOS G0 Decision Resolution Worksheet

**Document ID:** HOS-G0-DRW-001  
**Version:** 0.1  
**Date:** 2026-12-10  
**Status:** PROPOSED WORKSHEET — NO DECISIONS APPROVED  
**Parent workstream:** PR #310 — `docs/hos-005-010-dependency-map`  
**Related records:** HOS Authority Decision Packet; HOS-010 Formal Abstract Contract Review; Formal Ordering State Machine & Failure Model; Formal Verification Readiness & Counterexample Plan; Boundary & Ordering Protocol Decision Record  
**Implementation authorization:** None  
**Release authorization:** None  
**Formal execution:** None

> This worksheet structures the unresolved G0 decisions. It does not select an option, appoint an authority, approve an ADR, close a blocker, or authorize implementation. Blank decision and evidence fields are intentional. A proposal becomes an accepted decision only through the project's recorded governance process and required independent review.

## 1. Purpose and decision discipline

G0 must resolve the semantic and authority questions that determine whether an executable formal model can be meaningfully specified. The current abstract artifacts are documentation proposals, not an approved protocol.

Each row below separates four things:

1. **Decision content:** the exact question and candidate directions that require evaluation.
2. **Accountability:** the formally mandated decision owner and the required specialist/independent reviewers.
3. **Evidence:** what must exist before the decision can be accepted.
4. **Downstream gate:** what remains blocked until the decision is recorded and verified.

Candidate directions are evaluation prompts, not recommendations. The worksheet deliberately does not infer a preferred option from the current draft model.

## 2. G0 decision register

| ID | Decision area | Exact decision required | Candidate directions to evaluate (not selected) | Accountable owner required | Required review | Minimum decision evidence | Downstream gate while unresolved |
|---|---|---|---|---|---|---|---|
| G0-D01 | Meaning of terminal commit C and recovery commit R | Define whether C and R are distinct semantic facts; specify when each is created, whether recovery may atomically include C, and what durable record proves each fact. | A. Separate logical events with potentially shared physical transaction; B. Separate logical and physical commits; C. Another explicitly justified model. | ADR-HOS-003 accountable architecture/operations authority, coordinated with integration owner. | Independent architecture and data-consistency review; privacy/operations review where ordering affects withdrawal. | State-transition table; crash-point analysis; transaction-boundary statement; durable evidence schema; counterexamples showing that commit chronology cannot be mistaken for original F/B order. | Executable model of commit/recovery semantics; adapter contract acceptance; recovery implementation design. |
| G0-D02 | Server Egress Boundary and assurance level | Define the exact observable event B for each in-scope transport, and distinguish local submission, server transport acceptance, remote receipt, remote application acceptance, and device delivery/display. | A. One explicitly bounded server-side acceptance event; B. Transport-specific boundary definitions; C. A layered boundary contract with separate assurance claims. | ADR-HOS-003 authority with the accountable integration/transport owner. | Independent integration/security review; evidence/provenance review. | Boundary definition per candidate transport; positive and negative evidence sources; observer coverage and blind spots; proof that queue acceptance or a generic success response is not overstated as downstream delivery. | Candidate adapter selection and EWG test-harness design; no transport may be called verified before this gate. |
| G0-D03 | F/B ordering and post-fence factual truth | Define how the system records a boundary event accepted after durable fence F, or accepted without successful final-boundary validation, while preserving both factual outcome and policy violation. | A. Separate factual event and compliance disposition records; B. An equivalent representation proving neither fact is lost; C. Another model with explicit non-erasure guarantees. | ADR-HOS-003 authority, with the consent/withdrawal authority consulted. | Independent privacy, evidence-integrity, and integration review. | Formal mapping for BEFORE_FENCE, AFTER_FENCE, and UNRESOLVED; append-only/auditable evidence rules; counterexamples proving that post-fence acceptance cannot be relabelled as suppression or compliant success. | Safety-property acceptance and model-checking assertions; EWG assertions for post-fence transport acceptance. |
| G0-D04 | Ambiguous durable fence result | Define the stable withdrawal-request identity, idempotency behavior, authoritative same-request status query, and proof required to resolve FENCE_COMMIT_UNKNOWN to FENCED or FENCE_UNCONFIRMED. | A. Stable request ID plus authoritative status lookup; B. Durable operation record with an equivalent idempotent query; C. Another mechanism that proves same-operation identity and definitive commit/non-commit status. | Identity/Consent authority for the request identity and fence semantics, coordinated with the egress-ordering authority and platform/storage owner. | Independent identity/security and distributed-systems review. | Request-ID lifecycle; idempotency contract; status-query authority and consistency guarantees; timeout/crash/retry traces; proof rules for both definitive outcomes; explicit unresolved state when proof is unavailable. | EWG-17c executable fixture; fence-state model; any retry/resume behavior. No ambiguous result may be treated as a confirmed non-commit. |
| G0-D05 | Identity, consent, capability, and egress authority boundaries | Assign distinct responsibilities for platform consent-state authority, LifeConsent capability, and Egress/Withdrawal Ordering Authority; define the permitted coordination and conflict-resolution rule. | A. One authority owns consent state and a distinct authority orders egress; B. A delegated authority model with explicit mandate and arbitration; C. Another documented separation that preserves single, unambiguous authority for each operation. | ADR-HOS-001 Identity and Consent Decision Owner; the Product Owner's self-nomination remains nomination-only pending formal mandate. | Identity, Life, privacy, platform/security specialists and an independent reviewer. | Mandate source; scope and non-overlapping responsibilities; write/read/version/fence ownership; conflict and outage behavior; escalation path; affected-document and RTM reconciliation. | ADR-HOS-001 acceptance; consent/fence integration model; authorization for affected implementation paths. |
| G0-D06 | Recovery, escalation, retry, and resume authority | Name who may investigate, reconcile, retry, suppress, or resume an EGRESS_OUTCOME_UNKNOWN attempt, and under what evidence and authorization. | A. One accountable recovery authority; B. Split operational and policy approval with explicit handoff; C. Another role model with unambiguous stop/resume powers. | ADR-HOS-002 formally authorized operations/security/platform authority. | Independent privacy, security, integration, and service-operations review. | Named role and mandate; escalation and timeout policy; same-attempt-only recovery rules; retry/idempotency limits; evidence required to resume; containment when authority or evidence is unavailable. | Recovery state machine, operational runbook, EWG recovery cases, and any production recovery path. |
| G0-D07 | Concrete adapter eligibility and evidence sufficiency | Decide what evidence qualifies a concrete transport adapter for a bounded implementation candidate, without assuming a generic pattern is feasible. | A. Select one candidate only after its dossier passes all gates; B. Compare multiple candidates under a common evidence contract; C. Defer adapter selection until a prerequisite platform capability exists. | Accountable integration/transport owner, once appointed. | Independent integration/security reviewer plus evidence/provenance reviewer. | Candidate dossier; exact boundary; atomicity/order proof; durable attempt ledger; receipt/query/idempotency semantics; cancellation/replay behavior; failure-mode coverage; EWG results with artifacts; documented blind spots. | Adapter selection, EWG execution, implementation authorization assessment. Pattern-level feasibility is not candidate verification. |
| G0-D08 | HOS-012 emergency-change policy authority and minimum controls | Decide where the emergency procedure is governed and who owns policy, incident authorization, retrospective review, evidence completion, and missed-window escalation. | A. Normative controls reside in HOS-012; B. HOS-012 mandates a version-controlled emergency runbook; C. A split model with explicit precedence and amendment control. | Formally appointed HOS-012 policy owner and release/emergency incident authority. | Independent policy reviewer; security/privacy/operations and affected domain owners. | Non-waivable minimum baseline; maximum retrospective completion window; missed-window escalation and containment; incident authority; independent reviewer; evidence-retention owner; amendment authority; versioned effective approval. | Effective emergency-change procedure and any emergency release/change authorization. HOS-012 remains draft until its own approval process is satisfied. |

## 3. Required decision record fields

For every G0-Dxx item, the final record must contain all fields below. A meeting note or informal chat confirmation is not a substitute for a durable decision record.

- Decision ID and exact question.
- Decision owner name/role and durable source of mandate.
- Decision scope, exclusions, delegated powers, and escalation path.
- Options considered, including rejected options and reasons.
- Selected option and rationale, or an explicit deferral with containment.
- Normative consequences and affected HOS clauses, ADRs, contracts, state-machine variables, RTM rows, and EWG cases.
- Assumptions, dependencies, failure behavior, and unresolved risks.
- Specialist review evidence and independent-reviewer identity.
- Conflict-of-interest / independence assessment.
- Required acceptance evidence and its artifact references.
- Approval date, effective version, and authorized signatories.
- Conditions for reopening, amendment, rollback, or supersession.

## 4. Authority and reviewer acquisition status

The current project context records that no specialist reviewers have yet been appointed. Do not populate names by inference and do not treat repository authorship, merge permission, or product ownership as specialist approval.

| Role | Current disposition | Evidence required before authority is effective |
|---|---|---|
| Product Owner / product-level acceptance | Confirmed as the user's stated governance role for product-level acceptance; does not replace specialist authority or independent review. | Durable project mandate and scope reference. |
| Identity and Consent Decision Owner | Product Owner self-nomination recorded; not yet an effective appointment. | Formal mandate, boundaries, escalation path, specialist review, independent verification. |
| Egress/Withdrawal Ordering Authority | TBD. | Formal appointment and explicit ordering scope. |
| Recovery/Escalation Authority | TBD. | Formal appointment, stop/resume powers, and operational mandate. |
| Integration/Transport Owner | TBD. | Named accountable owner for candidate transport and evidence contract. |
| HOS-012 Policy Owner | TBD. | Formal policy ownership and amendment authority. |
| Release/Emergency Incident Authority | TBD. | Explicit release and incident mandate. |
| Independent reviewers | Not appointed. | Named reviewers, relevant competence, independence/conflict assessment, and recorded review outputs. |

**No reviewer acquisition is claimed by this worksheet.** The absence of reviewers is a real governance dependency, not a documentation gap that can be closed by wording.

## 5. G0 exit criteria

G0 may be proposed for closure only when all applicable criteria below are evidenced. A completed worksheet alone is insufficient.

1. All G0-D01 through G0-D08 decisions are either accepted through the authorized process or explicitly deferred with a safe, documented containment boundary.
2. Every decision owner has an effective mandate, scope, and escalation path.
3. Required specialist and independent reviewers are named and have completed their reviews.
4. ADR-HOS-001/002/003 are reconciled with the selected decisions and approved only through their defined lifecycle.
5. The abstract state machine, invariants, failure model, counterexample plan, EWG fixtures, adapter evidence contract, and affected normative clauses are mutually consistent.
6. RTM rows identify accountable owners, verification methods, and acceptance evidence; no status is advanced without evidence.
7. All semantic ambiguities that would change the meaning of F, B, C, R, UNKNOWN, or effective withdrawal are resolved or explicitly bounded.
8. A formal G0 closure record identifies what is approved, what remains blocked, and the exact next authorized stage.

## 6. Prohibited inferences and actions

Until the relevant gates are satisfied:

- Do not run or report executable formal verification as an approved protocol proof.
- Do not infer that a proposed invariant is a validated system property.
- Do not select or certify an adapter from pattern-level analysis.
- Do not infer that missing receipts, callbacks, logs, or queue entries prove non-egress.
- Do not convert FENCE_COMMIT_UNKNOWN into FENCE_UNCONFIRMED without definitive same-request non-commit evidence.
- Do not erase a factual post-fence boundary acceptance; record factual outcome and compliance disposition separately.
- Do not let reconciliation commit chronology stand in for proof of original F/B order.
- Do not treat the Product Owner's product-level acceptance as a substitute for specialist decision ownership or independent review.
- Do not change ADR status, mark blockers closed, authorize implementation, or authorize release solely because this worksheet is complete.

## 7. Current disposition

| Item | Status |
|---|---|
| Worksheet | Created as proposed decision aid; no decisions selected |
| G0-D01..D08 | OPEN — decision and evidence fields unresolved |
| Decision-owner appointments | Incomplete |
| Specialist reviewers | Not appointed |
| Independent reviewers | Not appointed |
| ADR-HOS-001/002/003 | PROPOSED — no status change |
| EWG-01..18 | NOT RUN |
| EWG-17c | PROPOSED — NOT RUN |
| G0 | BLOCKED / NOT APPROVED |
| Internal readiness | 0/12 |
| Third-party review | DEFERRED |
| Implementation / release authorization | None |

**Scope note:** This worksheet relies on the already-inspected authority and HOS-010 review artifacts. It does not fetch, open, or review the excluded HOS-003 source document. No claim about that document's content is made.

---

**Next controlled step:** obtain and record the required authority/reviewer appointments, then process the decisions in dependency order. Do not start G1 executable modeling until G0 closure is evidenced.
