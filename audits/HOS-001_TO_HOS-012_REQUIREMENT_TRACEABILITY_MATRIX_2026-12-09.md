# TEC Life — HOS-001 to HOS-012 Requirement Traceability Matrix

> **Artifact type:** Governance companion register (not an additional HOS specification)  
> **Version:** 0.2  
> **Status:** DRAFT — BASELINE TRACEABILITY  
> **Date:** 2026-12-09  
> **Implementation Authorization:** None

## 1. Purpose and control rules

This matrix operationalizes HOS-001 §8. It links normative requirement groups to their source, accountable owner, verification method, acceptance evidence, and current status.

- Requirement IDs are stable within this register. If a requirement is split, retired, or superseded, preserve the old ID and record the relationship.
- Owner means the accountable role that must ensure the requirement is satisfied. Unassigned ownership is explicitly marked **TBD — accountable owner/role assignment required**.
- Verification method describes how the requirement is to be checked; it is not evidence that the check ran.
- Acceptance evidence is **Pending** until an actual artifact, test result, review record, or other evidence is attached and identified.
- Status uses **Proposed**, **Approved**, or **Verified**. No row in this initial matrix is represented as Approved or Verified.
- Rows are grouped requirement baselines. Before implementation authorization, independently verifiable obligations within a grouped row must be decomposed into atomic rows and linked to exact implementation/test artifacts.

## 2. Requirement register

| Requirement ID | Source (document/section) | Requirement | Owner | Verification method | Acceptance evidence | Status |
|---|---|---|---|---|---|---|
| HOS-001-RQ-001 | HOS-001 §2–§4 | Preserve TEC Life / TECO separation and the canonical document hierarchy; do not infer runtime, database, service, or UI structure from conceptual domains. | TBD — architecture owner | Architecture boundary and document-register review | Pending — signed architecture review | Proposed |
| HOS-001-RQ-002 | HOS-001 §5–§7 | Apply document authority/precedence rules and preserve human-agency, evidence, withdrawal, and fail-closed invariants. | TBD — architecture owner | Cross-document invariant and conflict review | Pending — reviewed invariant checklist | Proposed |
| HOS-001-RQ-003 | HOS-001 §8–§9 | Give each normative requirement a stable ID, owner, source, verification method, and status; separate implementation authorization from document approval. | TBD — architecture owner | RTM completeness and approval-boundary audit | Pending — atomic RTM and authorization record | Proposed |
| HOS-002-RQ-001 | HOS-002 §2–§5 | Maintain product/system boundaries, inspected capability inventory, and truth classification without presenting proposed capabilities as implemented. | TBD — product/system owner | Source inspection and inventory reconciliation | Pending — exact-revision inventory | Proposed |
| HOS-002-RQ-002 | HOS-002 §6–§17 | Preserve evidence, pattern, friction, Lens, OR, privacy, cross-system, roadmap, and engineering-governance boundaries; do not promote historical concepts without approval. | TBD — domain owners | Architecture/source consistency review | Pending — gap disposition and approved mapping | Proposed |
| HOS-002-RQ-003 | HOS-002 §18–§22 | Define user journeys, screen inventory, evidence/decision UX, interaction states, accessibility, responsive behavior, usability validation, and approval gates. | TBD — product/design/accessibility owners | UX inspection, usability study, accessibility audit | Pending — protocol, findings, remediation, approval | Proposed |
| HOS-003-RQ-001 | HOS-003 §4–§8 | Preserve canonical concepts and relationships without collapsing declaration, evidence, observation, interpretation, proposal, human decision, action, and outcome. | TBD — domain-model owner | Ontology and relationship validation | Pending — reviewed ontology and semantic cases | Proposed |
| HOS-003-RQ-002 | HOS-003 §6 and §12 | Keep evidence quality distinct from interpretation confidence; retain Unknown, Insufficient, Stale, and Conflicting as distinct states. | TBD — evidence/domain owner | State-transition and counterexample review | Pending — approved epistemic invariants and tests | Proposed |
| HOS-003-RQ-003 | HOS-003 §9–§17 | Reconcile historical concepts to existing Life capabilities; retain unresolved ontology decisions and acceptance criteria without silently promoting historical thresholds or state machines. | TBD — domain-model/Life owners | Historical mapping and acceptance review | Pending — disposition register and decision records | Proposed |
| HOS-004-RQ-001 | HOS-004 §3–§9 | Preserve source lineage; separate evidence quality from interpretation confidence; handle contradiction, absence, independence, freshness, and staleness conservatively. | TBD — evidence owner | Lineage reconstruction and method-specific test review | Pending — provenance traces and method test results | Proposed |
| HOS-004-RQ-002 | HOS-004 §10–§12 | Enforce permission eligibility, immediate withdrawal fencing, deletion/invalidation, and method/version traceability. | TBD — privacy/evidence owners | Permission, concurrency, and invalidation tests | Pending — exact-run results and source lineage | Proposed |
| HOS-004-RQ-003 | HOS-004 §13–§19 | Distinguish inspected implementation from proposed architecture; define failure handling, validation requirements, and the distinction between proven transport-boundary event order and later reconciliation-commit chronology. Preserve the ADR-HOS-003 decision gate. | TBD — evidence owner | Source audit, failure-mode review, and reconciliation-order scenarios | Pending — source references, failure tests, accepted ADR-HOS-003, approval record | Proposed |
| HOS-005-RQ-001 | HOS-005 §4–§7 | Preserve lifecycle semantics and transition preconditions; keep declaration, observation, pattern, interpretation, proposal, human decision, action, outcome, and reflection distinct. | TBD — lifecycle owner | Transition-matrix review and state-transition tests | Pending — approved cases and test evidence | Proposed |
| HOS-005-RQ-002 | HOS-005 §8–§11 | Support correction, contestation, withdrawal, invalidation, uncertainty, and cautious causal claims. | TBD — lifecycle/evidence-method owners | Scenario review and method audit | Pending — scenario results and method validation | Proposed |
| HOS-005-RQ-003 | HOS-005 §12–§16 | Reuse existing Life capabilities, keep unresolved decisions explicit, and meet lifecycle acceptance criteria. | TBD — lifecycle/Life owners | Capability reconciliation and acceptance review | Pending — source mapping and completed checklist | Proposed |
| HOS-006-RQ-001 | HOS-006 §4–§7 | Define bounded capability layers and engine responsibilities without implying one service/database per engine or duplicating Life Core ownership. | TBD — architecture/engine owner | Responsibility and duplication review | Pending — approved ownership matrix | Proposed |
| HOS-006-RQ-002 | HOS-006 §8–§10 | Separate AI-assisted candidate generation from deterministic computation, solver behavior, human decisions, and execution; specify failure/unknown behavior. | TBD — engine/AI governance owners | Contract review and failure-injection tests | Pending — interface cases and test reports | Proposed |
| HOS-006-RQ-003 | HOS-006 §11–§17 | Reuse existing capabilities, enforce security/privacy/operational constraints, and meet engine acceptance criteria. | TBD — platform/service owners | Source audit and acceptance review | Pending — source evidence and completed criteria | Proposed |
| HOS-007-RQ-001 | HOS-007 §4–§8 | Keep OR bounded to TEC Life use cases; formalize variables, objectives, constraints, assumptions, units, data eligibility, and provenance. | TBD — product/OR owners | Mathematical formulation and dimensional checks | Pending — approved use-case formulation | Proposed |
| HOS-007-RQ-002 | HOS-007 §9–§13 | Distinguish feasible, infeasible, unknown, limited, and failed solver outcomes from recommendations and human decisions. | TBD — OR/evidence owners | Solver contract and boundary tests | Pending — test corpus and result report | Proposed |
| HOS-007-RQ-003 | HOS-007 §14–§21 | Evaluate solver suitability and first use case with explicit criteria; preserve TECO separation and acceptance boundaries. | TBD — product/OR owners | Comparative PoC and architecture review | Pending — reproducible PoC and owner decision | Proposed |
| HOS-008-RQ-001 | HOS-008 §4–§7 | Define user journeys, information architecture, and screen responsibilities consistent with product/domain boundaries. | TBD — product/design owner | Journey walkthrough and IA review | Pending — reviewed journeys and screen inventory | Proposed |
| HOS-008-RQ-002 | HOS-008 §8–§12 | Present evidence, uncertainty, human choice, consent, withdrawal, deletion, and OR outcomes without concealing system state. | TBD — UX/privacy owners | Scenario-based usability and policy review | Pending — usability findings and policy-to-copy trace | Proposed |
| HOS-008-RQ-003 | HOS-008 §13–§21 | Specify accessibility, responsive behavior, localization, usability validation, and UX acceptance criteria. | TBD — accessibility/design/research owners | Accessibility audit, device checks, usability study | Pending — audit report, test matrix, research findings | Proposed |
| HOS-009-RQ-001 | HOS-009 §3–§7 | Apply authority hierarchy, data classification/minimization, purpose limitation, and explicit permission semantics; do not infer authorization. | TBD — privacy/platform owners | Policy-to-data-flow and negative authorization tests | Pending — approved purpose matrix and results | Proposed |
| HOS-009-RQ-002 | HOS-009 §8–§10 | Make withdrawal fencing immediate and independent of unresolved egress reconciliation; define source deletion and derived-data invalidation. | TBD — privacy/platform owners | Concurrency, withdrawal, invalidation tests | Pending — exact-run evidence and fence record | Proposed |
| HOS-009-RQ-003 | HOS-009 §11–§18 | Govern audit, processors, AI-provider use, operator authority, fail-closed behavior, open decisions, and policy acceptance criteria. | TBD — governance/operations owners | Policy review, role audit, failure-scenario tests | Pending — authority matrix and verification results | Proposed |
| HOS-010-RQ-001 | HOS-010 §4–§8 | Define logical ownership, interface inventory, request/response context, versioning, and event identity without freezing unapproved wire details. | TBD — integration owner | Contract inventory and producer/consumer review | Pending — approved interface register | Proposed |
| HOS-010-RQ-002 | HOS-010 §9–§10 | Enforce authoritative permission/eligibility checks and source lifecycle/invalidation handoffs; keep consent authority unresolved until decided. | TBD — platform/integration owners | Permission and invalidation contract tests | Pending — owner decision and exact-run evidence | Proposed |
| HOS-010-RQ-003 | HOS-010 §11–§17 | Specify idempotency, retries, timeout, cancellation, protected egress, withdrawal ordering, receipts, trust boundaries, observability, failure semantics, and the distinction between proven boundary-event order and later reconciliation-commit chronology. | TBD — integration/security/operations owners | Contract, concurrency, failure-injection, receipt and reconciliation-order tests; ADR-HOS-003 review | Pending — adapter/version/commit-bound reports and accepted ordering decision | Proposed |
| HOS-010-RQ-004 | HOS-010 §18–§22 | Resolve ownership dependencies and meet integration acceptance criteria before implementation. | TBD — integration owner | Open-decision and acceptance audit | Pending — named owners, decisions, completed criteria | Proposed |
| HOS-011-RQ-001 | HOS-011 §2–§4 | Record material decisions with stable IDs, lifecycle status, context, alternatives, authority, rationale, consequences, affected artifacts, and verification. | TBD — decision authority | ADR completeness audit | Pending — complete ADR records and review log | Proposed |
| HOS-011-RQ-002 | HOS-011 §5–§8 | Ensure decisions are approved only by explicit authority, cross-domain review is obtained, and unresolved authority decisions remain open. | TBD — governance/platform/operations authorities | Authority and ADR lifecycle audit | Pending — explicit approvals or open-blocker records | Proposed |
| HOS-012-RQ-001 | HOS-012 §2–§5 | Apply change classification, complete change records, and multidimensional impact assessment; unknown impact remains unknown. | TBD — change-control owner | Change-record and impact-assessment audit | Pending — reviewed change records | Proposed |
| HOS-012-RQ-002 | HOS-012 §6–§9 | Require affected-owner approvals, independent security/privacy review where applicable, implementation/release authorization, validation evidence, and rollback controls. | TBD — release/domain owners | Approval-gate and evidence review | Pending — approvals and environment/version-bound evidence | Proposed |
| HOS-012-RQ-003 | HOS-012 §10 and §2 | Apply this policy to HOS-012 itself; require independent review, explicit policy-authority approval, and preserved prior versions for every amendment. | TBD — policy authority and independent reviewer | Self-amendment and version-history audit | Pending — named authority, review, approval, preserved predecessor | Proposed |

## 3. Current traceability status

- **Rows:** 36 grouped requirement baselines across HOS-001–HOS-012.
- **Approved:** 0.
- **Verified:** 0.
- **Proposed:** 36.
- **Owner assignment:** all rows remain TBD pending explicit assignment of accountable roles.
- **Acceptance evidence:** pending for all rows; no test or verification execution is claimed.
- **PR #309 alignment:** HOS-003 and HOS-004 legacy HOS-011 validation references have been corrected on the PR #309 branch and re-fetched. Combined-diff review after retargeting PR #310 to `main` remains required before final approval.
- **Atomicity limitation:** this is an initial grouped baseline. It must be decomposed into atomic normative requirements and linked to exact implementation/test evidence before implementation authorization.

## 4. Change control

Changes to this matrix follow HOS-012. Requirement IDs must not be silently reused. Requirement splits, merges, retirements, or supersessions must preserve traceability and record their rationale.
