# TEC Life — Evidence & Provenance Architecture

**Document ID:** HOS-004  
**Version:** 0.6  
**Date:** 2026-12-09  
**Status:** DRAFT — ARCHITECTURAL SPECIFICATION  
**Governance State:** Pending Explicit Owner Approval  
**Implementation Authorization:** None  
**Scope:** TEC Life / Human OS  
**Truth State:** Proposed Architecture; implementation facts are separately identified in §13.  
**Verification:** Documentation Verified for this revision; claim-level code inspection is itemized in §13.1 with exact source revisions where captured; runtime behavior is Not Verified.

> This document defines a proposed logical architecture for evidence and provenance. It does not authorize database migrations, API changes, service implementation, AI-provider changes, frontend work, or deployment.

### Claim classification used in this document

| Label | Meaning |
|---|---|
| **Current State — Code Inspected** | A capability or limitation observed in inspected source code; not proof of deployment or runtime behavior. |
| **Documentation Verified** | A statement checked against the identified repository documentation or source artifact. |
| **Proposed / Future Vision** | A target architectural requirement, not a statement that the capability exists today. |
| **Runtime Verified** | Reserved for behavior directly verified in a running environment; no runtime claim is made by this document. |
| **Not Verified** | The available inspection does not establish the claim. |

Unless a section explicitly says Current State — Code Inspected, its architectural rules are **Proposed**. Governance State remains Pending Explicit Owner Approval; no implementation authorization is granted.

## 1. Purpose

HOS-004 specifies how Human OS should preserve the relationship between source records and statements derived from them. Its purpose is to make every analytical statement traceable, bounded, revisable, and invalidatable when its supporting basis is no longer eligible for use.

The architecture must prevent the system from:
- presenting an inference as a user declaration or verified fact;
- counting duplicated records as independent evidence;
- hiding contradictory or limiting evidence;
- treating missing information as negative or positive proof;
- using stale or withdrawn sources as if they were current and permitted;
- retaining derived conclusions after their required source basis has been invalidated;
- manufacturing numeric confidence or precision unsupported by a validated method.

HOS-004 builds on the conceptual vocabulary in HOS-003. It does not redefine the ontology or prescribe physical storage.

## 2. Scope and boundaries

### In scope
- Source identity and lineage.
- Evidence references and provenance metadata.
- Support, contradiction, qualification, and non-support relationships.
- Evidence quality versus interpretation confidence.
- Freshness, staleness, and time-bounded validity.
- Duplicate detection and evidence independence.
- Source permission context and eligibility checks.
- Deletion, withdrawal, and invalidation interfaces.
- Analytical method/version traceability.
- Derived-result dependency tracking and recomputation rules.
- Explainability requirements for user-facing conclusions.

### Out of scope
- Final consent and privacy policy; owned by HOS-009.
- Canonical ontology definitions; owned by HOS-003.
- Human development lifecycle and intervention semantics; owned by HOS-005.
- Physical database schema, migrations, indexes, or storage technology.
- Numeric confidence formulas or universal evidence scoring.
- UI visual design and detailed interaction flows; owned by HOS-008.
- API contracts and service topology; owned by HOS-010.
- Production implementation or deployment.

### System boundary

Evidence & Provenance is a logical capability across Human OS. It is not assumed to be a standalone microservice, a generic database table family, or a second copy of Life Core records.

Existing Life records remain authoritative in their owning modules. Derived analysis should reference those records through stable identifiers and the minimum metadata needed for traceability.

## 3. Architectural principles

1. **Source authority:** The original Life record remains the source of truth for its content.
2. **Reference, not replication:** Derived records retain references and provenance metadata; they do not copy source text merely for convenience.
3. **Typed epistemic status:** Declaration, observation, interpretation, proposal, and decision remain distinct.
4. **No automatic promotion:** Repetition or model agreement does not automatically convert an inference into a fact.
5. **Independence before counting:** Multiple records are not necessarily multiple independent pieces of evidence.
6. **Contradictions remain visible:** Conflicting evidence must not be silently discarded or averaged away.
7. **Unknown remains unknown:** Missing, inaccessible, or unverified data cannot be treated as proof of absence.
8. **Time matters:** Evidence is interpreted within its source time, event time, observation period, and analysis time.
9. **Method transparency:** Every derived result identifies the method and version that produced it.
10. **Permission is evaluated at use time:** A historical permission record does not by itself authorize every future processing operation.
11. **Invalidation propagates:** A derived result cannot remain eligible when a required source or permission basis has been invalidated.
12. **Human review remains explicit:** Evidence may support a proposal; it does not make a human decision.

## 4. Logical components

These are conceptual responsibilities, not mandatory tables or services.

### 4.1 Source Record

An existing record owned by a TEC Life module, such as a goal progress record, measurement, journey entry, kept memory answer, preference, or conversation-derived record.

A source record has its own identity, ownership, access rules, lifecycle, and authoritative content. Evidence architecture must not redefine those responsibilities.

### 4.2 Source Reference

A stable pointer to a source record, with enough metadata to resolve provenance and evaluate eligibility.

Proposed logical attributes:
- source system/module;
- source record type;
- stable source record identifier;
- source revision or version when available;
- source event/creation/update timestamps as applicable;
- source ownership/tenant boundary;
- source availability and lifecycle state.

A reference must not expose source content by default. Resolution must pass the owning module's access and permission checks.

### 4.3 Evidence Reference

A typed association between a Source Reference and a **specific Analysis Run**. Source Reference answers “which logical source record is this?”; Evidence Reference answers “how was that source used in this particular analysis?” The same Source Reference may therefore have multiple Evidence References across separate runs.

It identifies:
- which source is relevant;
- what portion or aspect is relevant, if the source supports safe field-level referencing;
- the role the source plays as an **input** to the analysis;
- the time/context scope;
- input eligibility, freshness, and independence assessment.

An Evidence Reference describes an input's role; it does not point forward to, or assert support for, an output that has not yet been produced. Evidence Reference is not itself proof that a claim is true.

### 4.4 Derived statement

A result produced by an Analysis Run, such as an Observation, Pattern, or Interpretation.

Each derived statement must preserve its own type and must not be represented as if it were the original source record. Its relationship to the run and to its inputs is recorded through output-derivation lineage (§5.1), not by making an input Evidence Reference describe a future output.

### 4.5 Analysis run

A bounded execution of a named analytical method against an explicitly eligible set of source references.

Proposed logical metadata:
- analysis identifier;
- method name and version;
- execution timestamp;
- applicable time window;
- permitted data categories used;
- source-reference set or reproducible reference manifest;
- eligibility outcome;
- result identifiers;
- limitations and warnings.

An analysis run record does not need to contain source text or a copy of the full prompt.

## 5. Provenance model

Every derived statement must have a provenance path that can be followed back to its originating records.

Logical lineage:

`Source Record → Source Reference → Evidence Reference → Analysis Run → Derived Statement`

An Analysis Run consumes an eligible evidence set and produces one or more derived statements. If a later analysis consumes an earlier derived statement, preserve an explicit dependency (`Derived Statement A → Analysis Run B → Derived Statement B`) without copying the original source content.

### 5.1 Required provenance questions

For every displayed analytical statement, the system should be able to answer:
1. Which original records contributed?
2. Which owning module controls each record?
3. What role did each source play?
4. What time period and context were considered?
5. Which method and version produced the result?
6. Which eligibility checks were applied?
7. What evidence was unavailable, stale, conflicting, or excluded?
8. What would invalidate or require recomputation of the result?

If these questions cannot be answered, the result must not be presented as a fully traceable conclusion.

**Non-circular lineage contract:** Input evidence and output derivation are different edge types:

- `Input Evidence: Source Reference → Evidence Reference → Analysis Run` records what the run consumed and each input's role/eligibility.
- `Output Derivation: Analysis Run → Derived Statement` records what the run produced.
- `Derived Dependency: Derived Statement → later Analysis Run` records a derived result consumed by a later run.

A derived statement may have multiple input Evidence References through its producing Analysis Run, but an input Evidence Reference must never be defined by a relationship to that not-yet-produced statement. Any user-facing support/contradiction explanation is a presentation of the run's evaluated inputs and output, not a reverse edge that changes the input's identity.

### 5.2 Provenance is not endorsement

A source reference establishes origin, not truth. A user declaration is evidence that the user made a declaration; it is not automatically external verification of the declared content.

Likewise, a source record can be authentic while its content is incomplete, mistaken, outdated, or context-limited.

### 5.3 Source revision

Keep **Source Identity** separate from **Source Revision**. Source Identity identifies the logical record in its owning module. Source Revision identifies a particular revision only when the owning module exposes a reliable revision/version token. Evidence Reference binds an analysis to the identity and, where available, the exact revision it used.

Where no revision token exists, record only stable identity and available timestamps, and do not imply an immutable snapshot. If the exact input state required by the method cannot be reconstructed, set reproducibility to `NOT_REPRODUCIBLE`; if reproducibility has not been evaluated, set it to `NOT_ASSESSED`. Do not introduce an additional “limited” reproducibility state.

**Historical fidelity labels (required):**

| Capability | Meaning | Permitted claim |
|---|---|---|
| Traceability | The lineage identifies which logical source records and method were involved. | “This result came from these source records.” |
| Reproducibility | The exact input state and method/configuration can be reconstructed and re-executed under a defined environment. | “This result can be reproduced from the preserved inputs and method.” |
| Historical Display | A prior result may be presented as a historical artifact when the applicable display policy permits it, independently of whether its original input state can be reconstructed. | “This is the result recorded at that time.” The interface separately states whether exact re-execution is available, unavailable, or not assessed. |

These are independent properties, not mutually exclusive run states. Record them as separate dimensions:

- **Traceability:** `TRACEABLE`, `PARTIAL`, or `UNTRACEABLE`, describing whether the lineage identifies the logical sources, their roles, and the method involved.
- **Reproducibility:** `REPRODUCIBLE`, `NOT_REPRODUCIBLE`, or `NOT_ASSESSED`, describing whether the exact input state and execution basis can be reconstructed to the level promised by the method.
- **Historical display eligibility:** `ALLOWED`, `NOT_ALLOWED`, or `NOT_ASSESSED`, determined separately under HOS-009 and the applicable source/retention rules. This is a permission to display a prior result as history, not a claim that the result is reproducible or currently valid.

A run may be traceable but not reproducible, reproducible and eligible for historical display, or reproducible but not eligible for historical display. Historical display eligibility is a separate policy decision under HOS-009 and does not depend on reproducibility status. If historical display is allowed, label the result as historical and separately disclose whether exact re-execution is `REPRODUCIBLE`, `NOT_REPRODUCIBLE`, or `NOT_ASSESSED`; do not imply current validity. A source ID plus timestamps may provide traceability but does not establish reproducibility. If no immutable revision, permitted snapshot, or equivalent reconstructable input is available, set reproducibility to `NOT_REPRODUCIBLE`. Never describe a historical result as reproducible merely because its source identifiers remain known. `UNTRACEABLE` lineage must not be presented as a fully traceable conclusion.

**When a source changes after an analysis:**
1. Preserve the historical analysis manifest as a record of what identity/revision (or weaker timestamp basis) was evaluated; do not silently rewrite provenance.
2. Mark the dependent result **potentially stale / reassessment required** when the change could affect its meaning. Do not call the prior result false solely because the source changed.
3. A serving-time eligibility/freshness check must prevent a result from being presented as a current conclusion while a material source change is unresolved.
4. Reassessment may be automatic or on-demand only when the relevant method and source contract explicitly support it. No universal automatic recomputation is assumed.
5. If the owning module cannot establish whether the changed source is materially equivalent, fail closed for current-use display and expose the limitation; historical display may remain only if permitted by HOS-009.

Do not invent revision identifiers, source snapshots, or change guarantees that the owning module does not provide.

## 6. Evidence relationship semantics

Evidence relationships describe how an eligible input was evaluated against a specific output statement within a particular Analysis Run. They are **claim-level assessment results**, not intrinsic properties of a source and not a reverse link that changes the identity of an input Evidence Reference.

**Claim-assessment contract (logical; not a physical schema):**
- The Analysis Run produces its Derived Statements and the associated claim-assessment results as outputs of the same bounded run.
- Each assessment identifies the Analysis Run, one specific output statement, one input Evidence Reference, the relationship, the applicable scope/time/context, and any method-defined rationale or limitation.
- The assessment is recorded only after the output statement exists as a run result. It is not used to define the input Evidence Reference or to make a pre-existing input point forward to a future output.
- An output statement may have zero, one, or many assessments; an input Evidence Reference may be assessed against multiple output statements in the same or different runs.
- A missing assessment means **not assessed**, not `DOES_NOT_ESTABLISH`. An excluded or unavailable input is recorded as an eligibility/exclusion outcome, not as a negative relationship.
- Assessments must preserve contradictions and qualifications independently; no implicit majority vote, aggregate score, or truth certification is created.
- If a run fails before producing its output, it must not leave apparently completed claim assessments. Partial execution state, if retained, must be explicitly marked incomplete and must not be presented as a completed analytical result.

This separation yields two distinct paths: **input lineage** (`Evidence Reference → Analysis Run`) and **claim assessment** (`Analysis Run output: [Derived Statement, Evidence Reference, Relationship]`). The latter is a run-produced association, not a new input edge and not a cycle.

| Relationship | Meaning | Does not mean |
|---|---|---|
| SUPPORTS | Source is relevant and consistent with the scoped statement | The statement is conclusively true |
| CONTRADICTS | Source conflicts with the scoped statement | The source is automatically more authoritative |
| QUALIFIES | Source limits, narrows, or adds conditions to the statement | The source invalidates every part of the statement |
| DOES_NOT_ESTABLISH | Source was considered but does not establish the statement | The source proves the opposite |
| CONTEXTUALIZES | Source supplies context needed to interpret other evidence | The source independently supports the claim |
Relationships are scoped to a particular statement, analysis, time period, and context. The same source may support one narrowly scoped claim and contradict another.

`DERIVED_FROM` is intentionally not an Evidence Relationship in this table. It belongs to provenance lineage: use **Output Derivation** (`Analysis Run → Derived Statement`) for a produced result, and **Derived Dependency** (`Derived Statement → later Analysis Run`) when a later run consumes an earlier result. Do not use `DERIVED_FROM` as a substitute for Input Evidence, or as a reverse edge from an input Evidence Reference to an output. If the term is retained in an implementation vocabulary for compatibility, it must be explicitly typed as provenance lineage and must preserve these direction and non-circularity rules.

### 6.1 Contradiction handling

- Preserve contradictory references in the analysis record.
- Do not silently select the majority source.
- Do not resolve conflicts solely by recency.
- Consider source type, directness, verification status, context, time, and independence.
- If the conflict cannot be resolved by an approved deterministic method, expose the conflict and lower the result's readiness or mark it unresolved.
- User correction may add context or identify an error, but does not automatically rewrite historical source records.

### 6.2 Absence and non-support

A source that does not mention a subject does not prove that the subject did not occur. A source that is unavailable or not permitted is not negative evidence.

The analysis must distinguish:
- no relevant source found;
- source exists but was not accessible;
- source was excluded by permission;
- source is incomplete;
- source was considered but does not establish the claim.

## 7. Evidence quality and interpretation confidence

These are separate dimensions and must never be collapsed into one unqualified score.

### 7.1 Evidence quality

Evidence quality describes the characteristics and limitations of the underlying sources and their relationship to the scoped statement.

Relevant dimensions may include:
- provenance clarity;
- source type and directness;
- verification status;
- completeness;
- temporal relevance;
- contextual fit;
- independence;
- contradiction or corroboration;
- known source limitations.

These dimensions are descriptive inputs to an approved method. HOS-004 does not define universal weights or a numeric aggregate.

### 7.2 Interpretation confidence

Interpretation confidence concerns how strongly a particular explanation is supported by the eligible evidence under a named method and its assumptions.

It is not:
- the quality of the source itself;
- a probability unless a calibrated probabilistic method justifies that meaning;
- an objective measure of a person's identity;
- a substitute for human review.

If confidence is expressed, the method must define what the expression means, how it is validated, and what uncertainty remains. Until then, use transparent qualitative states rather than invented percentages.

### 7.3 Required separation

A high-quality source may still support multiple competing interpretations. A low-quality source may be relevant but insufficient. More sources do not necessarily mean more independent evidence.

User-facing explanations must label source limitations separately from uncertainty in the interpretation.

## 8. Independence and duplicate evidence

The system must distinguish record count from independent evidence count.

### 8.1 Duplicate classes

Potential duplicate or dependent records include:
- exact copies of one record;
- repeated imports of the same external event;
- multiple summaries derived from one conversation;
- a summary and its original source;
- several analytics events emitted by one user action;
- multiple records generated by one automated process;
- records that refer to the same underlying occurrence.

These examples are not automatically equivalent; the method must establish the relationship.

### 8.2 Independence groups

An analysis may group references that share an underlying event, origin, or derivation path. A group should not be counted as multiple independent observations merely because it contains multiple records.

An independence group is a method-scoped assessment, not a fact inferred from different IDs or modules. If origin/derivation information is unavailable, record independence as **UNKNOWN**; do not create a synthetic group taxonomy or count unknown references as independent. A method that requires independent evidence must treat unknown independence as not satisfying that requirement.

Proposed logical metadata:
- source reference;
- underlying event/group reference when known;
- derivation parent(s);
- duplicate/dependency relation;
- independence assessment;
- assessment method and version;
- unresolved status where independence cannot be established.

### 8.3 Conservative rules

- Unknown independence is not independence.
- A copied or summarized record does not create a new independent observation.
- Different source modules do not guarantee independent origins.
- Separate dates do not automatically mean separate events.
- A system must not claim independence when it only knows that identifiers differ.
- If independence is material and cannot be established, the result must state the limitation or remain ineligible for the relevant pattern rule.

HOS-004 does not replace the existing Pattern Engine's specific thresholds. Any change to those rules requires separate specification and validation.

## 9. Time, freshness, and staleness

Evidence has multiple relevant times; they must not be conflated.

| Time dimension | Meaning |
|---|---|
| Source time | When the source record was created or changed |
| Event time | When the described occurrence happened |
| Observation period | The time interval represented by an observation |
| Analysis time | When the method evaluated the eligible evidence |
| Validity/review horizon | A method-defined period after which evidence may need reassessment |

Not every source provides all time dimensions. Missing timestamps remain unknown; they must not be fabricated from ingestion time.

### 9.1 Freshness is context-dependent

There is no universal freshness period for all Life evidence. A goal measurement, a skill declaration, a preference, and a past journey event have different temporal meanings.

Each analysis method that depends on freshness must define:
- which timestamp is authoritative for that source type;
- the relevant time window;
- the staleness rule;
- whether stale evidence is excluded, qualified, or shown only as historical context;
- how the user is informed.

### 9.2 Stale does not mean false

Stale evidence may remain historically accurate while no longer describing the current situation. Staleness affects present applicability, not necessarily historical truth.

### 9.3 Reassessment

A new analysis may be required when:
- a relevant source changes;
- the analysis window advances;
- the method version changes;
- a source becomes unavailable;
- a permission state changes;
- a material contradiction is added or discovered.

A timestamp such as `review_at` must not be described as a scheduled human review unless an actual review workflow exists.

## 10. Permission and eligibility interface

HOS-004 depends on the consent and governance rules specified in HOS-009. It does not define the final consent model.

Before an analysis uses a source reference, the processing path must establish that the source is:
- within the user's ownership/access boundary;
- available from its owning module;
- permitted for the stated purpose and data category;
- not subject to a withdrawal, deletion, restriction, or legal hold that blocks the use;
- eligible under the analysis method's source requirements.

### 10.1 Fail-closed behavior

If permission status cannot be established, treat the source as ineligible for that analysis. Do not assume consent from the existence of a record, a prior conversation, or an earlier successful analysis.

### 10.2 Minimize exposure

Resolve only the fields needed for the approved analysis. Avoid copying free text into evidence metadata, logs, analytical results, or audit records unless a separately approved requirement demonstrates necessity.

### 10.3 Withdrawal concurrency and response-boundary guarantee

The permission contract must define a precise **effective withdrawal point**: the instant at which the authoritative governance/source authority commits acceptance of the withdrawal. After that point, no protected response that depends on the withdrawn permission may newly cross the Server Egress Boundary.

A request-start check, a pre-serialization check, or a durable release authorization alone is insufficient. Each leaves a race window in which withdrawal may be accepted while protected bytes remain under application/server control.

**Definitions and ordering rule:**
- **Withdrawal Fence Point:** the durable, authoritative change that immediately denies new protected handoffs for the relevant user, purpose, and data scope. This is the security-effective point of withdrawal; it must not wait for reconciliation of an earlier ambiguous transport attempt.
- **Withdrawal Acceptance:** the authority's acknowledgement that the fence has been committed. Acceptance must be available even when an earlier egress outcome remains unresolved. The acknowledgement may state that audit reconciliation is pending; it must not imply that already handed-off bytes can be recalled.
- **Server Egress Boundary:** the final server-controlled handoff at which protected response bytes are accepted by the transport subsystem and leave application-controlled buffering. Serialization, release authorization, and application-controlled queue insertion are not egress.
- **Egress/Withdrawal Ordering Authority:** one logical authority that serializes the withdrawal fence and each final-handoff decision for the relevant permission scope. It must make the fence effective immediately and prevent any later handoff from using the revoked epoch. This is a logical responsibility, not a mandated service, database, lock, or infrastructure product.
- **Transport Acceptance Receipt:** an adapter-produced, verifiable outcome bound to one release attempt, indicating whether the transport subsystem accepted the protected bytes at the defined Server Egress Boundary. It must be unambiguous, non-reusable across attempts, and correlated to the permission scope, fencing epoch, and release reference. A local send-request or queue acknowledgement is not an acceptance receipt.
- **Egress Outcome Commit:** the durable recording of a verified transport outcome. It may be reconciled after withdrawal acceptance; it must not delay or reverse the already-effective withdrawal fence.
- **Unresolved Egress Outcome:** an attempt for which available evidence cannot yet establish whether transport acceptance occurred, or whether it occurred before or after the withdrawal fence. The system must preserve that uncertainty rather than invent an ordering.

**Required technology-neutral contract:**
1. The authority maintains a monotonically changing permission version / eligibility epoch (or equivalent fencing value) for the relevant user, purpose, and data scope.
2. An analysis/read obtains an eligibility decision bound to the current version and carries that decision as a fencing token through processing. This token is provisional; it does not grant a durable right to release the response.
3. The withdrawal fence and each final-handoff decision must be serialized by the same logical Egress/Withdrawal Ordering Authority, but they have different completion requirements:
   - **Withdrawal is never queued behind reconciliation.** The authority must durably advance the permission/fencing epoch and deny new protected handoffs as soon as withdrawal is accepted. It then acknowledges withdrawal, even if an earlier transport attempt remains ambiguous. The acknowledgement must distinguish effective withdrawal from any pending audit reconciliation.
   - If the withdrawal fence wins before transport acceptance, the token becomes stale, the response is cancelled/suppressed, and no protected bytes may cross the Server Egress Boundary.
   - If transport acceptance is verifiably ordered before the withdrawal fence, the event history must represent EGRESS_CROSSED as preceding WITHDRAWAL_ACCEPTED. If proof is obtained only after withdrawal was fenced, record the reconciliation when it becomes available without delaying or reversing the fence. The distinction between proven event order and durable reconciliation-commit order is an open architecture decision tracked by ADR-HOS-003. Bytes already handed to the transport subsystem cannot be recalled.
   - If a send attempt is in flight and its ordering relative to the fence cannot be proven, accept and enforce withdrawal immediately, mark that attempt EGRESS_OUTCOME_UNKNOWN, and prohibit all subsequent protected handoffs for the scope until safe recovery. Do not claim whether that ambiguous attempt preceded or followed withdrawal unless the adapter's verifiable ordering evidence establishes it.
   - A transport adapter that cannot enforce the final fence check or provide a safe handoff/cancellation contract is ineligible for protected release; do not hold the user's withdrawal hostage to adapter behavior.
4. **Release authorization is not egress.** A prior RELEASE_AUTHORIZED decision, token validation, send request, or queue insertion must never be treated as proof that bytes crossed the Server Egress Boundary. A response remaining in any application/server-controlled queue must remain cancellable. The authority must revalidate the fencing token at the final handoff operation, not merely when the queue is populated.
5. **Transport acceptance and audit ordering are one logical commit contract for a resolved handoff.** The ordering authority must retain serialization across final fencing validation, transport adapter acceptance/rejection, and committing the corresponding terminal outcome (EGRESS_CROSSED or RELEASE_SUPPRESSED) to the shared monotonic ordering record. Where a crash leaves the transport result ambiguous, the authority must still commit the withdrawal fence immediately; the unresolved attempt is separately represented as EGRESS_OUTCOME_UNKNOWN and reconciled later. The durable commit sequence is assigned as part of the serialized outcome commit, not later by an independent best-effort logger. It records commit chronology and must not be treated as proof of actual transport-boundary event order unless the adapter/authority evidence establishes that mapping. Where ordering proof is reconciled later, preserve a separate evidence-backed event-order relation; the exact representation remains open under ADR-HOS-003. Never fabricate a total order that the adapter cannot prove.
6. **Crash and ambiguous-outcome recovery:** if the process or adapter fails after a send attempt but before the outcome record is committed, the system must not guess whether bytes crossed. The adapter must provide a durable, queryable, idempotently correlatable acceptance receipt or an equivalent reconciliation contract. Recovery must resolve the original attempt under the same ordering authority. If withdrawal arrives first, the authority must immediately commit the withdrawal fence, deny future handoffs, and acknowledge withdrawal without waiting for that reconciliation. Mark the prior attempt EGRESS_OUTCOME_UNKNOWN and retain an explicit pending-reconciliation state. Do not emit EGRESS_CROSSED, do not silently treat the attempt as suppressed, and do not retry with a new release identity until reconciliation proves the original outcome. If reconciliation cannot establish the result, preserve the unknown outcome, keep protected handoffs blocked for that scope, and escalate under the recovery policy; never reopen permission or infer suppression merely to clear the queue. If the selected transport cannot provide this contract, protected release must fail closed, while withdrawal remains immediately effective.
7. Audit persistence must never hold the user's withdrawal fence hostage. If a terminal outcome cannot be durably committed at handoff, preserve the original release-attempt identity and available receipt/reconciliation state; if withdrawal is requested, commit and acknowledge the fence immediately and retain EGRESS_OUTCOME_UNKNOWN until evidence resolves it. The architecture must distinguish proof of actual transport-boundary order from the later durable commit of reconciliation; it must not use one append sequence to imply both unless that relationship is demonstrably valid. The exact representation is open under ADR-HOS-003. Do not claim a linearizable total order unless the adapter/authority protocol proves it through crash, timeout, retry, and concurrency without delaying withdrawal. A distributed transaction is not assumed.
8. EGRESS_CROSSED is recorded only when a verifiable transport-acceptance receipt proves that the protected bytes were accepted at the defined boundary. If handoff is rejected before acceptance, record the appropriate suppression/failure outcome. Wall-clock timestamps, local send callbacks without a defined acceptance contract, and queue acknowledgements alone do not establish ordering.
9. If the authority is unavailable, the token is stale, the scope cannot be resolved, the transport outcome is ambiguous, or the handoff/withdrawal ordering cannot be proven, fail closed for protected release: do not release the protected response as eligible. A withdrawal request must still enter the authoritative fail-closed revocation path; if that authority itself is unavailable, the product must report that withdrawal is not yet confirmed and must not represent it as accepted.

A monotonically increasing epoch is one possible fencing mechanism, not a mandated technology. A transaction, serialized authority, lock/lease with fencing, or equivalent may be selected later only if it proves the same ordering through actual transport acceptance and durable terminal-outcome ordering. HOS-004 does not select the database, concurrency primitive, audit store, or transport implementation.

**Minimum logical audit-ordering metadata:** Capture (i) purpose and scope reference; (ii) permission version / eligibility epoch or equivalent; (iii) event kind (RELEASE_AUTHORIZED, EGRESS_CROSSED, WITHDRAWAL_ACCEPTED, WITHDRAWAL_ACCEPTED_PENDING_RECONCILIATION, RELEASE_SUPPRESSED, or EGRESS_OUTCOME_UNKNOWN); (iv) terminal outcome and reconciliation state (`NOT_REQUIRED`, `PENDING`, `RESOLVED`, or `UNRESOLVABLE`); (v) durable commit sequence assigned by the Egress/Withdrawal Ordering Authority and, where independently provable, a separate boundary-event ordering proof/reference; (vi) opaque analysis-run and release-attempt references; and (vii) a transport-acceptance receipt reference or an explicit unresolved-outcome reference where applicable. The withdrawal-fence event and acknowledgement must be durably recorded immediately; a pending reconciliation marker is additional state, not a condition for acceptance. The commit sequence for a resolved EGRESS_CROSSED must be committed as part of the serialized terminal-outcome operation. That commit sequence does not by itself prove whether egress preceded or followed the withdrawal fence. If the adapter cannot prove the boundary-event order, preserve it as unresolved rather than fabricating a total sequence; if proof arrives later, retain both the actual-order evidence and the later reconciliation-commit chronology as distinct facts under the representation to be decided in ADR-HOS-003. A receipt must be verifiable and bound to the exact release attempt; it must not expose source content or direct personal identifiers. RELEASE_AUTHORIZED is diagnostic only and must not be interpreted as egress. Do not include source content, free-text reasons, or direct personal identifiers. This is a logical audit contract, not a prescribed table or column set; detailed audit policy and retention remain with HOS-009.

**Concurrency acceptance tests:**
(a) Pause a result read after its initial eligibility check; accept and commit withdrawal; resume the read. It must not obtain a valid final handoff or return the protected result as eligible.
(b) Authorize release and place the response in an application-controlled queue; accept withdrawal before transport handoff; the queued response must be cancelled/suppressed and no protected bytes may cross the boundary.
(c) Let the transport subsystem accept the bytes at the defined boundary first; then accept withdrawal. The verified event history must represent `EGRESS_CROSSED` before `WITHDRAWAL_ACCEPTED`; later network arrival does not reverse that order. If the receipt is reconciled after the withdrawal fence, the reconciliation commit is later but must preserve the proven event-order relation without delaying withdrawal.
(d) Hold an authorized response in a delayed server queue, accept withdrawal, then resume the queue. The final handoff must fail its fencing/ordering check.
(e) Repeatedly race withdrawal acceptance against final transport handoff. Where ordering is provable, record exactly one terminal outcome and no duplicate egress event. Where ordering cannot be proven, fence withdrawal immediately, retain EGRESS_OUTCOME_UNKNOWN, and do not fabricate a total order or ambiguous success.
(f) Simulate asynchronous transport buffering, failed handoff, cancellation failure, authority timeout, stale tokens, retries, concurrent requests, delayed invalidation events, and unavailable ordering authority. Any case that cannot prove the required ordering must fail closed.
(g) Verify that EGRESS_CROSSED is never recorded for bytes that were only serialized, authorized, or queued, and is recorded only after a verifiable transport-acceptance receipt for the exact release attempt.
(h) Force a crash after transport acceptance but before audit outcome commit. Recovery must resolve the same release attempt from a durable receipt. If withdrawal is requested while resolution is pending, its fence must commit immediately and be acknowledged; the prior attempt remains EGRESS_OUTCOME_UNKNOWN until evidence resolves it. Record EGRESS_CROSSED only if the receipt establishes the actual ordering; otherwise preserve unresolved ordering and emit no false egress/suppression event.
(i) Force a crash before transport acceptance and before outcome commit. Recovery must establish whether acceptance occurred before recording suppression. A concurrent withdrawal must still be fenced and acknowledged immediately; an unresolvable prior outcome remains unknown and blocks subsequent protected handoffs, not withdrawal acceptance.
(j) Deliver duplicate, delayed, reordered, or replayed adapter callbacks/receipts. Idempotent reconciliation must bind them to the original release attempt and must not create duplicate egress events or transfer a receipt to another attempt.
(k) Verify that a retry cannot use a new release identity while an earlier attempt has an unresolved transport outcome.
(l) Trigger withdrawal during EGRESS_OUTCOME_UNKNOWN. Verify immediate durable fencing, denial of all subsequent protected handoffs, and user acknowledgement that clearly states withdrawal is effective while prior-egress audit reconciliation remains pending.
(m) Verify that reconciliation timeout, adapter unavailability, or a missing receipt never delays withdrawal acceptance, never converts UNKNOWN into SUPPRESSED, and invokes the documented owner/escalation path.

### 10.4 Governance handoff

HOS-009 must define:
- consent scope and purpose;
- withdrawal semantics;
- deletion and retention policy;
- treatment of derived results;
- exceptions and legal constraints;
- audit requirements.

HOS-004 defines the technical dependency: the evidence pipeline must consume an authoritative eligibility decision and propagate invalidation signals without bypassing the owning module.

## 11. Deletion, withdrawal, and derived-result invalidation

A source deletion or permission withdrawal can make downstream evidence and results ineligible. The system must not preserve a conclusion by copying source content into a derived record.

### 11.1 Dependency graph

Derived results should retain logical dependency links to the evidence references and source references they require.

`Source Record → Source Reference → Evidence Reference → Analysis Run → Derived Statement`

For chained analysis, retain the additional dependency path:

`Derived Statement A → Analysis Run B → Derived Statement B`

This is a dependency model, not a mandatory physical graph database.

### 11.2 Invalidation behavior

When a source is deleted, withdrawn, restricted, or otherwise becomes ineligible:
1. The owning module emits or exposes an authoritative lifecycle/eligibility change.
2. Dependent evidence references are marked ineligible for new processing.
3. Dependent analysis results are identified through their lineage.
4. Results that cannot be safely supported without the source are invalidated or recomputed under the approved policy.
5. User-facing surfaces stop presenting invalid results as current eligible conclusions.
6. Audit records retain only the minimum permitted metadata and do not preserve deleted source content.

**Serving-time gate (required):** A read/display path must re-check authoritative permission and invalidation eligibility before returning a derived result. An asynchronous invalidation worker or event consumer is not sufficient on its own: if withdrawal has been accepted by the owning governance/source authority but downstream invalidation is pending, the result must fail closed and must not be served as eligible. If the authority cannot be reached or invalidation state is indeterminate, treat eligibility as unknown and deny current-use display.

**Deletion lineage and tombstone safeguards:** Any post-deletion dependency marker is a narrowly scoped technical control, not a shadow source record or a durable user identity profile. It may exist only if HOS-009 explicitly authorizes it and only to the extent needed to prevent orphaned derived results and propagate invalidation.

Required safeguards for the later HOS-009 decision:
- **Opaque identity:** use a non-reversible, purpose-scoped reference; do not retain the original source identifier in readable form if that would permit re-resolution or linkage.
- **Minimum fields:** retain only a random/opaque dependency token, the minimum dependency relation needed for invalidation, lifecycle state, and the minimum timestamps required to enforce the lifecycle. No source text, payload, free-text reason, direct personal identifier, or copied sensitive metadata.
- **Restricted access:** only the invalidation/retention control path may resolve or use the token; it must not be available to ordinary analytics, product search, model context, or user profiling.
- **Anti-reidentification:** do not use a globally reusable hash of a source identifier; avoid cross-purpose joins, stable public identifiers, or lookup tables that reconstruct deleted content. Keyed derivation, if considered, requires a separate security review and key-lifecycle policy.
- **Retention and purge:** define a finite purpose-bound retention period, deletion trigger, purge verification, backup/replica treatment, and exception handling in HOS-009. No indefinite retention by default.
- **Audit minimization:** audit only the minimum permitted lifecycle event and outcome; never log source content or a reversible identifier.

If these safeguards cannot be met, do not retain a tombstone; use another approved invalidation mechanism. HOS-004 does not authorize a permanent identity store or decide the retention period.

### 11.3 Partial dependency

If a result depends on several sources and one becomes ineligible, the system must not automatically assume the result remains valid.

The method must define whether:
- the result is invalidated entirely;
- the analysis is recomputed using remaining eligible sources;
- the result is retained with an explicit limitation;
- human review is required.

No universal fallback is assumed.

### 11.4 Withdrawal versus deletion

Withdrawal may block future processing without necessarily requiring the same storage action as deletion. The exact effects, timing, retention exceptions, and user communication are governed by HOS-009 and applicable policy.

## 12. Method and version traceability

Every derived result must identify the method that produced it.

Minimum logical metadata:
- method identifier/name;
- method version;
- analysis timestamp;
- source-reference manifest or equivalent dependency list;
- applicable time window and context;
- eligibility decision or status;
- result type;
- known limitations;
- recomputation/invalidation status;
- where release/withdrawal ordering is relevant, the minimum logical audit-ordering metadata defined in §10.3 (without source content or direct personal identifiers).

A model name alone is not a method specification. Where an AI model participates, record the relevant model/provider identifier and configuration version only to the extent permitted and operationally available. Do not claim reproducibility if model behavior, prompts, or provider configuration are not reproducible.

A method version change may alter results even when sources remain unchanged. The system must be able to distinguish a source-driven change from a method-driven change. Record the trigger category for reassessment (for example, source revision/change, permission/lifecycle change, time-window advancement, or method-version change) so the reason for a new result is auditable.

Each run must record the three independent dimensions defined in §5.3: traceability status, reproducibility status, and historical display eligibility. Do not compress them into one mutually exclusive `historical fidelity status`. `REPRODUCIBLE` is permitted only when the exact input state (including source revisions or approved immutable snapshots), method/version, relevant configuration, and execution dependencies can be reconstructed to the level promised by the method. If any required source revision or input snapshot is missing, set reproducibility to `NOT_REPRODUCIBLE`; traceability may remain `TRACEABLE` or `PARTIAL`, and historical display eligibility must be evaluated separately under HOS-009. Never infer reproducibility from a manifest of mutable source IDs.

## 13. Existing TEC Life implementation relationship

The following is a logical relationship to known Life capabilities, not a claim that a complete provenance subsystem already exists.

| Existing capability | Evidence architecture treatment |
|---|---|
| LifeGoal / progress / measurement | Preserve owning records; reference relevant dated records |
| LifeJourneyEntry / step records | Distinguish source event, user reflection, and derived observation |
| LifeMemoryAnswerRow | Apply current consent and source lifecycle checks before use |
| LifeConversation | Conversation is a source context; not every statement inside it is verified evidence |
| LifePreference | Preserve as a user preference record; do not infer a permanent value automatically |
| LifeConsent | Integrate with authoritative permission evaluation; revalidate current behavior before implementation |
| LifeAuditLog | Operational audit is not a substitute for claim-level provenance |
| Observation contract | Existing application-level structure is a starting point, not proof of full lineage or invalidation |
| Pattern Engine | Existing rules need independence/provenance alignment before broader claims |
| Friction Engine | Rule outputs should retain the source and time basis relevant to each result |
| عدسة | User-facing reflection should expose supporting records and limitations without copying source content |

The existence of these records or modules does not prove that source revisioning, dependency tracking, deletion propagation, or end-to-end provenance is implemented.

### 13.1 Claim-level implementation source register

This register separates source-inspected facts from architectural proposals. A path or prior inspection note is not a current verification unless the exact revision and inspection date are recorded. SHAs below are retained only where they were captured in the audit evidence; because the inspection dates were not captured, these rows are historical inspection evidence rather than current Code Verified claims. Missing values are explicitly unverified, not inferred.

| Claim area | Source artifact | Exact revision captured | Verification state for this document | Boundary / limitation |
|---|---|---|---|---|
| Observation contract | `src/lib/life/observation.ts` in `Yasira82/Tec-Life` | `a47c54a66bde46e76ab7f3e5f72533f7b44bcee8` | Historical Code Inspection — exact SHA captured; inspection date not recorded | Application-layer contract; not a DB table or proof of full provenance. Re-fetch required before implementation decisions. |
| Pattern Engine | `src/lib/life/patterns.ts` in `Yasira82/Tec-Life` | Exact SHA not captured in this audit record | Not Verified at exact-revision level | Prior inspection notes describe gates and behavior; no current source SHA is asserted here. Re-fetch required. |
| Friction Engine | `src/lib/life/friction.ts` in `Yasira82/Tec-Life` | `96f3a9c3338d7173e3f72f076b1c4e1dc2cf7b83` | Historical Code Inspection — exact SHA captured; inspection date not recorded | Prior inspection found five rules and a stale comment; this does not prove deployment/runtime behavior. Re-fetch required. |
| عدسة / Mirror | `src/lib/life/mirror.ts` in `Yasira82/Tec-Life` | `df18be66444607616868fd988784ada8a94282da` | Historical Code Inspection — exact SHA captured; inspection date not recorded | Prior inspection covered period/evidence gates and source limits; production route/runtime not verified. Re-fetch required. |
| LifeConsent authority | Owning Life consent model/service source in `Yasira82/Tec-Life` | Exact file path and SHA not captured | Not Verified | The architectural dependency on authoritative permission is Proposed; no claim about exact current enforcement is made. Re-fetch source before implementation. |
| Life source records and audit | Life Prisma models and owning module services | Exact per-file SHAs not captured here | Not Verified at claim-level revision | Inventory in HOS-002 is a documentation inventory, not proof of deployed schema or behavior. |

**Verification rule:** Before any implementation decision relies on a code fact, re-fetch the exact file from the intended base/head, record its SHA and inspection date, and update this register. A prior SHA is evidence of a previously inspected revision, not proof that the same revision remains on the PR branch or is deployed. No Current State — Code Verified or Runtime Verified claim is made by this register in the absence of dated reinspection.

## 14. User-facing explanation requirements

Whenever Human OS presents a derived statement, the user should be able to understand, at an appropriate level:
- that the statement is derived rather than a direct declaration;
- which records and period informed it;
- whether sources support, qualify, or contradict it;
- what is unknown or missing;
- whether evidence is stale or incomplete;
- the method/version category where relevant;
- how to correct the source or reject the interpretation;
- whether the result is unavailable because permission or evidence was insufficient.

The interface must not overwhelm users with internal identifiers. It should provide a concise explanation with a path to inspect the underlying records where the user has permission.

Do not present unsupported numerical confidence, deterministic personality labels, or causal conclusions.

## 15. Failure modes and required handling

| Failure | Required handling |
|---|---|
| Source cannot be resolved | Mark unavailable; do not infer its content |
| Permission cannot be verified | Exclude from analysis |
| Source is deleted or withdrawn | Invalidate dependent eligibility and propagate |
| Duplicate origin suspected | Do not count as independent until assessed |
| Independence unknown | Preserve uncertainty; apply conservative method rule |
| Sources conflict | Preserve conflict and expose unresolved status |
| Timestamp missing | Keep unknown; do not substitute ingestion time silently |
| Evidence stale | Apply method-specific rule; do not call it false |
| Method version missing | Do not claim fully traceable analytical result |
| Dependency lineage incomplete | Do not claim complete provenance |
| Derived result cannot be recomputed | Invalidate or qualify under an explicit approved policy |

## 16. Validation requirements

Before implementation approval, the design must be testable against at least these scenarios:

1. A user declaration is never relabeled as external verification.
2. Multiple copies of one underlying event do not satisfy an independence requirement.
3. A summary and its source are not double-counted.
4. Supporting and contradicting records remain separately visible.
5. A missing record does not become negative evidence.
6. Stale evidence is distinguished from false evidence.
7. Missing event time is not replaced with an invented event time.
8. A source outside the permitted purpose is excluded.
9. Permission uncertainty fails closed.
10. Source deletion invalidates dependent eligibility.
11. Withdrawal blocks future processing according to HOS-009 policy.
12. A partial dependency loss triggers the method-defined outcome.
13. A method version change is distinguishable from a source change.
14. Every displayed derived statement has traceable provenance.
15. A result with incomplete lineage is not labeled fully verified.
16. User correction and rejection do not silently rewrite original source records.
17. No derived result is promoted to a Human Decision without explicit user choice.
18. If withdrawal is accepted while invalidation processing is delayed, a concurrent result read fails closed and does not return the result as eligible.
19. A material source revision/change marks dependent current-use results for reassessment; the previous analysis manifest remains historically traceable.
20. A source deletion leaves no copied source content in derived records; any permitted tombstone is opaque and governed by HOS-009.
21. Claim-level assessments identify a specific Analysis Run output and input Evidence Reference without making the input reference point to a future output or creating circular lineage.
22. A missing claim assessment remains not assessed; excluded/unavailable evidence is not mislabeled as `DOES_NOT_ESTABLISH`.
23. A release authorization or queued response is not treated as egress; withdrawal accepted before final transport handoff suppresses the response, and egress is audited only after verifiable transport acceptance under the shared ordering authority.
24. A crash or timeout between transport acceptance and terminal audit commit is reconciled against a durable receipt for the same release attempt. If withdrawal is requested while resolution is pending, the withdrawal fence must commit and be acknowledged immediately; the prior attempt remains EGRESS_OUTCOME_UNKNOWN until evidence establishes the outcome and any provable ordering. No withdrawal may be delayed to wait for egress reconciliation, and no total order may be fabricated.
25. An ambiguous transport outcome remains EGRESS_OUTCOME_UNKNOWN and fails closed; retries cannot create a new release identity until the prior attempt is reconciled, and duplicate/replayed receipts cannot create duplicate egress events.

These are acceptance scenarios for a later test specification, not evidence that tests currently exist or pass.

## 17. Open decisions

| ID | Decision | Why unresolved | Owner document |
|---|---|---|---|
| E-01 | Canonical source revision strategy | Existing source modules may not expose immutable revisions | HOS-010 / implementation design |
| E-02 | Exact independence taxonomy | Depends on source types and analytical methods | HOS-006 / method specifications |
| E-03 | Freshness windows per source type | Domain-specific and use-case-dependent | HOS-006 / method specifications |
| E-04 | Whether any evidence-quality rubric is needed | No validated universal weighting exists | HOS-004 method-specific specification; material architecture decision recorded in HOS-011 |
| E-05 | Confidence representation and calibration | Requires empirical validation | HOS-004 method-specific specification and calibration criteria; HOS-012 verification-evidence gate |
| E-06 | Event/eligibility notification contract | Depends on source ownership and service boundaries | HOS-010 |
| E-07 | Derived-result retention and deletion details | Policy and legal requirements are not settled here | HOS-009 |
| E-08 | Partial dependency loss behavior per method | Different methods have different assumptions | HOS-006 |
| E-09 | User-facing provenance disclosure depth | Requires usability validation | HOS-008 |
| E-10 | Audit metadata and retention | Must be consistent with privacy governance | HOS-009 |
| E-11 | How to represent proven transport-boundary event order separately from durable audit-commit order when a receipt is reconciled after withdrawal fencing | Immediate withdrawal cannot wait for reconciliation; a single append sequence may conflate event order and commit order | HOS-010/HOS-009; material decision in HOS-011 ADR-HOS-003 |

## 18. Dependencies and next documents

| Document | Dependency / handoff |
|---|---|
| HOS-002 — System Inventory & UX Architecture | Current capability inventory and known gaps |
| HOS-003 — Domain Model & Ontology | Canonical semantic types and unresolved ontology decisions |
| HOS-005 — Human Development Model & Lifecycle | Uses provenance-backed observations, interpretations, proposals, review, and decisions |
| HOS-006 — Human OS Engines Architecture | Defines how engines consume eligible evidence and preserve lineage |
| HOS-008 — UX/UI Detailed Architecture | Presents provenance, uncertainty, contradiction, and correction clearly |
| HOS-009 — Privacy, Consent & Governance | Owns permission, withdrawal, deletion, retention, and derived-data policy |
| HOS-010 — System Integration & API Contracts | Defines source resolution, eligibility, lifecycle events, and dependency interfaces |
| HOS-011 — Architecture Decision Records | Records material evidence/provenance architecture decisions; HOS-004 owns evidence acceptance criteria and method-specific verification, while HOS-012 governs change/release evidence gates |

## 19. Approval and authorization boundary

**Document:** HOS-004  
**Version:** 0.6  
**Status:** DRAFT — ARCHITECTURAL SPECIFICATION  
**Governance State:** Pending Explicit Owner Approval  
**Implementation Authorization:** None

Approval checklist:
- [ ] Provenance and source-reference principles accepted.
- [ ] Evidence relationship semantics accepted.
- [ ] Evidence quality separated from interpretation confidence.
- [ ] Independence and duplicate-handling principles accepted.
- [ ] Freshness and staleness semantics accepted.
- [ ] Permission and invalidation dependencies accepted.
- [ ] Claim-level evidence assessments are distinct from input lineage and are non-circular.
- [ ] Withdrawal/response-boundary ordering extends through actual transport handoff; release authorization is not treated as egress.
- [ ] Transport acceptance, durable terminal-outcome ordering, crash recovery, and ambiguous-outcome handling are one verifiable contract; unresolved outcomes fail closed.
- [ ] Input evidence and output derivation lineage are non-circular.
- [ ] Traceability, reproducibility, and historical display are distinguished.
- [ ] Claim-level source register and verification boundaries accepted.
- [ ] Tombstone safeguards and HOS-009 governance handoff accepted.
- [ ] Method/version traceability requirements accepted.
- [ ] Open decisions assigned to later specifications.
- [ ] No physical schema or implementation is implied.

**Authorization boundary:** This document proposes a logical Evidence & Provenance architecture only. It does not authorize schema changes, migrations, APIs, services, AI behavior changes, frontend implementation, production deployment, or changes to TECO.
