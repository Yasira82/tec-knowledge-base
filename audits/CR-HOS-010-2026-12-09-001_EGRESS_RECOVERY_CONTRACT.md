# Change Record — CR-HOS-010-2026-12-09-001

> **Change ID:** CR-HOS-010-2026-12-09-001  
> **Date:** 2026-12-09  
> **Status:** PROPOSED — PENDING AFFECTED-OWNER, ADR, SECURITY/PRIVACY, AND INDEPENDENT REVIEW  
> **Classification:** Material architecture + reliability/security change  
> **Author:** Draft prepared with AI assistance; accountable human author/owner remains TBD  
> **Implementation Authorization:** None  
> **Release Authorization:** None

## 1. Problem statement

The HOS-004 v0.6 §10.3 reliability contract requires the Egress/Withdrawal Ordering Authority to retain serialization across final fencing validation, transport-boundary acceptance/rejection, and durable terminal-outcome commit. It also requires durable, queryable, idempotently correlatable receipt or equivalent recovery evidence and recovery of the original attempt under the same authority.

HOS-010 v0.3/v0.4 §13 described receipt binding, ambiguity, and idempotent reconciliation, but did not state these three obligations with sufficient explicitness as integration-contract requirements. This created a specification-to-specification completeness gap recorded as HOS-XDOC-002.

## 2. Expected outcome

Amend HOS-010 to v0.5 with technology-neutral normative clauses that:
1. require serialized final-fence, boundary-outcome, and durable terminal-outcome commitment for resolved handoffs;
2. require durable, queryable, verifiable, idempotently correlatable receipt or equivalent recovery evidence bound to the original attempt, scope, epoch, and defined boundary;
3. require same-attempt recovery and idempotent reconciliation under the same logical ordering authority;
4. preserve actual boundary-event ordering proof separately from later reconciliation-commit chronology;
5. keep withdrawal fencing and acknowledgement immediate and independent of prior-attempt reconciliation.

Add atomic RTM rows without changing any owner, evidence, or approval status.

## 3. Affected artifacts

| Artifact | Change |
|---|---|
| HOS-010 — System Integration & API Contracts | v0.3 → v0.4 → v0.5; §§13.5–13.11, audit metadata, provisional fencing-token lifecycle, source-mapped thirteen concurrency cases, failure semantics, acceptance criteria, approval checklist |
| HOS-004 — Evidence & Provenance Architecture | Reference baseline only; no modification in this change |
| HOS-009 — Privacy, Consent & Governance | Affected policy dependency; no modification in this change |
| HOS-011 — Architecture Decision Records | ADR-HOS-003 remains open; no decision made |
| HOS-012 — Change Control & Release Policy | Governing change-control baseline; no amendment |
| RTM | v2.5 → v2.6 → v2.7 → v2.8 → v2.9; 29 new HOS-010 atomic requirements across controlled amendments, each HOS-004 concurrency case separately traced, parent lineage updated |
| HOS-001–HOS-012 coverage review | Must be updated after independent cross-document review |

## 4. Change classification and rationale

This is a material architecture/reliability change because it strengthens an external-egress contract, recovery guarantees, ordering semantics, and acceptance criteria. It also has security and privacy implications because withdrawal must remain effective during ambiguous prior egress and receipts must not contain source content or direct personal identifiers.

It is not an editorial-only clarification. The stricter material-change controls in HOS-012 apply.

## 5. Impact assessment

### Architecture and ownership
- Preserves the single logical Egress/Withdrawal Ordering Authority requirement from HOS-004.
- Does not resolve Identity versus LifeConsent ownership; ADR-HOS-001 remains open.
- Does not decide the event-order representation; ADR-HOS-003 remains open.
- Does not assign recovery, adapter, producer, consumer, or operations owners.

### Reliability and security
- Makes durable terminal-outcome commitment and same-attempt recovery explicit.
- Requires protected release to fail closed when the receipt/recovery contract cannot be met.
- Prohibits replacing an unresolved attempt with a new release identity.
- Does not mandate a distributed transaction, database, lock, lease, broker, queue, or infrastructure topology.

### Privacy and data
- Receipt/recovery evidence must avoid source content, direct personal identifiers, and unnecessary sensitive metadata.
- Permission scope and epoch references must be opaque and purpose-bound as applicable.
- Retention, audit minimization, deletion, and legal exceptions remain governed by HOS-009/C-17; no retention period is selected here.

### Compatibility and integration
- HOS-010 remains subordinate to C-69 platform API governance.
- No wire schema, endpoint, event topic, provider, adapter, or API version is selected.
- Any future adapter must prove the contract through its own technical specification and tests before protected release is enabled.

### UX and operations
- Withdrawal acknowledgement must distinguish effective withdrawal from pending reconciliation of an earlier ambiguous attempt.
- An unresolvable attempt remains unknown, blocks subsequent protected handoffs for the scope, and requires escalation under an approved HOS-009 operations policy.
- Named operational owner and escalation route remain TBD.

### Cost and delivery
- No runtime, infrastructure, provider, or licensing choice is made; cost impact is therefore not quantified and remains unknown.
- Current work is documentation and RTM only.

## 6. Alternatives considered

1. **Leave HOS-010 v0.3 unchanged.** Rejected: it leaves material HOS-004 obligations implicit and weakens traceability/acceptance.
2. **Select a concrete database/lock/distributed transaction now.** Rejected: outside HOS-010's technology-neutral scope and requires authorized technical design and evidence.
3. **Treat a best-effort callback/log as sufficient.** Rejected: it cannot establish durable, queryable, attempt-bound recovery evidence without a separately proven contract.
4. **Retry using a new release identity.** Rejected: it can duplicate or obscure an unresolved external handoff.
5. **Delay withdrawal until prior egress reconciliation completes.** Rejected: contradicts HOS-004's immediate independent withdrawal-fence requirement.

## 7. Verification plan and evidence owner

**Planned verification only; no tests have been run by this change.**

- Clause-by-clause comparison of HOS-010 v0.5 §§13.5–13.11 against HOS-004 v0.6 §10.3 and HOS-009 v0.3 §8.4.
- RTM source-clause and parent-child lineage check for HOS-010-AR-002-58..86; v2.9 structural recount confirms 2,261 atomic rows, 2,261 unique IDs, and 86 children under HOS-010-RQ-002.
- Independent architecture/security review of the revised contract.
- Later adapter-level contract tests for all HOS-004 §10.3 cases (a)–(m): initial-check/withdrawal race; queued-response suppression; transport-first order; delayed queue; repeated race; buffering/cancellation/authority faults; no-egress-without-receipt; crash after acceptance; crash before acceptance; receipt replay; retry identity; withdrawal during unknown; timeout/outage/escalation.
- Review HOS-009 implications for receipt metadata, audit retention, user-facing withdrawal acknowledgement, and escalation ownership.
- Confirm HOS-011 ADR-HOS-003 remains open until an authorized decision is made.

**Evidence owner:** TBD — accountable architecture/integration owner must be assigned.  
**Independent reviewer:** TBD — must be distinct from the author/change proposer.  
**Required approvers:** affected HOS-004, HOS-009, HOS-010 domain owners; HOS-011 ADR authority where required; security/privacy/data authority; designated policy/change authority under HOS-012. No approver is inferred or recorded as having approved.

## 8. Rollback / containment

This change currently modifies documentation and traceability artifacts only. If rejected, restore the pre-change baseline (HOS-010 v0.3 and RTM v2.5) through a traceable follow-up commit while preserving this change record and review history. No production rollback, data migration, runtime containment, or service change is applicable because none is authorized or performed.

Until the contract is accepted and any later implementation is separately authorized and verified, protected release must remain blocked wherever the HOS-004 receipt, ordering, or recovery guarantees cannot be demonstrated. Withdrawal must not be delayed by that block.

## 9. Unresolved decisions and approval gates

- ADR-HOS-001: authoritative consent/permission relationship remains open.
- ADR-HOS-003: actual boundary-event order versus later reconciliation-commit chronology representation remains open.
- Named recovery/operations owner and escalation route remain TBD.
- Selected transport adapter/provider and its evidence capabilities remain unselected.
- HOS-010 v0.5 is the current affected-document draft and remains pending explicit owner approval.
- HOS-010-AR-002-58..86 remain Proposed; owners TBD; evidence Pending. The current RTM v2.9 register retains Proposed status, TBD owners, and Pending acceptance evidence; no approval state is inferred.
- HOS-XDOC-002 remains open pending independent cross-document review and acceptance; this amendment is not self-approval.
- HOS-XDOC-001 remains open and blocks affected protected processing/release implementation.
- Internal readiness remains 0/12; third-party review remains deferred until all twelve documents are internally ready.

## 10. Explicit non-effects

This change does not:
- approve HOS-010 or any other HOS document;
- accept ADR-HOS-001 or ADR-HOS-003;
- resolve Identity/LifeConsent ownership or assign a recovery authority;
- select a database, transaction, lock, lease, broker, queue, provider, adapter, or service topology;
- authorize code, schema, API, service, adapter, migration, tests, deployment, or release implementation;
- claim that any adapter, runtime, test, CI, preflight, or production behavior has been verified.


## 11. Follow-on controlled amendment — HOS-010 v0.5 and RTM v2.7

**Status:** PROPOSED — pending affected-owner, ADR, security/privacy, and independent review. This follow-on does not replace or self-approve the original change record.

The second-pass review identified that HOS-010 v0.4 still did not explicitly translate the provisional eligibility-token lifecycle, final-boundary revalidation, stale-token queue race, HOS-009 §8.4 in-flight states, or the full HOS-004 §10.3 audit metadata and concurrency acceptance obligations. HOS-010 was therefore advanced to v0.5 with:

1. §13.8 expanded into thirteen explicit acceptance cases (A–M), each with a race/fault, expected integration outcome, and minimum independently reviewable evidence.
2. §13.9 added the complete technology-neutral audit/recovery metadata vocabulary: six event kinds, four reconciliation states, durable ordering-authority commit sequence, separate boundary-event order proof, opaque run/attempt references, and receipt/unresolved-outcome reference.
3. §13.10 defined the provisional, scope-bound eligibility/fencing token lifecycle and mandatory final-boundary revalidation by the same logical ordering authority. Withdrawal-first invalidates the token and suppresses queued work; transport-first requires verifiable event-order evidence.
4. §13.11 mapped HOS-009 §8.4 in-flight states and authority/adapter/cancellation failures to explicit integration outcomes and evidence.
5. The HOS-010 acceptance checklist was extended. No storage, transaction, lock, broker, provider, adapter, or topology was selected.

RTM v2.7 adds `HOS-010-AR-002-62..73`, bringing `HOS-010-RQ-002` to 73 child obligations. The register was structurally recounted at 2,248 atomic rows and 2,248 unique IDs across 37 parent lineage groups. All rows remain Proposed, owners TBD, and acceptance evidence Pending.

**Updated disposition:** The specific HOS-XDOC-002-R1 specification omission is addressed in the current draft text and traceability mapping. HOS-XDOC-002 itself remains OPEN pending an independent cross-document review, selected-adapter feasibility evidence, contract/negative-path tests, and explicit owner acceptance. HOS-XDOC-001 and HOS-COV-003 remain OPEN/BLOCKER. ADR-HOS-001/002/003 remain PROPOSED. Internal readiness remains 0/12; third-party review remains deferred.

No tests, CI, preflight, runtime, adapter, deployment, or production behavior were executed or verified. No owner approval, ADR acceptance, implementation authorization, or release authorization is granted.


## 12. Concurrency traceability refinement — HOS-010 §13.8 / RTM v2.8

**Status:** PROPOSED — traceability granularity correction; no architecture decision or implementation authority granted.

A follow-on review found that HOS-010 v0.5 §13.8 contained thirteen separate acceptance cases A–M, but RTM v2.7 represented all HOS-004 §10.3 cases (a)–(m) in one aggregate atomic row (`HOS-010-AR-002-73`). This did not permit independent requirement/evidence disposition for each scenario.

The controlled traceability correction is:
- `HOS-010-AR-002-73` now maps only case (a) / HOS-010 §13.8(A).
- `HOS-010-AR-002-74..85` separately map cases (b)–(m) / HOS-010 §13.8(B)–(M).
- HOS-010 §13.8 adds an explicit HOS-004 §10.3 source-case column.
- Case (l) explicitly requires an effective-withdrawal acknowledgement after durable fence commit while separately disclosing pending reconciliation of the prior egress attempt.
- Case (m) requires the documented owner/escalation path. Because ADR-HOS-002 remains PROPOSED and the owner/path is not assigned, this is an explicit unresolved governance blocker; no recovery authority or resume permission is inferred.

RTM v2.8 contains 2,260 atomic rows and 2,260 unique IDs across 37 parent groups. `HOS-010-RQ-002` contains 85 child obligations; HOS-010 contains 303 atomic requirements. All remain Proposed, owners TBD, and evidence Pending.

Cross-document review outcome: HOS-004 v0.6 §10.3 cases (a)–(m), HOS-009 v0.3 §§8.3–8.4, and HOS-010 v0.5 §§13.8–13.11 are aligned at the draft-contract level. HOS-011 ADR-HOS-001/002/003 remain PROPOSED. HOS-012 v0.2 remains DRAFT with no effective approval record. HOS-XDOC-001, HOS-XDOC-002, and HOS-COV-003 remain open as previously scoped; the mapping correction does not close independent-review, adapter-feasibility, test, or owner-acceptance gates.

No tests, adapter, CI, preflight, runtime, deployment, production behavior, owner approval, ADR acceptance, implementation authorization, or release authorization was executed or granted.


## 13. Post-withdrawal processing denial — HOS-010 v0.5 / RTM v2.9

**Status:** PROPOSED — cross-document specification correction; no implementation or approval authority granted.

A further cross-document review identified a narrow wording gap: HOS-009 §8.3 requires denial of both new protected processing and final handoffs after the authoritative withdrawal fence, while HOS-010 §13.2 previously named new handoffs but did not explicitly prohibit starting new protected processing after the fence.

HOS-010 §13.2 now explicitly denies new protected processing and final handoffs after the fence, requires cancellation/suppression of in-flight processing/results where possible, and requires stale-token rejection at the final boundary. §13.11 now has a separate `New protected processing requested after fence` state requiring rejection before protected source reads/processing and prohibiting minting a new eligible token.

RTM v2.9 adds `HOS-010-AR-002-86`, sourced to HOS-010 §§13.2/13.11 and HOS-009 §8.3. `HOS-010-RQ-002` now has 86 child obligations. The register contains 2,261 atomic rows, 2,261 unique IDs, and 37 parent groups; HOS-010 contains 304 atomic rows. All rows remain Proposed, owners TBD, and evidence Pending.

This closes the identified draft-text/traceability omission only. HOS-XDOC-001, HOS-XDOC-002, and HOS-COV-003 remain open. ADR-HOS-001/002/003 remain PROPOSED. HOS-012 remains DRAFT with no effective approval record. Independent review, authority assignments, selected-adapter feasibility, contract/negative-path tests, and owner acceptance remain outstanding. Internal readiness remains 0/12; third-party review remains deferred.

No tests, adapter, CI, preflight, runtime, deployment, production behavior, owner approval, ADR acceptance, implementation authorization, or release authorization was executed or granted.
