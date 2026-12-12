# HOS Authority Decision Packet — 2026-12-10

**Version:** 1.2  
**Status:** PROPOSED WORKSHEET — no decision, authority assignment, or approval is made by this document  
**Related register:** `HOS-001_TO_HOS-012_BLOCKER_CLOSURE_REGISTER_2026-12-09.md`  
**Source ADR set:** HOS-011 v0.2, ADR-HOS-001/002/003  
**Related policy:** HOS-012 v0.3  
**Purpose:** Prepare the minimum decision questions, authority roles, affected artifacts, and acceptance evidence needed to unblock the recorded governance findings.

> Complete this packet only with the people or roles formally authorized by the project governance. A contributor, reviewer, repository administrator, or person able to merge a PR is not automatically the decision authority. Blank fields are intentionally unresolved.

## 0. Governance nomination authority — user-confirmed

**Nominating authority and product-level acceptance authority:** Product Owner.

The Product Owner nominates and formally identifies accountable decision-owner roles and required reviewers. The Product Owner also retains final product-level acceptance authority, subject to mandatory specialist review and independent verification for decisions with technical, privacy, security, identity, operational, or policy implications. This product-level authority does **not** replace specialist decision ownership, waive mandatory controls, or permit the Product Owner to act as the independent reviewer of their own decision. Each delegated role must have an explicit mandate, scope, boundaries, and escalation path recorded before its decisions can be treated as authoritative.

The Product Owner's self-nomination as Identity and Consent Decision Owner is recorded separately and remains subject to specialist review and independent verification.

Required nomination record:
- Product Owner's identity/role and the source of their mandate: TBD in the project governance record.
- Named accountable decision owner for each decision area in §1.
- Decision scope, delegated authority, boundaries, and escalation path for each nominee.
- Required specialist and independent reviewers, including conflict/independence assessment.
- Effective date and durable reference to the nomination/appointment record.

Until those nominations are recorded, the individual decision authorities remain TBD and ADR-HOS-001/002/003 remain PROPOSED. Repository permissions, authorship, or PR merge rights do not substitute for a recorded mandate.

## 1. Authority nomination record

| Decision area | Required authority role (to be named) | Required independent / specialist reviewers | Nomination evidence / source of authority |
|---|---|---|---|
| Identity and consent-state ownership (ADR-HOS-001) | Product Owner — self-nominated by the Product Owner; formal mandate and decision boundaries still to be recorded | Identity, Life, privacy, platform; independent reviewer required | Product Owner's explicit designation in the project conversation on 2026-12-09; durable governance appointment record and mandate details remain pending |
| Recovery, escalation, and resume authority (ADR-HOS-002) | TBD — authorized operations / security / platform authority | Privacy, security, integration, service operations | TBD |
| Event-order and reconciliation chronology (ADR-HOS-003) | TBD — accountable architecture and privacy/operations authorities | HOS-004 evidence, HOS-009 governance, HOS-010 integration/security, recovery operations | TBD |
| HOS-012 policy ownership and amendment approval | TBD — policy owner / architecture authority | Independent policy reviewer and affected domain owners | TBD |
| Release and emergency incident authority (HOS-012) | TBD — release authority and emergency incident authority | Security/privacy/operations as applicable | TBD |

**Identity and consent nomination recorded:** The Product Owner explicitly designated themselves for the Identity and Consent Decision Owner role. This records the nomination only; it does not establish specialist competence, independent review, or an unrestricted authority over identity, privacy, security, or platform architecture. The decision scope, mandate source, boundaries, escalation path, and independent/specialist reviewers must still be documented and accepted before ADR-HOS-001 can move beyond PROPOSED.

The recovery/escalation, event-order/reconciliation, HOS-012 policy, and emergency-release authority roles remain TBD.

## 2. ADR-HOS-001 — Life consent-state authority and LifeConsent relationship

**Current status:** PROPOSED. No authority model selected.

### Questions the authorized decision-maker must answer

1. Which system/component is the authoritative writer for consent state?
2. What is the precise responsibility of the existing LifeConsent capability: authoritative write, read-only projection, user interaction surface, or another explicitly defined role?
3. Which component owns versioning/fencing and revocation propagation?
4. How do permission reads, mutation, withdrawal, and downstream protected processing consume the authoritative state?
5. What happens when the authority is unavailable, stale, inconsistent, or cannot be verified?
6. How are definitive fence non-commit and an ambiguous commit response (request may have committed but response was lost) distinguished? What stable withdrawal-request identity and same-request status query establish the durable result?
7. Which roles may approve changes to this authority boundary, and which reviewers are mandatory?

### Required decision record

- Named decision authority and required reviewers.
- Alternatives assessed by that authority, including no change; no option is preselected here.
- Selected responsibility/write-authority model and rationale.
- Exact source-of-truth, projection/replication, version/fencing, and failure semantics.
- Explicit FENCE_UNCONFIRMED versus FENCE_COMMIT_UNKNOWN semantics, stable withdrawal-request identity, idempotency, and same-request status-query evidence.
- Affected-artifact reconciliation: HOS-002, HOS-004, HOS-009, HOS-010, C-17, and later implementation contracts.
- Verification plan and evidence showing consistent permission reads, mutation, revocation propagation, and fail-closed behavior.
- Explicit implementation gate disposition.

**Until accepted:** Consent-dependent permission evaluation, consent mutation, withdrawal enforcement, and protected egress remain blocked from implementation authorization.

### 2A. Authority-boundary decomposition — decision aid, not a selected model

The source specifications describe three related but non-interchangeable responsibilities. This decomposition makes the decision boundary explicit; it does not assign them to one person, service, database, or team.

| Responsibility | What the source documents establish | What remains unresolved | Required decision/evidence |
|---|---|---|---|
| Platform consent-state authority (C-17 / Identity domain) | HOS-009 §3 and §7.3 state that C-17 identifies the Identity domain as consent-state owner and references single write authority. | The authorized platform owner/mandate, exact permission-category write authority, and authoritative source details are not established in this packet. | Obtain the current authoritative C-17 owner/mandate and record the write authority for each permission category. |
| LifeConsent capability | HOS-002 inventories an existing LifeConsent capability; HOS-009 §7.3 explicitly says its relationship to C-17 is unresolved. | Whether it is a user interaction surface, projection/read model, domain-owned permission capability, or another role. No option is selected. | Record its read/write permissions, data ownership, projection/replication semantics, and whether it can mutate authoritative state. |
| Egress/Withdrawal Ordering Authority | HOS-004 §10.3 defines one logical authority that serializes the withdrawal fence and each final-handoff decision for the relevant scope. HOS-010 §§13.2/13.8–13.11 map the final-boundary revalidation and integration behavior. | The accountable decision owner, selected implementation boundary, relationship to the consent-state writer, and proof that a selected adapter can enforce the contract. | Name the decision owner; define the logical authority boundary; state whether it is co-located with or separate from the consent-state writer and why; then prove the selected design with adapter/contract/concurrency evidence. |

**Non-conflation rules for the decision record:**

- Ownership of the consent-state policy or authoritative write does not, by itself, prove ownership of final transport handoff ordering.
- The LifeConsent product capability must not be assumed to be the authoritative writer merely because it exists in the Life inventory.
- The Egress/Withdrawal Ordering Authority is a logical serialization responsibility; HOS-004 does not mandate that it be a specific microservice, database, lock, or infrastructure product.
- If one component is proposed to perform multiple responsibilities, the decision must explicitly justify the authority boundary, failure domain, separation of duties, and evidence that the combined contract remains enforceable.
- If responsibilities are split, the decision must specify consistency, version/fencing propagation, outage behavior, conflict resolution, and how final-boundary validation uses the authoritative permission state.
- No protected processing or egress may rely on an inferred consent source or an unproven final-handoff mechanism.

**Required decision sequence (no automatic approval):**

1. Verify the current C-17 authority and its mandate from the platform governance source.
2. Resolve the LifeConsent capability's exact role against that authority.
3. Define who owns the logical withdrawal-fence/final-handoff ordering contract and its relationship to the consent-state authority.
4. Have identity, privacy, platform, integration/security, and relevant operations specialists review the proposed split or consolidation.
5. Independently verify the decision and reconcile the accepted result into HOS-002, HOS-004, HOS-009, HOS-010, HOS-011, and affected RTM rows.
6. Only then assess implementation authorization; a decision record alone does not prove adapter feasibility or runtime enforcement.

**Current disposition:** All three responsibility assignments remain unresolved for acceptance purposes. The Product Owner's Identity and Consent Decision Owner self-nomination remains a nomination only, subject to formal mandate, scope, specialist review, and independent verification. ADR-HOS-001 remains PROPOSED.

## 3. ADR-HOS-002 — Recovery and escalation ownership for EGRESS_OUTCOME_UNKNOWN

**Current status:** PROPOSED. No recovery owner, retry policy, or resume authority selected.

### Questions the authorized decision-maker must answer

1. Which accountable operational role owns reconciliation of an ambiguous egress attempt?
2. Which on-call/escalation path applies, and who is the escalation authority?
3. What evidence is sufficient to reconcile an attempt as crossed, not crossed, or still unknown?
4. Which retries are permitted, under what idempotency and attempt-identity rules, and who authorizes them?
5. Who may authorize resumption of protected handoffs for the affected scope?
6. What service-level targets and maximum unresolved-age thresholds, if any, are approved?
7. How is withdrawal kept immediately effective and independent of prior-egress reconciliation?

### Required decision record

- Named recovery owner, on-call role, escalation authority, and resume authority.
- Alternatives assessed by the authorized operations/platform authority; none is selected in this packet.
- Reconciliation evidence rules, retry constraints, attempt identity, and terminal outcomes.
- Explicit resume criteria and scope.
- Affected-artifact reconciliation: HOS-004, HOS-009, HOS-010, operational runbooks, and adapter contract.
- Scenario evidence for ambiguous outcomes, delayed receipts, duplicate receipts, adapter unavailability, and concurrent withdrawal.

**Until accepted:** Production protected-egress enablement remains blocked. Unknown outcomes must remain unknown; withdrawal fencing must remain independently effective.

## 4. ADR-HOS-003 — Event-order proof versus reconciliation-commit order

**Current status:** PROPOSED. No chronology representation selected.

### Questions the authorized decision-maker must answer

1. What evidence proves the actual transport-boundary acceptance event and its order relative to the durable withdrawal fence?
2. How is that event-order proof represented separately from the later commit/append time of its reconciliation record?
3. How are the four facts distinguished: F (durable fence commit), B (factual boundary acceptance/rejection), C (durable terminal-outcome commit), and R (later recovery/reconciliation commit)? Can C and R coincide in a recovery transaction without conflating their semantics?
4. Can a single monotonic sequence truthfully represent F/B event order and C/R commit chronology under crash, delayed receipt, retry, and recovery? If yes, what proof establishes that property? If not, what distinct references are required?
5. How are duplicate, delayed, conflicting, and missing receipts handled without fabricating chronology?
6. What is the terminal behavior when event order cannot be proven, and how is a proven B-after-F preserved as factual EGRESS_CROSSED plus a separate CONTRACT_VIOLATION disposition?

### Required decision record

- Named architecture and privacy/operations decision authorities.
- Required HOS-004, HOS-009, HOS-010, and recovery reviewers.
- Alternatives assessed and rationale; no chronology model is selected here.
- Explicit F/B event-order proof semantics, C terminal-outcome commit semantics, and R recovery/reconciliation chronology semantics; C/R commit chronology must not substitute for F/B event order.
- Factual B-after-F handling: preserve the actual EGRESS_CROSSED event and independently record CONTRACT_VIOLATION; never relabel it as suppression or compliant success.
- Receipt/attempt binding, duplicate handling, crash recovery, and unresolved-outcome behavior.
- Verification against crash-after-transport-acceptance, delayed receipt, withdrawal-during-reconciliation, duplicate receipt, retry, and adapter-unavailable scenarios.

**Until accepted:** Protected egress remains blocked from implementation authorization. Withdrawal remains immediate and independent. If order cannot be proven, the prior attempt remains `EGRESS_OUTCOME_UNKNOWN`.


## 4A. G0 formal-contract clarifications — decision required, not selected

The internal abstract-contract review identified semantic decisions that must be resolved before an executable formal model can be treated as an approved contract:

| Fact / state | Required meaning | Decision owner / ADR |
|---|---|---|
| F — fence commit | Durable authoritative withdrawal restriction; effective independently of prior-attempt recovery | Platform consent-state authority and Egress/Withdrawal Ordering Authority; ADR-HOS-001/003 |
| B — boundary event | Factual acceptance/rejection at the precisely defined Server Egress Boundary | Egress/Withdrawal Ordering Authority and adapter owner; ADR-HOS-003 |
| C — terminal-outcome commit | Durable commit of a conclusive attempt outcome, serialized with final validation and B for a normal resolved handoff | Egress/Withdrawal Ordering Authority; ADR-HOS-003 |
| R — recovery/reconciliation commit | Later durable resolution of a previously unresolved attempt; may include C when evidence becomes conclusive, but does not prove F/B order | Recovery authority and event-order authority; ADR-HOS-002/003 |
| FENCE_COMMIT_UNKNOWN | Request may have committed but caller lacks authoritative confirmation; query the same stable withdrawal-request identity; no effective acknowledgement without durable F proof | Platform consent-state authority; ADR-HOS-001 |
| CONTRACT_VIOLATION | If B is verifiably after F, preserve factual EGRESS_CROSSED and separately record violation; never relabel as suppression or compliant success | Egress/Withdrawal Ordering Authority; ADR-HOS-003 |

The formal review added a proposed EWG-17c fixture for ambiguous fence-commit response. It is NOT RUN. The fixture requires the authority to define request idempotency and same-request status-query semantics. No technology, authority allocation, or chronology representation is selected by this clarification table.


## 5. HOS-012 — Emergency-change policy disposition

**Current state:** HOS-012 v0.3 remains DRAFT; no effective approval record.

The current review records three policy-definition questions. The policy owner must decide whether these belong in HOS-012 itself or in a mandatory emergency-change runbook governed by HOS-012:

1. What is the non-waivable minimum control baseline for emergency changes?
2. What is the maximum permitted window for retrospective review and evidence completion?
3. What escalation and containment path applies when that window is missed?

The policy owner must also identify the emergency incident authority, independent retrospective reviewer, policy amendment authority, and evidence-retention responsibility. This packet does not propose numeric limits or select a policy location.

### Required disposition

- Named policy owner and authorized amendment approver.
- Explicit decision: HOS-012 text or mandatory controlled runbook.
- Non-waivable controls, review window, missed-window escalation, and evidence-retention rules.
- Independent review and HOS-012 change record.
- Explicit effective date and approval record before the amendment becomes effective.

## 6. Common acceptance checklist

For each decision above, the record is incomplete until all applicable items are present:

- [ ] Authority role is named and its mandate/source is recorded.
- [ ] Required reviewers are named and independence/conflicts are assessed.
- [ ] Decision drivers and affected invariants are explicit.
- [ ] Fence-commit ambiguity is distinguished from definitive non-commit; same-request idempotency/status-query semantics are recorded where applicable.
- [ ] F, B, C, and R are separately defined, and factual boundary outcome is not conflated with compliance disposition.
- [ ] Viable alternatives, including no change where relevant, are assessed by the authority.
- [ ] Selected decision and rationale are recorded; unresolved matters remain PROPOSED/OPEN.
- [ ] Consequences, risks, and downstream document/API/runbook changes are identified.
- [ ] Verification method and retrievable acceptance evidence are attached.
- [ ] Affected HOS documents and RTM rows are reconciled through controlled change.
- [ ] HOS-012 approval and implementation/release authorization remain separate gates.
- [ ] No decision is treated as accepted solely because a PR is mergeable or merged.

## 7. Current disposition

The Product Owner approved the proposed governance model on 2026-12-09: final product-level acceptance remains with the Product Owner; specialist decision owners retain decisions within their delegated domains; mandatory independent review is required for material technical, privacy, security, identity, operational, and policy decisions. This approval establishes the governance model direction only. It does not appoint the still-TBD specialist roles, constitute independent review, select ADR alternatives, or approve HOS-012.

This packet remains a decision-preparation aid. It does not close HOS-XDOC/HOS-COV findings or authorize implementation or release. ADR-HOS-001/002/003 remain PROPOSED until their decision records, specialist reviews, independent verification, and acceptance evidence are complete.
