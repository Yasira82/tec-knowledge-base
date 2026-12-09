# TEC Life — Architecture Decision Records

> **Document ID:** HOS-011  
> **Version:** 0.2  
> **Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
> **Governance State:** Pending Explicit Owner Approval  
> **Date:** 2026-12-09  
> **Implementation Authorization:** None

## 1. Purpose

HOS-011 defines the Architecture Decision Record (ADR) system for TEC Life Human OS. It provides a durable, reviewable record of material architecture decisions, including the context, alternatives, rationale, consequences, authority, and current status.

HOS-011 records decisions; it does not independently approve them, replace domain specifications, or authorize implementation.

## 2. Scope

An ADR is required for a material decision that changes or constrains one or more of:
- system boundaries, ownership, or source-of-truth authority;
- canonical domain concepts or lifecycle semantics;
- evidence eligibility, provenance, confidence, invalidation, or retention;
- engine responsibilities, computation methods, or solver selection;
- privacy, consent, withdrawal, deletion, audit, or operator authority;
- API/event contracts, trust boundaries, ordering, retries, or external egress;
- UX behavior that changes user expectations, consent, or decision authority;
- security, reliability, availability, or data-integrity guarantees;
- deployment topology, migration, release, or rollback strategy.

Routine editorial changes that do not alter normative meaning do not require a standalone ADR, but must still follow HOS-012 change control.

## 3. ADR lifecycle

Each ADR uses one of these statuses:
- **PROPOSED** — decision submitted for review; no authority to implement.
- **ACCEPTED** — approved by the named decision authority; implementation still requires HOS-012 authorization.
- **REJECTED** — considered and explicitly not selected.
- **DEFERRED** — intentionally postponed with a review trigger or date.
- **SUPERSEDED** — replaced by a later accepted ADR; the superseding ADR must link back.
- **WITHDRAWN** — proposal withdrawn before acceptance.

Status changes must be traceable. An accepted ADR must not be silently edited into a different decision; material changes require a new ADR that supersedes it.

## 4. Required ADR structure

Every ADR must include:

1. **Identifier and title** — stable ID such as ADR-HOS-NNN.
2. **Status and dates** — proposed, accepted, rejected, deferred, superseded, or withdrawn; created and updated dates.
3. **Decision authority** — accountable owner and required reviewers.
4. **Context** — problem, constraints, source evidence, and why a decision is needed.
5. **Decision drivers** — requirements and invariants that materially affect the choice.
6. **Options considered** — viable alternatives, including doing nothing where relevant.
7. **Decision** — precise normative statement, scope, and applicability.
8. **Rationale** — why the selected option best satisfies the decision drivers.
9. **Consequences** — benefits, trade-offs, risks, operational effects, and migration implications.
10. **Affected artifacts** — HOS documents, repository paths, APIs, schemas, services, UX, and runbooks.
11. **Verification** — evidence required to show the decision is correctly reflected.
12. **Related decisions** — dependencies, conflicts, and supersession links.

## 5. Decision authority and review

- The decision authority must be explicitly named by role or accountable owner; a contributor or reviewer is not automatically the decision authority.
- Security, privacy, data ownership, and consent decisions require review by the relevant accountable authority.
- A decision affecting multiple domains requires review from each materially affected domain owner.
- No ADR may claim that legal, privacy, security, or compliance review occurred unless evidence identifies the review and its scope.
- Where authority is unresolved, the ADR remains PROPOSED or DEFERRED and the dependent implementation remains blocked.

## 6. Relationship to HOS documents

- HOS-001 defines the overall architecture principles and document hierarchy.
- HOS-002 through HOS-010 define the domain requirements and architecture contracts.
- HOS-011 records material decisions arising from those documents.
- HOS-012 controls how accepted decisions and document changes move through review and release.

An ADR may clarify a domain specification but must not silently contradict it. If an accepted decision changes a normative requirement, the affected HOS document must be revised through HOS-012 and cross-linked to the ADR.

## 7. Repository and traceability rules

- ADRs must have stable identifiers and remain discoverable in TEC KB.
- Accepted ADRs must link to the exact document versions and implementation artifacts they govern.
- Superseded ADRs remain preserved as historical records.
- No decision is considered implemented merely because its ADR is accepted.
- No ADR may be assigned a C-NN identifier unless the repository's separate governance rules explicitly require it.

## 8. Open ADR candidates

The following are candidates for ADRs, not accepted decisions:
- final authority boundary between Identity consent state and LifeConsent;
- operational recovery and escalation ownership for `EGRESS_OUTCOME_UNKNOWN`;
- representation of proven transport-boundary event order versus later audit/reconciliation-commit chronology under ambiguous egress;
- selection of the first bounded OR use case and solver evaluation criteria;
- any decision to introduce new persistent entities, services, databases, or external providers;
- release approval authority and separation of duties.

Each candidate requires context, alternatives, an identified decision authority, and evidence before acceptance.

## 9. Proposed ADR records — unresolved implementation blockers

The following records are intentionally **PROPOSED**. They preserve unresolved authority questions; they do not select an option, assign an accountable owner, or authorize implementation.

### ADR-HOS-001 — Life consent-state authority and LifeConsent relationship

- **Status:** PROPOSED — decision authority not yet identified.
- **Context:** C-17 identifies Identity as the consent-state owner, while the inspected TEC Life inventory includes the LifeConsent capability. The authoritative relationship, write authority, and projection/replication semantics are not established by the current documentation.
- **Decision:** OPEN — no authority model is selected in this ADR.
- **Options:** To be assessed by the authorized platform and Identity/Life owners; no option is presumed.
- **Affected artifacts:** HOS-002, HOS-004, HOS-009, HOS-010, C-17, and any later implementation contract.
- **Implementation gate:** Permission evaluation, consent mutation, withdrawal enforcement, and protected egress remain blocked until the authorized decision is recorded and the affected specifications are reconciled.
- **Required evidence:** Explicit decision by the authorized platform owner, documented write authority and relationship semantics, and consistent updates to affected specifications.
- **Created / updated:** 2026-12-09.
- **Decision authority:** TBD — authorized platform/Identity-Life authority must be explicitly named; no contributor or reviewer is presumed to hold this authority.
- **Required reviewers:** TBD — accountable Identity, Life, privacy, and platform reviewers, as designated by the authority.
- **Decision drivers:** C-17 source-of-truth constraints; existing LifeConsent capability; single-write-authority integrity; consistent permission reads and revocation propagation; fail-closed behavior.
- **Options considered:** Not yet assessed. The authorized decision authority must document viable alternatives, including no change, before selecting an option.
- **Rationale:** No option is selected because the accountable authority and verified ownership model have not been established.
- **Consequences:** Consent-dependent permission evaluation, mutation, withdrawal enforcement, and protected egress remain blocked from implementation authorization.
- **Verification:** Review the approved authority decision and reconcile HOS-002, HOS-004, HOS-009, HOS-010, and applicable implementation contracts; evidence pending.
- **Related decisions:** ADR-HOS-002; C-17; any superseding consent-authority ADR.

### ADR-HOS-002 — Recovery and escalation ownership for EGRESS_OUTCOME_UNKNOWN

- **Status:** PROPOSED — operational authority not yet identified.
- **Context:** HOS-004/HOS-010 require unresolved egress outcomes to remain unknown until reconciled by verifiable evidence. HOS-009 requires immediate withdrawal fencing independent of that reconciliation. The accountable recovery owner, escalation path, service levels, and resume criteria are not assigned.
- **Decision:** OPEN — no recovery owner, retry policy, or resume authority is selected in this ADR.
- **Options:** To be assessed by the authorized operations/security and platform authorities; no option is presumed.
- **Affected artifacts:** HOS-004, HOS-009, HOS-010, operational runbooks, and any protected transport adapter contract.
- **Implementation gate:** Production protected-egress enablement remains blocked until recovery ownership, escalation, retry/reconciliation controls, and resume authority are explicitly assigned and verified. Withdrawal fencing must remain independently effective.
- **Required evidence:** Named accountable role, escalation/on-call path, reconciliation and retry criteria, resume authorization, and test evidence for ambiguous outcomes and concurrent withdrawal.
- **Created / updated:** 2026-12-09.
- **Decision authority:** TBD — authorized operations/security and platform authority must be explicitly named.
- **Required reviewers:** TBD — accountable privacy, security, integration, and service-operations reviewers, as designated by the authority.
- **Decision drivers:** Immediate withdrawal fencing; no fabricated transport ordering; durable and idempotent reconciliation; fail-closed protected release; explicit recovery and resume authority.
- **Options considered:** Not yet assessed. The authorized operations/platform authority must document viable ownership and recovery models, including escalation and unresolved-outcome handling, before selection.
- **Rationale:** No owner or recovery model is selected because the accountable operational authority and service responsibility have not been assigned.
- **Consequences:** Production protected-egress enablement remains blocked; unresolved outcomes must remain unknown and subsequent protected handoffs remain blocked for the affected scope. Withdrawal fencing must remain independently effective.
- **Verification:** Verify named accountability, escalation/on-call path, reconciliation/retry criteria, resume authorization, and scenario evidence for ambiguous outcomes and concurrent withdrawal; evidence pending.
- **Related decisions:** ADR-HOS-001; HOS-004 egress/withdrawal ordering contract; HOS-009 withdrawal policy; HOS-010 adapter contract.

These proposed records are not accepted decisions. Their status may change only through the authority and review process in §§3–5 and the change controls in HOS-012.
### ADR-HOS-003 — Event-order proof versus reconciliation-commit order

- **Status:** PROPOSED — ordering representation not selected.
- **Created / updated:** 2026-12-09.
- **Context:** HOS-004 requires immediate durable withdrawal fencing even when a prior transport outcome is unresolved. A durable receipt may be reconciled after the withdrawal fence and may later prove that transport acceptance occurred before the fence. The audit model must not delay withdrawal, fabricate total order, or confuse the time a reconciliation record is committed with the order in which the underlying boundary events occurred.
- **Decision authority:** TBD — accountable architecture and privacy/operations authorities must be explicitly identified.
- **Required reviewers:** TBD — HOS-004 evidence owner, HOS-009 privacy/governance owner, HOS-010 integration/security owner, and operational recovery authority.
- **Decision drivers:** Immediate withdrawal; verifiable transport-boundary evidence; durable auditability; no fabricated chronology; idempotent reconciliation; fail-closed behavior.
- **Options considered:** Not yet assessed. Candidate approaches must distinguish event-order proof from audit append/commit chronology, or demonstrate that one ordering reference validly represents both under crash and recovery.
- **Decision:** OPEN — no sequence model, receipt format, or reconciliation representation is selected.
- **Rationale:** Selection is deferred because the current specifications do not establish whether a single monotonic sequence can truthfully represent both actual boundary-event order and later audit-commit order.
- **Consequences:** Protected egress remains blocked from implementation authorization until the representation is specified and verified. Withdrawal fencing remains immediate and independent. If ordering cannot be proven, the prior attempt remains EGRESS_OUTCOME_UNKNOWN.
- **Affected artifacts:** HOS-004 §§10.3, 10.4, 16–17; HOS-009 §§8–10; HOS-010 §§13, 16–17; adapter receipt contract; audit/reconciliation runbooks.
- **Verification:** Review the accepted ADR against crash-after-transport-acceptance, delayed receipt, withdrawal-during-reconciliation, duplicate receipt, retry, and adapter-unavailable scenarios; evidence pending.
- **Related decisions:** ADR-HOS-001; ADR-HOS-002; HOS-004 egress/withdrawal contract.

## 10. Approval record

**Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
**Governance State:** Pending Explicit Owner Approval  
**Implementation Authorization:** None

- [ ] ADR lifecycle and statuses accepted.
- [ ] Required ADR fields accepted.
- [ ] Decision authority and review rules accepted.
- [ ] Relationship to HOS-001 through HOS-012 accepted.
- [ ] Repository traceability rules accepted.

Approval of this document establishes the ADR process only. It does not accept any individual architecture decision.
