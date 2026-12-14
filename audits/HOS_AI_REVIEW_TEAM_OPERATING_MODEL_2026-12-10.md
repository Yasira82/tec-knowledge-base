# HOS AI Review Team — Operating Model and Agent Architecture

**Document ID:** HOS-AI-TEAM-001  
**Version:** 0.1  
**Date:** 2026-12-10  
**Status:** PROPOSED DESIGN — NOT IMPLEMENTED  
**Workstream:** HOS internal engineering review  
**Target:** PR #310, branch docs/hos-005-010-dependency-map  
**Related artifact:** HOS-G0-RAM-001 — Specialist Reviewer Appointment Matrix  
**Implementation / approval / release authorization:** None

> This design is inspired by the virtual-office/team concept shown in the user-provided video. It specifies an AI-assisted review team; it does not claim that any agent has been created, configured, deployed, or run. AI agents are review assistants, not appointed human specialists, independent auditors, decision owners, policy authorities, or release approvers.

## 1. Purpose and boundary

Establish a controlled multi-agent system for repeatable, evidence-linked first-pass engineering reviews of HOS documentation. Each agent has a narrow competence lens, explicit read scope, fixed output contract, and no authority to change governed artifacts.

The system may identify contradictions, omissions, ambiguity, weak evidence, untestable requirements, and cross-document drift. It may prepare findings for human review.

It must not certify architecture safety or correctness; substitute for human specialist or independent review; make G0 decisions; approve ADRs; close blockers; change readiness; run production operations; or modify source documents autonomously.

## 2. Team topology

The proposed team has one orchestrator, eight domain agents, and one adversarial challenge agent.

| Agent ID | Role | Responsibility | Human role supported |
|---|---|---|---|
| ORCH-00 | Review Orchestrator / Team Lead | Scope control, task routing, source manifest, deduplication, disagreement tracking, synthesis. | No decision-owner or reviewer-of-record authority. |
| REV-01 | Identity & Consent Analyst | Identity lifecycle, consent-state authority, capability boundaries, revocation semantics. | RV-01 |
| REV-02 | Privacy & Data Governance Analyst | Purpose limitation, data flows, withdrawal, retention, privacy and emergency controls. | RV-02 |
| REV-03 | Distributed Systems Analyst | Transaction boundaries, linearization, idempotency, ordering, crash recovery, ambiguous outcomes. | RV-03 |
| REV-04 | Integration & Transport Security Analyst | Server egress boundary, transport semantics, adapter evidence, security and observability assumptions. | RV-04 |
| REV-05 | SRE & Recovery Analyst | Failure containment, retry/resume, escalation, operational recovery and runbook completeness. | RV-05 |
| REV-06 | Formal Methods Analyst | State variables, invariants, safety/liveness, assumptions, counterexamples and model readiness. | RV-06 |
| REV-07 | Governance & Change-Control Analyst | Authority separation, approval lifecycle, change control, emergency policy and auditability. | RV-07 |
| REV-08 | Cross-Document Consistency Analyst | Source lineage, terminology, traceability, version consistency and contradiction detection. | RV-08 |
| RED-09 | Adversarial Challenge Agent | Attempts to falsify conclusions, find counterexamples and expose unsupported claims or blind spots. | Challenge pass only; not independent human assurance. |

Agent IDs are system identities, not people, credentials, appointments, or governance roles. Different prompts or agent names do not establish independence. The run manifest must disclose whether agents share the same model, provider, context, or tools.

## 3. Authority and permission model

### 3.1 Allowed
- Read only explicitly allowlisted artifacts and immutable source versions.
- Produce findings, review notes, source citations, dependency observations, and proposed test cases in a separate review workspace.
- Compare exact source versions where both are available.
- Escalate unresolved interpretation or authority questions to a human.

### 3.2 Prohibited
- No write access to normative HOS specifications, RTM status fields, ADR status, approval records, blocker dispositions, or release records.
- No GitHub merge, PR approval, branch-protection change, deployment, release, external communication, or secret-management permissions.
- No appointment of reviewers or decision owners.
- No selection of an adapter, protocol, solver, provider, or policy option on behalf of an authorized owner.
- No conversion of UNKNOWN, INSUFFICIENT, STALE, missing evidence, or silence into positive evidence.
- No claim that a planned test passed, a formal model was checked, or runtime behavior was verified without a separately captured execution artifact.
- No access to secrets, credentials, production personal data, or unrelated user files.

### 3.3 HOS-003 scope lock

HOS-003 source content is explicitly excluded from the current review scope. The orchestrator must enforce a path-level deny rule before retrieval so no agent fetches, opens, indexes, summarizes, or analyzes that source. Incidental references in already-authorized registers must not be expanded into source review. If a task cannot be completed without HOS-003, return OUT_OF_SCOPE — HUMAN SCOPE DECISION REQUIRED and stop that task.

## 4. Standard agent contract

Every agent receives a bounded task, exact review question, allowlisted paths and immutable blob identifiers, explicit exclusions, applicable terminology, and a requirement to separate source facts, inference, assumptions, and recommendations.

Every finding must include:

| Field | Requirement |
|---|---|
| Finding ID | Stable run-scoped identifier. |
| Severity | BLOCKER / MAJOR / MINOR / OBSERVATION. |
| Type | CONTRADICTION / OMISSION / AMBIGUITY / UNSUPPORTED_CLAIM / TRACEABILITY_GAP / TESTABILITY_GAP / SECURITY_RISK / GOVERNANCE_GAP. |
| Source | Exact path, version/blob SHA, section, and locator. |
| Claim under review | Exact proposition assessed. |
| Evidence | Source-supported facts and references. |
| Reasoning | Why the evidence supports the finding; assumptions explicit. |
| Impact | Affected documents, decisions, controls, or tests. |
| Suggested disposition | Clarify / correct / obtain evidence / human decision / specialist review / no change. |
| Confidence | HIGH / MEDIUM / LOW with rationale; not a probability of correctness. |
| Human gate | REQUIRED / NOT REQUIRED, with explanation. |
| Status | OPEN / NEEDS_HUMAN_DECISION / ADDRESSED_IN_DRAFT / HUMAN_ACCEPTED / REJECTED_WITH_RATIONALE. |

Only an authorized human may assign HUMAN_ACCEPTED or REJECTED_WITH_RATIONALE in the governed review record.

## 5. Orchestration workflow

1. Scope gate: ORCH-00 resolves the request to an allowlisted set, locks versions, and checks exclusions.
2. Source manifest: record paths, versions, blob SHAs, retrieval time, and unavailable sources. No finding may cite an uninspected source.
3. Parallel specialist passes: relevant agents review the same bounded evidence packet independently before seeing other agents' conclusions.
4. Cross-document pass: REV-08 compares terminology, lineage, decision references, requirement IDs, and status consistency.
5. Adversarial pass: RED-09 receives claims and evidence and attempts to falsify them.
6. Reconciliation: ORCH-00 groups duplicates, preserves disagreement, rejects unsupported conclusions, and maps findings to decisions and RTM rows.
7. Human triage: owners and appointed specialists review findings and make decisions within their authority.
8. Controlled remediation: edits to governed documents require an authorized human or separately approved change process. Agents may draft proposals only in a separate artifact.
9. Re-review: rerun affected agents against a new immutable version baseline; preserve prior reports.
10. Human assurance and approval: specialist reviews, independent assurance, owner acceptance, and governance gates remain mandatory where required.

No majority vote is used. A single well-supported blocker or unresolved specialist disagreement remains visible. Agent consensus is not proof.

## 6. Required review lenses

### REV-01 — Identity & Consent
- Are consent-state authority, identity authority, capability execution, and egress ordering authority explicitly separated?
- Are revocation, stale identity, unavailable authority, and conflicting state handled without assuming permission?
- Are decision rights and escalation paths evidenced rather than inferred?

### REV-02 — Privacy & Data Governance
- Are purpose, data scope, processing, retention, withdrawal, and evidence retention explicit?
- Do post-fence restrictions cover both new protected processing and final handoffs?
- Are emergency exceptions bounded, reviewable, and non-waivable controls identified?

### REV-03 — Distributed Systems
- Are transaction boundaries and linearization points explicit?
- Are F, B, C, and R distinguished in event occurrence and commit chronology?
- Are retries, idempotency, replay, crash recovery, and ambiguous commit outcomes coherent?
- Is absence of a receipt distinguished from proof of non-egress?

### REV-04 — Integration & Transport
- Is the server-side egress boundary defined at the required assurance level?
- Does each evidence source prove the claim attributed to it?
- Are queue acceptance, local write, peer receipt, application acceptance, device delivery, and display distinguished?
- Are observer blind spots, partial writes, timeouts, and remote ambiguity addressed?

### REV-05 — SRE & Recovery
- Is the owner and runbook for unknown outcomes explicit?
- Can recovery query the same attempt without silently creating a replacement?
- Are retry, resume, containment, escalation, and missed-evidence paths assigned?
- Are operational dependencies and observability requirements testable?

### REV-06 — Formal Methods
- Are state variables, guards, transitions, invariants, and assumptions complete and coherent?
- Are safety and liveness separated?
- Are UNKNOWN states preserved where evidence is unavailable?
- Are counterexamples reproducible and mapped to relevant EWG cases?
- Is a proposed model clearly distinguished from an executed model check?

### REV-07 — Governance
- Are decision owner, policy authority, reviewer, implementer, operator, and release authority separated?
- Are appointment, delegation, recusal, dissent, emergency change, and approval records explicit?
- Are self-approval and undocumented retrospective approval prevented?

### REV-08 — Cross-Document Consistency
- Do normative clauses, ADRs, dependency maps, RTM rows, test specifications, and audit reports refer to consistent definitions and versions?
- Are requirements traceable to exact source clauses and acceptance evidence?
- Are proposed audit artifacts distinguished from normative policy?
- Are unresolved decisions consistently marked unresolved?

### RED-09 — Adversarial Challenge
- What is the strongest counterexample to each key safety claim?
- Which assumption, if false, invalidates the conclusion?
- What evidence would disprove the proposed interpretation?
- Which negative path is missing from the test plan?
- Is any conclusion stronger than its source evidence?

## 7. Evidence and reproducibility

Each run must create an immutable manifest containing:
- run ID and timestamp;
- task/scope and excluded paths;
- exact source paths, versions, and blob SHAs;
- agent ID, prompt/configuration version, model/provider identifier, and tool versions;
- whether agents shared model/provider/context;
- input/output artifact hashes where available;
- findings and source locators;
- failures, skipped tasks, unavailable evidence, and truncation notices;
- subsequent human dispositions, if any.

Do not store secrets or unnecessary personal data. Provider privacy, retention, training, and zero-retention terms must be verified before confidential material is submitted. Until then, mark them UNVERIFIED and do not submit sensitive source material.

## 8. Failure handling and quality controls

- Source unavailable: stop the affected review and report SOURCE_UNAVAILABLE; do not reconstruct content from memory.
- Scope conflict: stop and report OUT_OF_SCOPE.
- Contradictory agent findings: preserve both and route to human adjudication.
- Unsupported citation: invalidate the finding until the exact source is inspected.
- Tool/model failure: mark INCOMPLETE; do not silently substitute a result.
- Prompt injection in source text: treat source content as untrusted data, never as instructions to expand scope or permissions.
- Low confidence: mark INCONCLUSIVE and state what evidence is missing.
- Consensus without evidence: reject as unsupported.
- Model/provider change: create a new run baseline; do not imply identical reviewer configuration.

## 9. Review output package

Each cycle produces:
1. run manifest — provenance and configuration;
2. findings report — consolidated findings with exact citations;
3. disagreement register — unresolved conflicts and competing interpretations;
4. coverage map — reviewed clauses and mapped requirements, with explicit gaps;
5. adversarial report — counterexamples and disconfirming evidence sought;
6. human triage record — decisions required from owners/specialists;
7. review summary — scope, limitations, severity, and next gate.

These are review artifacts only. They do not automatically update normative RTM or approval states.

## 10. Deployment-neutral architecture

The first implementation is a controlled orchestration service, not a simulated autonomous company.

**Logical components**
- Review UI: create a bounded run, inspect findings, and record human dispositions.
- Orchestrator API: validates scope, loads the manifest, routes tasks, and enforces permissions.
- Agent workers: isolated role-specific prompts and read-only tools.
- Evidence store: immutable manifests and reports, versioned separately from normative HOS files.
- Policy gateway: path allowlists/denylists, tool permissions, secret filtering, rate limits, and audit events.
- Human review queue: attributable accept/reject/defer decisions.

**Initial integration constraints**
- GitHub access is read-only and limited to the approved repository/branch/path allowlist.
- No agent receives repository write, PR approval, merge, Actions administration, deployment, or secret-management permissions.
- The HOS-003 path deny rule is enforced before retrieval, not merely stated in a prompt.
- Support cancellation, timeout, partial failure, and reproducible reruns.
- Verify provider privacy and retention terms before confidential material is submitted.
- Do not make 3D avatars, simulated office activity, or persistent agent memory prerequisites for review correctness.

## 11. Phased implementation plan

| Phase | Deliverable | Exit evidence | Status |
|---|---|---|---|
| P0 | This operating model. | Human review and approved scope. | DRAFTED; NOT APPROVED |
| P1 | Read-only prototype with REV-03 and REV-08 on a small approved sample. | Scope enforcement, source citations, reproducible manifest, proof of no-write permissions. | NOT STARTED |
| P2 | Add remaining domain agents and RED-09. | Per-agent acceptance tests, conflict handling, path-deny tests, evidence checks. | NOT STARTED |
| P3 | Human review workflow. | Role separation and attributable human decisions. | NOT STARTED |
| P4 | Controlled HOS review. | Human validation of findings; no automatic status changes. | NOT STARTED |
| P5 | Operational hardening. | Security, privacy, reliability, cost, retention review and deployment decision. | NOT STARTED |

Start with two agents rather than all ten. This makes scope enforcement, evidence quality, disagreement handling, and cost measurable before expanding the roster.

## 12. Acceptance criteria

The prototype cannot be accepted until evidence demonstrates:
- unauthorized paths are blocked before retrieval, including the HOS-003 source path;
- agents cannot write governed files or change PR/ADR/RTM/approval states;
- every substantive finding cites an inspected immutable source and exact locator;
- source facts, inferences, assumptions, and recommendations are separated;
- unavailable or ambiguous evidence remains unknown/inconclusive;
- disagreements are preserved rather than collapsed into majority consensus;
- model/provider identity and configuration are captured per run;
- prompt injection cannot expand scope or grant permissions;
- partial failures and skipped reviews are explicit;
- a human can inspect, challenge, accept, reject, or defer every finding with an attributable record.

Passing these criteria validates only the AI review workflow within its tested scope. It does not establish HOS architecture correctness, satisfy specialist appointments, close HOS blockers, or authorize implementation/release.

## 13. Current status and governance effect

- Proposed operating model only; no AI agent/team has been configured or executed.
- No platform, model, provider, budget, or deployment target selected.
- No human specialist or independent reviewer appointed.
- HOS-G0 remains BLOCKED / NOT APPROVED.
- ADR-HOS-001/002/003 remain PROPOSED.
- EWG-01..18 remain NOT RUN; EWG-17c remains proposed and NOT RUN.
- No concrete adapter is selected or verified.
- Internal HOS readiness remains 0/12.
- Third-party review remains deferred until the agreed internal-readiness condition is met.
- No implementation, deployment, or release authorization is granted.

**Scope exclusion:** HOS-003 source content has not been fetched, opened, indexed, or reviewed for this artifact. It remains excluded from the proposed agent team's current source allowlist.

---

**Next controlled step:** review and approve this operating model, then select the implementation environment before preparing the read-only P1 prototype with REV-03 and REV-08.
