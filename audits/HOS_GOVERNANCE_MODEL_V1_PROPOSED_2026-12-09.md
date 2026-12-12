# HOS Governance Model v1.0 — Proposed

**Date:** 2026-12-09  
**Status:** PROPOSED — Product Owner approved the governance direction; specialist appointments and independent-review assignments remain pending.  
**Applies to:** HOS-001 through HOS-012, excluding any review or interpretation of HOS-003 content under the current explicit scope restriction.  
**Related record:** `HOS_AUTHORITY_DECISION_PACKET_2026-12-09.md`

## 1. Approval recorded

On 2026-12-09, the Product Owner approved this governance model:

- The Product Owner retains final product-level acceptance authority.
- Specialist decision owners decide within explicitly delegated technical, identity, privacy, security, operational, and policy scopes.
- Material decisions require specialist review and independent verification before product-level acceptance.
- The person making a decision must not serve as the independent reviewer of that same decision.
- Product-level acceptance does not waive mandatory controls, replace specialist authority, or by itself authorize implementation or release.

This is approval of the governance model direction, not approval of any individual ADR, policy, implementation, or release.

## 2. Roles and separation of duties

| Role | Accountability | Current assignment |
|---|---|---|
| Product Owner | Nominates decision owners and reviewers; resolves product-level trade-offs; grants final product-level acceptance after required reviews | Product Owner — confirmed |
| Identity & Consent Decision Owner | Owns the specialist decision within the approved identity/consent boundary | Product Owner self-nominated; mandate and boundaries pending |
| Recovery / Escalation / Resume Decision Owner | Owns operational recovery, escalation, reconciliation and resume criteria | TBD |
| Event-Order / Reconciliation Decision Owner | Owns event-order proof and reconciliation chronology decision | TBD |
| Privacy/Security Specialist Reviewer | Reviews privacy and security implications and control adequacy | TBD |
| Independent Reviewer | Independently verifies decision rationale, evidence, traceability, and acceptance criteria; must be independent of the decision author | TBD |
| Release / Emergency Incident Authority | Exercises separately delegated release and emergency powers under approved policy | TBD |

A single person may hold more than one accountable role only where the scopes are compatible and the independence requirement is not compromised. A decision owner cannot independently verify their own decision.

## 3. Decision and acceptance workflow

1. Product Owner records the decision scope and nominates the accountable specialist owner.
2. The decision owner documents the problem, constraints, alternatives (including no change where relevant), selected option, rationale, risks, and downstream impacts.
3. Required domain specialists review the decision.
4. An independent reviewer verifies evidence, traceability, test coverage, unresolved risks, and compliance with the applicable invariants.
5. The decision owner resolves findings or records accepted residual risks within their delegated authority.
6. Product Owner performs final product-level acceptance only after mandatory reviews and evidence are complete.
7. The controlled ADR/policy and affected RTM/document references are updated. Implementation and release remain separate authorization gates.

If a required reviewer, evidence item, authority mandate, or acceptance criterion is missing, the decision remains PROPOSED/OPEN and the relevant implementation gate remains blocked.

## 4. Decision-area allocation

| Decision area | Specialist decision owner | Required reviewers | Product-level gate |
|---|---|---|---|
| ADR-HOS-001 — Identity and consent | Product Owner self-nominated, subject to formal mandate and specialist boundary definition | Identity, Life, privacy, platform, and independent reviewer | Product Owner acceptance after all mandatory reviews |
| ADR-HOS-002 — Recovery and escalation | Operations/platform/security specialist role, nominee TBD | Privacy, security, integration, service operations, independent reviewer | Product Owner acceptance after all mandatory reviews |
| ADR-HOS-003 — Event ordering and reconciliation | Distributed-systems / architecture specialist role, nominee TBD | Privacy, operations, integration/security, independent reviewer | Product Owner acceptance after all mandatory reviews |
| HOS-012 — Policy ownership and amendment | Policy/architecture authority, nominee TBD | Independent policy reviewer and affected domain owners | Product Owner acceptance plus required formal policy approval |
| Release and emergency incident authority | Separately delegated release and incident roles, nominees TBD | Security/privacy/operations as applicable; retrospective independent review | Only as permitted by effective HOS-012 and release controls |

## 5. Minimum nomination record

Each appointment must record:

- Named person and role title.
- Decision domain and exact scope.
- Source of authority / delegation.
- Explicit exclusions and limits.
- Escalation and conflict-resolution path.
- Required specialist reviewers.
- Independent reviewer and independence/conflict assessment.
- Effective date, approver, and durable record reference.

No role is considered appointed merely because a person authored a document, implemented code, reviewed a PR, or has repository merge permission.

## 6. Non-waivable governance constraints

- Unknown or missing evidence is not positive evidence.
- Hard constraints and integrity status precede score or preference ranking where applicable.
- A product-level acceptance cannot convert a failed or absent technical verification into a pass.
- Independent review cannot be self-certified by the decision owner.
- HOS-012 remains DRAFT until its required policy decisions and formal approval are recorded.
- ADR-HOS-001/002/003 remain PROPOSED until their own decision records, reviews, and evidence are accepted.
- Governance approval does not itself authorize implementation, production enablement, or release.
- HOS-003 content remains outside this review scope and is not assessed by this model.

## 7. Current status and next work

**Governance direction:** Product Owner approved.  
**Specialist appointments:** Partially unresolved.  
**Independent reviewers:** Not yet named.  
**ADR approvals:** None implied by this document.  
**Implementation/release authorization:** Not granted.

Next required work is to record the Product Owner's mandate source, complete the specialist and independent-review nominations, and then process ADR-HOS-001/002/003 through the decision workflow without changing their statuses prematurely.
