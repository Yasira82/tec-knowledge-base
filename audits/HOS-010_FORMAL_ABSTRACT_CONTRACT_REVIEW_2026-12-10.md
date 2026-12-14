# HOS-010 — Formal Abstract Contract Review

> **Document ID:** HOS-010-G0-REVIEW  
> **Version:** 0.1 — Internal documentation review  
> **Date:** 2026-12-10  
> **Status:** REVIEW COMPLETED — G0 BLOCKED / NOT APPROVED  
> **Scope:** Formal-verification readiness, abstract ordering semantics, counterexample and EWG crosswalk consistency  
> **Implementation authorization:** None  
> **Formal execution:** None — no executable model, parser/type-check, state-space exploration, or model checking was run.

## 1. Purpose

This review checks whether the proposed HOS-010 abstract state machine and its formal-verification plan faithfully preserve the normative semantics in the inspected HOS documents and whether the proposed properties/counterexamples are sufficiently precise to proceed toward an executable formal model.

This is a documentation-level semantic review. It does not approve a protocol, appoint authorities or reviewers, select an adapter, close blockers, or establish implementation correctness.

## 2. Reviewed source baseline

| Source | Revision | Reviewed clauses / use |
|---|---|---|
| HOS-004 — Evidence & Provenance Architecture | v0.6, blob `b633cec4d1d8582c07c8c96eee1075fcc11687ac` | §10.3, effective withdrawal point, Server Egress Boundary, ordering authority, terminal outcome, crash recovery, scenarios (a)–(m) |
| HOS-009 — Privacy, Consent & Governance | v0.3, blob `fe1f7c06df3edfdd1ba77211f211e50d199484c2` | §§7.3, 8.3–8.4, consent authority, durable fence, acknowledgement, in-flight states |
| HOS-010 — System Integration & API Contracts | v0.5, blob `fa333f042476fa034073536f0a9e305f299a9566` | §§13.5–13.11, serialized terminal outcome, durable receipt, recovery, scenarios A–M, final-boundary revalidation, outage semantics |
| HOS-010 — Formal Ordering State Machine & Failure Model | v0.1, reviewed branch revision before this review | State dimensions, transitions T-01..T-08, F/B/R semantics, INV-01..15 |
| HOS-010 — Formal Verification Readiness & Counterexample Plan | v0.1, reviewed branch revision before this review | Candidate properties, CE catalogue, assumptions, EWG and HOS-004 crosswalk |
| HOS-010 — EWG Case Fixture & Assertion Specification | v0.1, reviewed branch revision before this review | Global assertions and deterministic fixtures EWG-01..18 |

**Scope exclusion:** HOS-003 source content was not fetched, opened, or reviewed. It remains outside this review. No statement about its content or requirements is made.

## 3. Findings

### G0-001 — Terminal-outcome commit and recovery/reconciliation commit were overloaded

**Severity:** BLOCKER — semantic precision required before executable modeling.

HOS-004 §10.3 distinguishes the transport-boundary event from the durable Egress Outcome Commit and from later recovery after an ambiguous attempt. HOS-010 §§13.5–13.7 separately requires (a) serialized terminal-outcome commitment for a resolved handoff and (b) same-attempt recovery/reconciliation when the original result was ambiguous.

The earlier abstract notation used R for a “reconciliation/terminal-outcome commit”, which could incorrectly imply that the normal serialized terminal commit and later recovery commit are one event.

**Correction applied:**
- F = durable withdrawal-fence commit.
- B = factual boundary acceptance/rejection event.
- C = durable terminal-outcome commit for a conclusive attempt; in a normal resolved handoff it belongs to the same logical serialization contract as final validation and B.
- R = later recovery/reconciliation commit for a previously unresolved attempt. Recovery may atomically include C when evidence becomes conclusive, but C and R remain distinct semantic facts.
- Neither C nor R commit chronology proves the original F/B event order.

Updated the Formal Ordering State Machine and the Formal Verification Readiness Plan. The exact physical transaction relationship between C and R remains TBD pending protocol/authority decisions.

### G0-002 — A post-fence boundary acceptance must remain a factual egress event

**Severity:** BLOCKER — evidence truthfulness / safety-property precision.

The earlier wording said an AFTER_FENCE event must not be represented as a normal EGRESS_CROSSED success. That wording was insufficiently explicit and could be misread as suppressing the factual crossing.

HOS-004 §10.3 requires the protocol to prevent post-fence protected handoff. If an adapter nevertheless accepts bytes after F, the record must not erase or deny that boundary fact.

**Correction applied:**
- Preserve boundaryOutcome=ACCEPTED and factual EGRESS_CROSSED when B is proven.
- Independently set complianceDisposition=CONTRACT_VIOLATION and raise the security/contract incident.
- Never relabel the actual crossing as RELEASE_SUPPRESSED or present it as compliant/authorized success.
- INV-02 is now stated as a safety property under the approved authority/adapter contract; fault-injected adapter violations are explicit counterexample schedules.

Updated the state machine, plan, and CE-02/CE-17 expected results. This correction preserves truth without weakening the required no-post-fence-handoff property.

### G0-003 — Final-validation failure must not erase an accepted boundary event

**Severity:** HIGH — counterexample truth semantics.

The previous CE-03 expected “no EGRESS_CROSSED accepted” even though its schedule explicitly said B was accepted. That conflated authorization/compliance with the factual boundary event.

**Correction applied:** CE-03 now requires preserving factual EGRESS_CROSSED if B is verifiably accepted, while separately recording the missing/mismatched final-validation contract violation. It must not be relabeled as suppression.

### G0-004 — The model omitted control variables needed to express source obligations

**Severity:** HIGH — model completeness.

The prior state-variable inventory did not explicitly represent final validation, protected processing, queue disposition, withdrawal acknowledgement delivery, terminal commit, reconciliation commit, or compliance disposition. These are necessary to check HOS-004 §10.3, HOS-009 §§8.3–8.4, HOS-010 §§13.5–13.11, and EWG-16/17/18.

**Correction applied:** added candidate variables for:
- `finalValidation[attempt]`
- `protectedProcessing[scope]`
- `queueDisposition[attempt]`
- `withdrawalAckState[scope]`
- `terminalCommit[attempt]`
- `reconciliationCommit[attempt]`
- `complianceDisposition[attempt]`

These are semantic model variables only; no physical schema or implementation has been selected.

### G0-005 — Scope propagation to descendants was not established by the inspected source

**Severity:** HIGH — scope correctness.

The previous INV-12 wording introduced “explicitly governed descendants” before the canonical scope hierarchy and propagation rules were approved. HOS-004 defines the minimum scope in terms of user/account, purpose, and data scope, while the model's scope hierarchy remains unresolved.

**Correction applied:** INV-12 now applies to the canonical permission scope defined by approved policy. Propagation to related scopes may be modeled only after the relationship is explicit and approved. No implicit descendant or global ordering is assumed.

### G0-006 — Liveness wording could imply forced resolution of insufficient evidence

**Severity:** HIGH — fail-closed semantics.

The previous L-03 stated that recoverable UNKNOWN eventually resolves to crossed or suppressed. HOS-004 §10.3 and HOS-010 §13.7 require UNKNOWN/PENDING or UNRESOLVABLE to remain when evidence is absent or insufficient.

**Correction applied:** L-03 is conditional on sufficient same-attempt evidence eventually becoming available and an authorized recovery path remaining available. If evidence remains insufficient, UNKNOWN/UNRESOLVABLE and escalation remain valid safe outcomes. No liveness assumption may force a fabricated crossed/suppressed result.

### G0-007 — INV-15 is not solely a temporal state invariant

**Severity:** HIGH — property classification.

Privacy-minimal evidence cannot be meaningfully checked until the evidence schema, field allowlist, data types, retention, and access rules are approved. The previous description risked implying a finite-state temporal invariant could prove absence of sensitive data.

**Correction applied:** INV-15 is now classified primarily as a static schema/type and data-inspection property, dependent on an approved field allowlist and privacy review. It remains a required acceptance property but is not represented as a temporal property alone.

### G0-008 — Counterexample and source-case crosswalk contained incorrect mappings

**Severity:** MEDIUM — traceability.

The earlier crosswalk mapped EWG-18 and HOS-004 case (m) to CE-14, which is specifically acknowledgement-channel outage after a durable fence. HOS-004 case (m) and EWG-13a/b/c concern timeout, adapter outage, missing receipt, and escalation; EWG-18 concerns withdrawal/deletion/reconciliation vocabulary.

**Correction applied:**
- Added CE-21 for lifecycle vocabulary collapse and false recall/suppression claims.
- Added CE-22 for missing escalation path/owner while UNKNOWN persists.
- Mapped EWG-18 to CE-21.
- Mapped HOS-004 case (m) to EWG-13a/b/c and CE-07/19/22.

### G0-009 — Ambiguous fence-commit response was not modeled separately

**Severity:** BLOCKER — withdrawal acknowledgement semantics.

The earlier state model distinguished FENCED from FENCE_UNCONFIRMED but did not distinguish a definitive non-commit from a request whose commit may have succeeded while the response was lost. HOS-009 §8.3 and HOS-010 §13.11 prohibit an effective-withdrawal claim without durable fence proof; they also require recovery to preserve the actual durable state.

**Correction applied:**
- Added `FENCE_COMMIT_UNKNOWN` as distinct from definitive `FENCE_UNCONFIRMED`.
- Added candidate `withdrawalRequestId[scope]` and `fenceCommitKnowledge[scope]`.
- Added CE-23: ambiguous fence commit response; resolve by querying the same request identity, fail closed, and do not acknowledge effective withdrawal until durable F is confirmed.
- Added EWG-17c as a proposed fixture for this distinct fault.

EWG-17c is a proposed test-specification extension, not an executed test. Authority idempotency and status-query semantics remain TBD.

## 4. Corrections applied to branch artifacts

| Artifact | Correction |
|---|---|
| `HOS-010_FORMAL_ORDERING_STATE_MACHINE_AND_FAILURE_MODEL_2026-12-10.md` | F/B/C/R distinction; preserve factual post-fence crossing with independent violation disposition; add FENCE_COMMIT_UNKNOWN |
| `HOS-010_FORMAL_VERIFICATION_READINESS_AND_COUNTEREXAMPLE_PLAN_2026-12-10.md` | Expand model variables; refine INV-02/03/12/15; revise CE-02/03/11/17/20; add CE-21/22/23; correct EWG/HOS-004 mappings; revise L-03; add EWG-17c |
| `HOS-010_EWG_CASE_FIXTURE_AND_ASSERTION_SPEC_2026-12-10.md` | Add proposed EWG-17c fixture for ambiguous fence-commit response |

All three changes are documentation-only. No executable model or implementation was created.

## 5. Remaining G0 blockers and unresolved assumptions

The following remain unresolved and prevent G0 approval and G1 formalization:

1. Platform consent-state authority and mandate (ADR-HOS-001 remains PROPOSED).
2. Relationship among platform consent-state authority, LifeConsent capability, and Egress/Withdrawal Ordering Authority.
3. Egress/Withdrawal Ordering Authority and its serialization/linearization contract for F, final validation, B, and C.
4. Event-order proof and relationship of C/R to the actual F/B event history (ADR-HOS-003 remains PROPOSED).
5. Recovery/escalation authority, idempotency, status-query contract, timeout and containment rules (ADR-HOS-002 remains PROPOSED).
6. Exact Server Egress Boundary and assurance level.
7. Concrete adapter/provider, runtime, buffering, cancellation, durable receipt, observer completeness, and failure semantics.
8. Permission scope canonicalization and any explicit cross-scope propagation rules.
9. Evidence schema/field allowlist, privacy owner, retention and access rules.
10. Independent formal-methods, distributed-systems/security, privacy, integration, and UX reviewers.
11. Formalism/tool choice, finite bounds, and reproducible execution environment.

No role or reviewer is appointed by this review. The Product Owner remains the final product-level approval authority, not a substitute for specialist decision rights or independent review.

## 6. Gate disposition

| Gate / item | Current disposition |
|---|---|
| Documentation-level G0 consistency review | <span>Completed as review work; corrections recorded</span> |
| G0 abstract contract approval | **BLOCKED / NOT APPROVED** |
| G1 formal syntax/type-check | NOT STARTED |
| G2 finite-state exploration | NOT STARTED |
| G3 invariant checking | NOT RUN |
| Counterexample execution | NOT RUN — CE-01..23 are planned traces only |
| EWG-01..18 and proposed EWG-17c | NOT RUN |
| ADR-HOS-001/002/003 | PROPOSED |
| HOS-XDOC-002 / HOS-COV-003 | OPEN/BLOCKER |
| Applicable HOS readiness | 0/12 |
| Independent reviewer assignment | TBD |
| Third-party review | DEFERRED |
| Implementation / deployment / release authorization | NONE |
| HOS-003 source | NOT OPENED; EXCLUDED |

## 7. Next decision

The next valid gate is not model-checker execution. It is an authorized decision on the ordering authority and the exact relationship among F, B, C, and R, followed by independent review of the revised abstract contract. Only then may the team select a formalism and translate the contract into executable model source.

This review closes no normative requirement, blocker, ADR, or approval gate.
