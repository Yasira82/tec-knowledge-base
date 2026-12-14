# HOS Dependency-Ordered Engineering Review — 2026-12-10

**Review type:** Internal documentation and dependency review  
**Status:** DRAFT — published as a draft (see `HOS_SET_STATUS_2026-12-11.md`); not an approval record  
**Scope:** HOS-001, HOS-002, HOS-004, HOS-005–HOS-012, the master dependency/delivery map, RTM v2.9, blocker register, authority packet, governance model, and reviewer-acquisition plan.  
**Explicit exclusion:** The HOS-003 source document was not fetched or opened. References to HOS-003 appearing incidentally inside the RTM or coverage register were not assessed or interpreted as a review of HOS-003. HOS-COV-005 remains outside this review.  
**Review boundary:** Static document/source-reference review only. No implementation, code, CI, preflight, runtime, adapter, solver, UX study, accessibility test, deployment, migration, or production behavior was tested.

## 1. Executive disposition

**Overall result: NOT READY — internal readiness remains 0/12.**

The documents show substantial improvement in architectural separation, lifecycle semantics, evidence provenance, withdrawal fencing, and traceability. The dependency chain is understandable and the principal cross-document invariants are textually aligned. However, the bundle is not acceptable for internal readiness because material authority decisions remain unresolved, several acceptance gates depend on evidence that does not exist yet, and required independent specialist reviewers/owners have not been appointed.

No HOS-COV or HOS-XDOC finding is closed by this review. No ADR status changes, policy approval, implementation authorization, release authorization, or PR merge is made.

## 2. Dependency order reviewed

The review followed this dependency order:

1. **Architecture and control foundation:** HOS-001; HOS-011 decision-record framework; HOS-012 change/release framework; HOS-002 system inventory; HOS-004 evidence/provenance baseline.
2. **Parallel cross-cutting specifications:** HOS-005 lifecycle and HOS-009 privacy/consent/governance.
3. **Capability architecture:** HOS-006 engines and responsibility boundaries.
4. **Bounded mathematical capability:** HOS-007 Operations Research.
5. **Technical integration:** HOS-010 API/event/egress contracts, after upstream ownership and semantics are stable.
6. **User-facing translation:** HOS-008 UX/UI, after the underlying lifecycle, privacy, OR, and integration contracts are stable.
7. **Decision and release closure:** HOS-011 ADR disposition and HOS-012 policy/approval/evidence gates, followed by a unified bundle review.

HOS-011 must operate continuously as decisions arise; HOS-012 remains the final controlled-change/release gate. This order is a specification dependency order, not a runtime call graph.

## 3. Findings

### DOR-001 — HOS-001 RTM description is stale against the current register

**Classification:** INTERNALLY VERIFIABLE  
**Severity:** MINOR / DOCUMENT-CONTROL CORRECTION  
**Source:** HOS-001 §8; current RTM v2.9.

HOS-001 describes the RTM as an initial baseline whose grouped rows must be decomposed into atomic requirements before implementation authorization. The current branch register is RTM v2.9 with 2,261 atomic rows and 37 parent-lineage groups. The wording is historically understandable but no longer accurately describes the current register state.

**Required correction:** Update HOS-001 §8 to identify RTM v2.9 as the current atomic traceability baseline, while explicitly stating that atomic decomposition does not establish completeness, satisfaction, approval, or verification. Preserve the current Proposed-only / owner-TBD / evidence-Pending status.

**Disposition:** Open. This review records the correction; it does not edit HOS-001.

### DOR-002 — Consent-state and egress-ordering authority remains unresolved

**Classification:** OWNER DECISION REQUIRED + INDEPENDENT SPECIALIST REVIEW REQUIRED  
**Severity:** BLOCKER — HOS-XDOC-001 / HOS-COV-002 / HOS-COV-003.

C-17 Identity consent-state ownership, the LifeConsent capability, and the Egress/Withdrawal Ordering Authority are not yet reconciled into an explicit responsibility split. The authority packet records the Product Owner's self-nomination for Identity & Consent Decision Owner, but the mandate, boundaries, specialist scrutiny, and independent verification remain pending.

**Required evidence:** An authorized decision record identifying write authority by permission category, read/replication semantics, revocation propagation, outage behavior, conflict resolution, and the distinct or shared responsibilities of permission authority and egress-ordering authority. The decision must be independently reviewed and reconciled into HOS-004, HOS-009, HOS-010, HOS-011, and affected RTM rows.

**Disposition:** OPEN / BLOCKER. ADR-HOS-001 and affected portions of ADR-HOS-003 remain PROPOSED.

### DOR-003 — HOS-012 emergency-change policy is incomplete

**Classification:** OWNER DECISION REQUIRED + INDEPENDENT POLICY REVIEW REQUIRED  
**Severity:** MAJOR / HOS-COV-011.

HOS-012 identifies a named incident authority, minimum necessary scope, and retrospective review, but does not specify:
- a non-waivable minimum control baseline for emergency changes;
- a maximum time window for retrospective review and evidence completion;
- an escalation path when that window is missed.

**Required decision:** The designated policy owner must decide whether these controls belong in HOS-012 itself or in a mandatory, controlled emergency-change runbook. The chosen policy must define accountable roles, deadlines, escalation, evidence, and consequences of missed review.

**Disposition:** OPEN. HOS-012 remains DRAFT and has no effective approval record.

### DOR-004 — HOS-010 egress/withdrawal contract is specified but not proven feasible

**Classification:** IMPLEMENTATION/TEST EVIDENCE REQUIRED + INDEPENDENT SPECIALIST REVIEW REQUIRED + OWNER DECISION REQUIRED  
**Severity:** BLOCKER — HOS-XDOC-002 / HOS-COV-003.

The current text describes provisional eligibility tokens, final-boundary revalidation, stale-token rejection, suppression of post-fence protected processing, attempt-bound transport receipts, ambiguous outcomes, recovery, and thirteen concurrency scenarios. These are specification obligations, not proof that a selected adapter can enforce them.

**Required evidence:** Named interface/platform/operations owners; selected adapter and reproducible test target; contract tests and negative-path/fault-injection results; durable receipt and same-attempt recovery evidence; independent security/integration review; owner acceptance. Tests must distinguish a transport-boundary receipt from queueing, serialization, or application-level acknowledgement.

**Disposition:** OPEN / BLOCKER. No adapter or test result is claimed. ADR-HOS-002/003 remain PROPOSED.

### DOR-005 — HOS-004/HOS-005 evidence and lifecycle contracts lack independent and implementation evidence

**Classification:** IMPLEMENTATION/TEST EVIDENCE REQUIRED + INDEPENDENT SPECIALIST REVIEW REQUIRED  
**Severity:** MAJOR — HOS-COV-001 / HOS-COV-006.

The documents distinguish input lineage from claim assessment, source identity from revision, reproducibility from traceability, and lifecycle proposal/review/decision/selection/action/outcome/reflection. Their acceptance obligations are traceable in the RTM, but the current review found no independent semantic acceptance, exact-revision field-level evidence for existing Life capability mappings, or implementation evidence demonstrating enforcement.

**Required evidence:** Independent review of HOS-004 source clauses and acceptance scenarios; exact source revision and field-level evidence for each claimed existing capability mapping; owner acceptance of HOS-005 transitions and downstream handoffs; tests for correction, invalidation, withdrawal, stale/unknown inputs, and failure states where implementation is in scope.

**Disposition:** OPEN. No implementation behavior is inferred from specification text.

### DOR-006 — HOS-006 engine and AI boundaries require ownership and runtime evidence

**Classification:** OWNER DECISION REQUIRED + IMPLEMENTATION/TEST EVIDENCE REQUIRED + INDEPENDENT SPECIALIST REVIEW REQUIRED  
**Severity:** MAJOR — HOS-COV-007.

The document defines capability and responsibility boundaries, but accountable engine owners, AI/privacy policy ownership, provider/fallback evidence, solver execution ownership, and exact-revision code evidence remain outstanding.

**Required evidence:** Capability-by-capability source/revision mapping; named owners; approved provider/fallback policy and tests; explicit deterministic/AI/solver/human decision boundaries; independent architecture review.

**Disposition:** OPEN. No provider behavior, fallback guarantee, or runtime boundary is verified by this review.

### DOR-007 — HOS-007 candidate selected; independent review and PoC evidence remain open

**Classification:** OWNER DECISION REQUIRED + INDEPENDENT SPECIALIST REVIEW REQUIRED + IMPLEMENTATION/TEST EVIDENCE REQUIRED  
**Severity:** MAJOR — HOS-COV-008.

The Product Owner selected **Goal and Time Allocation** as the first bounded TEC Life OR PoC candidate on 2026-12-11. This resolves candidate selection only. No independent OR specialist review, final mathematical formulation approval, approved reference cases, solver/PoC execution, or permission-safe data eligibility evidence is established.

**Required evidence:** Appoint a qualified independent OR specialist under HOS-R08 (acquisition-plan role), cross-referenced as OR-R01 (separate G3 specialist gate, outside the G0 role count and not a substitute for RV-08). The reviewer must examine variables, objectives, hard constraints, soft preferences, assumptions, units, infeasibility/unknown behavior, reference calculations, status semantics, and the planned test oracles against the frozen baseline; return an attributable, conflict-declared report with severity-ranked findings and a reasoned disposition. The Product Owner separately records formulation disposition; a bounded synthetic-data PoC plan defines reproducible reference cases and acceptance thresholds; permission/data eligibility and accountable owners are documented. This focused HOS-007 review is an internal prerequisite gate and may proceed before the deferred full-bundle third-party review. It does not imply that OR-T15–OR-T37 have been executed.

**Disposition:** OPEN.

### DOR-008 — HOS-008 UX acceptance cannot be established from architecture text alone

**Classification:** IMPLEMENTATION/TEST EVIDENCE REQUIRED + INDEPENDENT SPECIALIST REVIEW REQUIRED + OWNER DECISION REQUIRED  
**Severity:** MAJOR — HOS-COV-004 / HOS-COV-009.

Journeys, states, accessibility requirements, responsive/localization requirements, and usability criteria are documented. However, current-screen/component audit, representative-user research, assistive-technology testing, responsive/RTL/localization testing, prototypes, issue remediation, and retests are not evidenced. The research and accessibility owners/reviewers are not appointed.

**Required evidence:** Approved study protocol and representative tasks; measurable usability thresholds; accessibility scope and assistive-technology matrix; device/responsive/RTL/localization test matrix; findings, severity, remediation, retest results, and accountable acceptance.

**Disposition:** OPEN. No usability or accessibility conformance is claimed.

### DOR-009 — HOS-011 ADR lifecycle is documented, but decision records remain unresolved

**Classification:** OWNER DECISION REQUIRED + INDEPENDENT SPECIALIST REVIEW REQUIRED  
**Severity:** BLOCKER/MAJOR — HOS-COV-010 and related XDoc findings.

The ADR framework exists, but ADR-HOS-001, ADR-HOS-002, and ADR-HOS-003 remain PROPOSED. Their decision authorities, alternatives, rationale, specialist reviewers, affected-document reconciliation, and evidence are not complete. The Product Owner's governance-model approval does not approve these ADRs.

**Required evidence:** One complete decision packet per ADR, including authority mandate, alternatives (including no change), trade-offs, evidence, dissent/residual risk, required specialist review, independent verification, and downstream reconciliation.

**Disposition:** OPEN. No ADR status is changed.

### DOR-010 — RTM structural integrity is not normative completeness or acceptance

**Classification:** INTERNALLY VERIFIABLE + INDEPENDENT SPECIALIST REVIEW REQUIRED  
**Severity:** MAJOR / CROSS-CUTTING.

The current RTM v2.9 structural check reports 2,261 unique atomic rows, 37 parent groups, eight data columns, and no structural/lineage mismatch. Every row remains Proposed; owners remain TBD; acceptance evidence remains Pending. This establishes register structure only. It does not prove exhaustive clause coverage, evidence sufficiency, requirement satisfaction, or acceptance.

**Required action:** Continue source-clause and compound-obligation sufficiency checks only where a specific uncovered obligation is identified. Do not increase row count as a substitute for closure. Attach evidence, accountable owners, reviewer disposition, and exact source revision to every requirement before advancing status.

**Disposition:** OPEN. No RTM row is promoted.

## 4. Dependency-gate result

| Gate | Documents / dependency | Result |
|---|---|---|
| G0 — Architecture and control foundation | HOS-001, HOS-002, HOS-004, HOS-011 framework, HOS-012 framework | PARTIAL — boundary and document roles are clear; HOS-001 RTM description needs correction; governance and evidence gates remain open |
| G1 — Cross-cutting policy and lifecycle | HOS-005 + HOS-009 | PARTIAL — textual semantics align; permission authority, handoffs, evidence, and independent review remain open |
| G2 — Capability responsibilities | HOS-006 | PARTIAL — architecture described; owners and implementation evidence missing |
| G3 — OR specialization | HOS-007 | BLOCKED — candidate selected; independent specialist review, final formulation approval, permission-safe inputs, and solver/PoC evidence unresolved |
| G4 — Integration contracts | HOS-010 | BLOCKED — upstream authority and selected-adapter/test evidence missing |
| G5 — UX translation | HOS-008 | BLOCKED — upstream contracts and UX/accessibility/research evidence missing |
| G6 — Governance and release acceptance | HOS-011 + HOS-012 | BLOCKED — ADRs unresolved; policy owner/reviewer and emergency controls missing |

## 5. Required next sequence

1. Correct the non-normative RTM description in HOS-001 §8, preserving the explicit caveat that traceability is not acceptance.
2. Resolve the authority questions in the authority packet without conflating identity/consent authority with egress ordering.
3. Obtain a policy-owner disposition for the HOS-012 emergency-change controls.
4. Source and qualify the required specialist decision owners, independent reviewers, and test owners using the acquisition plan. Prioritize the focused HOS-R08 / OR-R01 independent OR review for G3; keep it distinct from RV-08 and the later full-bundle third-party review. No candidate is currently appointed.
5. Select an adapter/test target only after the required interface and operations ownership is established; then execute the HOS-010 negative-path/concurrency evidence plan.
6. Complete the HOS-004/HOS-005/HOS-006/HOS-007/HOS-008 evidence and independent-review packages in dependency order.
7. Reconcile all accepted decisions into the affected documents and RTM; then reassess readiness. External third-party review remains deferred until the internal readiness gates are met.

## 6. Source revision register

All sources below were fetched from the PR #310 branch unless noted. The review did not fetch or inspect HOS-003.

| Artifact | Fetched blob SHA |
|---|---|
| HOS-001 | 0883bd71d05caf6cebbab32d061a5cc753ba7706 |
| HOS-002 | 3e3df41a75c83daf9252324dceb4988da25e1562 |
| HOS-004 | b633cec4d1d8582c07c8c96eee1075fcc11687ac |
| HOS-005 | 7ff06f7cbe20c7e539e05a7a01fd7620d9bd3103 |
| HOS-006 | 6b3c22ac931a3f1405161375e76d3a3021992c92 |
| HOS-007 | ad409f141636ecb14e1680b2c3730dd46a9e4b07 |
| HOS-008 | 8fea0d2c8f44cba65f28072260548f8f168b4a2e |
| HOS-009 | fe1f7c06df3edfdd1ba77211f211e50d199484c2 |
| HOS-010 | fa333f042476fa034073536f0a9e305f299a9566 |
| HOS-011 | 6dd1ddc54893e320a6702eae63e8a19b0afb7dae |
| HOS-012 | bf5e2e2f93a322238e3955f3bfd01a97111a11d8 |
| Master dependency map | 802c036b474d573f7a017c7e476bcee08770f7d7 |
| RTM v2.9 | 1e92fd898ce7f69f3b966ab2fd311c2983767352 |
| RTM coverage review | 09713ae428eb62760f20751f6476fae5ca557e8b |
| Blocker closure register | 6f9a58004f1429abf203c56b99f0611426dd760a |

## 7. PR and approval boundary

At review time:
- PR #310 is open, Draft, unmerged, and reports mergeable=true. It remains stacked on PR #309.
- PR #309 is open, Draft, and unmerged.
- Mergeability is not review acceptance or release approval.
- After PR #309 is merged, PR #310 must be retargeted/rebased and its complete combined diff rechecked. HOS-003 content must remain excluded from this review.
- No source document, ADR, HOS-012 policy, readiness count, implementation, or release status is approved by this report.

**Final disposition:** Dependency-ordered internal review completed for the stated scope. Eleven in-scope documents remain DRAFT. Internal readiness remains 0/12. All applicable findings remain open pending their specified decisions, independent reviews, and evidence.
