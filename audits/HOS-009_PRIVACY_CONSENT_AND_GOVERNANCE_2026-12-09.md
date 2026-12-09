# TEC Life — Privacy, Consent & Governance

> **Document ID:** HOS-009  
> **Version:** 0.2  
> **Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
> **Governance State:** Pending Explicit Owner Approval  
> **Date:** 2026-12-09  
> **Implementation Authorization:** None

## 1. Purpose

HOS-009 defines the proposed privacy, permission, consent, withdrawal, deletion, derived-data, audit, retention, and operator-governance policy for TEC Life Human OS.

It establishes policy boundaries for the lifecycle and evidence architecture. It does not claim that every control is implemented, configured, deployed, or legally compliant. It does not replace the platform-wide C-17 policy or authorize changes to Identity, Life, storage, analytics, or other services.

## 2. Scope and boundaries

### In scope

- Data minimization and classification requirements for Human OS processing.
- Purpose limitation and permission evaluation.
- Consent grant, change, withdrawal, and enforcement semantics.
- Source deletion, derived-data invalidation, correction, and retention governance.
- Audit minimization, access, review, and retention requirements.
- Operator authority, escalation, and separation of duties.
- Third-party processor and AI-provider disclosure requirements.
- User-facing privacy and consent statements that must match verified behavior.

### Out of scope

- Cryptographic, authentication, transport, and infrastructure security implementation.
- Final legal interpretation or jurisdiction-specific retention periods.
- Database schema, API routes, service topology, or deployment design.
- Detailed UX copy and screen layouts; HOS-008 owns the UX specification.
- Adapter-level transport implementation; HOS-010 owns interface contracts and HOS-004 defines the evidence/egress reliability model.
- A claim that existing consent, deletion, or audit paths are complete or production-verified.

## 3. Source basis and authority hierarchy

| Source | Role | Treatment |
|---|---|---|
| C-00 Platform Constitution | Highest platform-level authority | Must be followed; conflicts are escalated, not locally overridden |
| C-17 Data Privacy, Retention & Compliance Spec | Platform-wide classification, retention, rights, consent, and cross-service policy | Existing governing source; Human OS requirements must align and identify unresolved ownership |
| C-47 / C-68 / C-69 and related governance references | Platform constraints for actor context, identity ownership, and API contracts | Apply where current and authoritative; exact references must be rechecked before implementation |
| HOS-002 v0.5 | Life capability inventory and privacy/consent UX requirements | Working draft; pending owner approval |
| HOS-003 v0.2 | Canonical concepts and ontology invariants | Working draft; pending owner approval |
| HOS-004 v0.5 | Evidence lineage, eligibility, withdrawal fence, and invalidation behavior | Working draft; pending owner approval |
| LIFE_PRIVACY_TIERS_DECISION_2026-10-23 | Historical Life AI privacy/provider proposal | Historical decision draft; provider/account facts require current verification |
| ACCOUNT_ERASURE_PLAN_2026-10-17 | Historical cross-service erasure plan and observed implementation notes | Historical plan; not proof of current deployed erasure behavior |

**Authority rule:** HOS-009 may define stricter Human OS processing limits where compatible with platform policy. It may not silently weaken C-17 or another higher-authority rule. Any apparent conflict between C-17's Identity-domain consent ownership and Life's existing `LifeConsent` capability must be resolved by the authorized platform owner before implementation. HOS-009 does not assume that either model is currently the sole effective runtime authority.

## 4. Governing privacy principles

1. **Purpose limitation:** each processing operation must have a specific, documented purpose.
2. **Data minimization:** collect and process only information needed for that purpose.
3. **Least privilege:** access is limited to the minimum data and operations needed by the authorized actor.
4. **No consent by inference:** a goal, intention, prior use, silence, or review action is not consent.
5. **Permission is evaluated at use time:** historical consent does not prove current eligibility.
6. **Source authority is preserved:** derived records reference sources; they do not become replacement copies of source content.
7. **Withdrawal is effective, not ceremonial:** the authoritative fence blocks new protected processing/handoffs immediately.
8. **Deletion and withdrawal are distinct:** withdrawal governs future permitted use; deletion governs data disposition under applicable policy.
9. **Audit is minimized:** audit records evidence authorized control operations without becoming a secondary content store.
10. **Unknown fails closed:** an unknown permission or eligibility state is not treated as approval.
11. **User-facing claims are evidence-bound:** public statements must match current account settings, provider terms, and deployed behavior.
12. **Governance is explicit:** every exception has a named authority, scope, rationale, expiry, and review path.

## 5. Data and processing inventory requirements

Every Human OS processing purpose must maintain a data-use record with at least:

| Field | Required meaning |
|---|---|
| Purpose ID and description | Specific user-facing or operational purpose |
| Data categories | Inputs and derived data involved |
| Source owner | Domain/service authoritative for the source |
| Processing operation | Read, normalize, analyze, derive, display, export, retain, delete, or transmit |
| Permission basis | Required permission, contractual/platform basis, or documented reason permission is not required |
| Recipient/processor | Internal component or external processor receiving data |
| Destination and region | Known processing/storage location where applicable |
| Retention class | Approved schedule and trigger; unknown periods remain open |
| Derived outputs | Output types and source dependencies |
| Access roles | Authorized actors and minimum privileges |
| Audit requirement | Minimum control event and evidence needed |
| User control | Grant, change, withdrawal, correction, export, or deletion path |
| Verification state | Proposed, source-inspected, configured, runtime-verified, or end-to-end verified |

No Human OS field or processing path may be treated as exempt merely because it is currently stored in an existing Life table or passed through an existing service.

## 6. Data classification and minimization

C-17 defines platform-wide data classes and requires unclassified fields to fail closed under its stated rule. Human OS must use the current approved C-17 classification rather than invent a competing class system.

Human OS-specific requirements:

- Classify both source data and derived data; a derived summary can remain sensitive even when it omits raw text.
- Classify data by actual content and context, not only by table name or API route.
- Do not place sensitive source content, personal identifiers, secrets, or credentials in application logs, traces, analytics, error messages, or provider metadata.
- Prefer opaque references and purpose-scoped identifiers where cross-component correlation is required.
- Do not collect context dimensions "just in case". Every additional context field needs a defined purpose and retention basis.
- Do not introduce a generalized HumanProfile or persistent identity/trait store without a demonstrated need and a separate privacy assessment.
- Do not treat analytics aggregates as automatically anonymous; re-identification risk must be assessed.
- Minimize AI prompts and provider payloads to the smallest eligible content necessary for the specific request.

A field without an approved classification is not eligible for new Human OS processing until classified.

## 7. Purpose and permission model

### 7.1 Purpose-bound permission

A permission decision must be scoped to the processing purpose and relevant data category. A broad "AI consent" or "Human OS consent" must not silently authorize unrelated processing purposes.

For each permission-controlled purpose, the specification must define:

- the data categories covered;
- the operation(s) permitted;
- the processing component and recipient class;
- whether external processors are involved;
- the retention and derived-output implications;
- whether the permission is optional or required for a requested feature;
- how to grant, inspect, change, and withdraw it;
- the effective point of a change or withdrawal.

### 7.2 No inferred authorization

The following do not grant permission:

- creating a goal or intention;
- sharing information for one conversation;
- accepting an interpretation;
- viewing a proposal or result;
- using a different feature;
- a prior consent for a different purpose;
- a system-generated recommendation;
- silence, inactivity, or failure to find a consent record.

Absence of a required permission is denial. An ambiguous, unavailable, or unverifiable permission state is also denial for the protected processing path.

### 7.3 Permission authority

C-17 identifies the Identity domain as the consent-state owner and references single write authority. HOS-002 also inventories LifeConsent as an existing Life capability. The authoritative relationship between these capabilities is unresolved in the inspected documentation.

Before implementation, the owner must decide and document:

- the authoritative write owner for each permission category;
- whether LifeConsent is a product-level projection, a domain-owned permission, or a separate authority;
- how permission state is read consistently by Life and downstream processors;
- how revocation propagates across services;
- how service outages or stale replicas affect eligibility;
- how conflicting permission records are resolved.

Until that authority is explicit, no new protected processing may rely on a guessed source of consent truth.

## 8. Grant, change, and withdrawal lifecycle

### 8.1 Grant

A grant must be attributable to an explicit user action and recorded with sufficient metadata to identify:

- subject/account boundary;
- purpose and data scope;
- consent text/version shown;
- recipient/processor category where relevant;
- action and effective time;
- authority that accepted the grant;
- expiry or re-consent trigger where applicable.

Do not store more content than required to prove the permission decision. The record must not be repurposed as general behavioral history.

### 8.2 Change

A permission change applies prospectively from its authoritative effective point. Any processing already completed must be handled according to the applicable policy; the system must not misrepresent the change as retroactively recalling previously transmitted data.

A change to a material purpose, data category, processor, retention condition, or user consequence may require a new grant rather than silently modifying the old grant.

### 8.3 Withdrawal — immediate fence

Withdrawal must be directly available wherever a permission is user-withdrawable. It must not require the user to wait for an audit reconciliation process.

Required semantics:

1. The authoritative permission/egress authority durably commits the withdrawal fence and advances the relevant permission version/fencing epoch or equivalent.
2. New protected processing and final handoffs using the revoked permission are denied after the fence.
3. The system acknowledges withdrawal only after the authoritative fence is committed.
4. A prior in-flight attempt whose transport outcome is ambiguous remains `EGRESS_OUTCOME_UNKNOWN`; it does not delay withdrawal acceptance.
5. The acknowledgement may disclose that reconciliation of a prior attempt remains pending.
6. The system must not claim that bytes already handed to transport can be recalled.
7. If the permission authority is unavailable and no authoritative fence can be committed, the system must not falsely acknowledge effective withdrawal; protected processing remains fail-closed and an escalation path is required.

HOS-004 defines the technology-neutral ordering and receipt requirements. HOS-010 must define the interface and adapter contract. HOS-009 owns the policy and user-right consequences.

### 8.4 In-flight processing

HOS-009 distinguishes at least these cases:

- **Not yet released:** cancel or suppress the processing/result where possible after the fence.
- **Processing in progress, no final handoff:** prevent any new protected handoff after the fence; discard or invalidate results as required by policy.
- **Verifiably handed off before withdrawal:** record the known prior egress; do not claim recall.
- **Outcome ambiguous:** accept withdrawal immediately, preserve `EGRESS_OUTCOME_UNKNOWN`, block subsequent protected handoffs, and reconcile the original attempt under HOS-004/HOS-010.
- **Authority or adapter unavailable:** fail closed for new protected release; do not make unsupported claims about the prior outcome.

A pending reconciliation state is not a pending withdrawal state. The user's withdrawal is effective once the authoritative fence is committed.

## 9. Source deletion and derived-data governance

### 9.1 Separate decisions

Withdrawal and deletion are different controls:

- Withdrawal blocks future processing for the applicable purpose/scope after the authoritative fence.
- Deletion governs removal or anonymization of stored source and dependent data under the approved retention, legal, financial, and operational policy.

Neither control should be described as automatically performing the other unless the approved policy and verified implementation establish that behavior.

### 9.2 Derived-data dependency

Derived results must retain the minimum logical dependency references needed to determine whether they remain eligible. They must not copy source text or sensitive source payload merely to preserve a derived conclusion.

When a source is deleted, withdrawn, restricted, or otherwise ineligible:

1. The authoritative source/governance owner exposes a lifecycle or eligibility change.
2. Dependent Evidence References become ineligible for new protected processing.
3. Dependent Analysis Runs and Derived Statements are identified through their lineage.
4. Results that cannot be supported without the source are invalidated, recomputed, or qualified only under an explicitly approved method/policy.
5. Serving/display paths re-check authoritative permission and invalidation state before returning a result as currently eligible.
6. If authority or eligibility is unavailable or indeterminate, current-use serving fails closed.
7. Audit records retain only the minimum metadata permitted by the approved retention policy.

HOS-004 defines the operational lineage and invalidation requirements. HOS-009 decides the policy for retention, deletion, permitted exceptions, and any post-deletion dependency marker.

### 9.3 Tombstones and residual metadata

A tombstone is not automatically permitted. Any post-deletion marker requires explicit approval and a narrow purpose.

If a tombstone is approved, its specification must define:

- purpose and necessity;
- opaque, purpose-scoped identity;
- minimum fields and prohibited content;
- access restriction to the invalidation/retention control path;
- anti-reidentification safeguards;
- finite retention period and purge trigger;
- backup/replica treatment;
- purge verification and exception handling;
- audit evidence without source content.

Do not retain source text, direct identifiers, reversible identifiers, free-text deletion reasons, or copied sensitive metadata in a tombstone. If the safeguards cannot be met, do not retain a tombstone; select another approved invalidation mechanism.

### 9.4 Partial dependencies

Where a derived result depends on multiple sources and one becomes ineligible, no universal fallback is assumed. The owning method must specify whether the result is invalidated, recomputed, qualified, or sent for human review. The choice must be consistent with HOS-004 lineage and HOS-006 method ownership.

## 10. Retention, export, and erasure

C-17 contains platform-wide retention and data-subject-right requirements, including preservation of immutable financial records and anonymization of identity links where applicable. HOS-009 does not replace those platform rules.

For each Human OS data category, the owner must specify:

- retention purpose and legal/governance basis;
- retention trigger and finite duration where applicable;
- deletion/anonymization action;
- treatment of derived records and dependency markers;
- backup, replica, log, cache, and provider treatment;
- exceptions and their approving authority;
- purge verification evidence;
- user-facing explanation and support path.

No indefinite retention by default. Where no approved period or basis exists, mark the item unresolved and do not invent a duration.

Export and access paths must:
- authenticate and authorize the subject or authorized representative;
- include only data within the approved subject and purpose scope;
- distinguish source records from derived outputs and audit metadata;
- avoid exposing another person's data or internal secrets;
- record the sensitive operation using the minimum audit metadata.

Erasure requests must follow C-17 and the approved cross-service erasure contract. The historical ACCOUNT_ERASURE_PLAN is not proof of current end-to-end behavior. Before any public promise, reverify every owning service, storage object, derived record, and exception at the exact current revision and deployed configuration.

## 11. Audit and governance records

### 11.1 Audit purpose

Audit records exist to demonstrate that a governed operation occurred under an authorized actor, scope, and outcome. They are not a second copy of source content or a general-purpose user profile.

Minimum audit metadata should be purpose-bound and may include:

- opaque subject/reference;
- operation and purpose category;
- actor/authority class;
- decision/outcome;
- event time and correlation reference;
- policy/version reference;
- minimal evidence needed to verify the control.

Do not log source text, prompt content, sensitive payloads, credentials, raw identifiers, or unnecessary derived conclusions.

### 11.2 Audit access and retention

- Restrict audit access by role and purpose.
- Separate routine product analytics from privacy/security audit.
- Log and review privileged access to audit data.
- Define retention and purge schedules in alignment with C-17 and applicable law.
- Preserve integrity and correction history without retaining deleted source content.
- Do not assume that an existing LifeAuditLog proves complete coverage or correct retention.

### 11.3 Governance decisions and exceptions

Every exception must record:

- exact data category, purpose, and system boundary;
- reason and evidence;
- approving authority and reviewer;
- compensating control;
- effective date and expiry;
- monitoring and review date;
- revocation/reopening trigger.

An exception may narrow a permitted scope or require stronger controls. It must not silently broaden data use, access, retention, recipients, or accepted risk.

## 12. Third-party processors and AI-provider use

A processor may receive data only for a documented purpose and within an approved data/permission scope.

Before a provider is enabled for a Human OS processing path, the owner must verify and record:

- provider legal entity and service/product;
- applicable contract/DPA and governing terms;
- whether inputs/outputs are used for model training or product improvement;
- retention behavior and account-specific zero-data-retention settings;
- logging, abuse-monitoring, and legal exception behavior;
- processing region and subprocessors where known;
- endpoint-specific differences (text, audio, image, embeddings, files);
- age/eligibility restrictions relevant to the product's intended user population;
- deletion/withdrawal handling and evidence available to TEC;
- cost/availability constraints that could change routing or fallback behavior.

An opt-out of training is not equivalent to zero retention. A public provider statement is not proof that the TEC account has a specific setting enabled. An account setting for one endpoint is not proof that it applies to all modalities or APIs.

Historical provider decisions in LIFE_PRIVACY_TIERS_DECISION_2026-10-23 must be rechecked against current provider terms and the actual account configuration before use. Do not reuse stale pricing, retention, ZDR, or training statements as current facts.

### 12.1 Routing safeguards

Where multiple providers or privacy tiers are approved:

- classify the complete request payload, including relevant conversation context and permitted memory, before provider selection;
- mixed or unclassifiable payloads take the more restrictive approved route or are not sent;
- provider choice is made by trusted application policy, not by the destination model;
- memory and derived context inherit the restrictions of their own source and purpose;
- a fallback provider must independently satisfy the same permission and data-use policy;
- logs and telemetry must not leak content that was excluded from the provider payload;
- provider outage must not cause silent downgrade to a less restrictive privacy tier.

The exact provider routing design belongs to a separate HOS-006/HOS-010 specification and must be verified against actual implementation.

## 13. Operator roles and escalation

HOS-009 requires a role/authority matrix before implementation. The following are proposed responsibility classes, not current account roles:

| Responsibility class | Allowed responsibility | Must not do |
|---|---|---|
| Data subject | Grant/change/withdraw permissions; request access, correction, export, or erasure; review own eligible records | Access another subject's records |
| Source owner | Maintain authoritative source and lifecycle state | Override consent policy for unrelated purposes |
| Permission authority | Commit permission grants/changes/withdrawal fences | Treat unavailable state as approval |
| Privacy/governance owner | Approve policy, retention basis, exceptions, and review | Approve an exception outside delegated authority |
| Service operator | Execute approved operational procedures and inspect minimum required metadata | Browse source content without a defined purpose |
| Security/audit reviewer | Review authorized control evidence and privileged operations | Use audit access for product profiling |
| Incident/recovery owner | Reconcile unresolved operational outcomes and escalate failures | Delay withdrawal acceptance while reconciling a prior egress attempt |

The named people/teams, escalation contacts, service-level targets, and on-call schedules remain open and must be assigned before production operations. HOS-010 defines integration/receipt contracts; HOS-009 owns the applicable policy acceptance criteria; HOS-012 governs verification and release evidence.

## 14. Failure and fail-closed behavior

| Condition | Required policy behavior |
|---|---|
| Required permission absent | Deny protected processing |
| Permission state unknown or stale | Deny protected processing; do not infer approval |
| Permission authority unavailable | Fail closed for new protected processing/handoffs |
| Withdrawal fence committed | Deny new protected processing/handoffs in scope |
| Prior egress outcome ambiguous | Withdrawal remains effective; preserve unknown and reconcile separately |
| Source deleted or restricted | Mark dependent references ineligible and apply invalidation policy |
| Invalidation state unavailable | Do not serve result as currently eligible |
| Processor terms/configuration unverified | Do not send protected data to that processor |
| Provider fallback is less restrictive | Do not silently fall back |
| Audit sink unavailable | Follow a separately approved operation-specific policy; do not claim an audit record exists if it does not |
| Retention period unknown | Do not invent a period; escalate to governance owner |
| Operator authority unclear | Deny privileged operation until authority is verified |

For each operation, HOS-010 must define technical failure semantics and HOS-009 must define policy acceptance criteria. HOS-012 governs the evidence required to verify those criteria before release. Fail-closed behavior must not create a false statement that a user right has been completed when the authoritative control has not been committed.

## 15. Unresolved decisions

| ID | Decision | Why unresolved | Required owner / handoff |
|---|---|---|---|
| PG-01 | Authoritative consent owner for Life-specific categories | C-17 names Identity ownership; HOS-002 inventories LifeConsent | Platform owner and Identity/Life domain owners |
| PG-02 | Permission category and purpose matrix for Human OS | Requires approved product purposes and data inventory | Product owner with privacy/governance reviewer |
| PG-03 | Which operations require explicit consent versus another documented basis | Must align with platform policy and applicable law | Governance/legal review |
| PG-04 | Retention periods for each Human OS source, derived output, audit event, and dependency marker | No complete Life-specific schedule is approved here | Governance and data owners |
| PG-05 | Whether any tombstone/dependency marker is necessary and permitted | HOS-004 gives safeguards but does not authorize retention | Privacy/security owner |
| PG-06 | Exact deletion/erasure scope across Life, AI, storage, analytics, backups, and providers | Historical erasure plan is not current end-to-end proof | Service owners and governance |
| PG-07 | Audit retention, access roles, and correction model | Must align with C-17 and operational requirements | Governance/security |
| PG-08 | Current processor/provider inventory and account-specific settings | Historical provider evidence may be stale | AI/service owner; verify terms and console configuration |
| PG-09 | Data residency and jurisdiction-specific requirements | Market and regulatory applicability not settled | Governance/legal |
| PG-10 | Named recovery owner and escalation targets for unresolved egress | HOS-004 requires operational ownership; not assigned here | Operations/security owner |
| PG-11 | User-facing acknowledgement and pending-reconciliation wording | Must match actual fence and reconciliation state | Product owner and HOS-008 |
| PG-12 | Audit-sink outage policy by operation class | Risk differs for withdrawal, access/export, routine analytics, and other operations | Governance/security and HOS-010 |

## 16. Risks and mitigations

| Risk | Consequence | Mitigation |
|---|---|---|
| Conflicting permission authorities | Inconsistent or unauthorized processing | Resolve PG-01 before implementation; one authoritative write contract per scope |
| Consent treated as a global switch | Purpose creep | Purpose-bound permission matrix |
| Withdrawal waits for audit reconciliation | User cannot stop future processing promptly | Immediate authoritative fence; reconciliation is independent |
| Derived output survives source deletion | Continued use of ineligible personal information | Lineage-based invalidation and serving-time eligibility checks |
| Tombstone becomes a shadow profile | Re-identification or indefinite retention | Opaque minimal metadata, restricted access, finite retention, purge verification |
| Audit stores source content | Secondary sensitive data store | Content-free audit metadata and access controls |
| Provider terms/settings assumed | Unsupported privacy promises | Reverify terms and account configuration before provider enablement |
| Less restrictive fallback | Privacy policy bypass during outage | Fail closed; fallback must meet same approved policy |
| Historical plan treated as runtime evidence | False compliance claims | Exact-revision and deployed-configuration verification |
| Operator authority undefined | Uncontrolled privileged access | Role/authority matrix and explicit escalation ownership |

## 17. Acceptance criteria for HOS-009

HOS-009 is ready for owner review only when:

- [ ] C-17 and higher-authority platform requirements are reconciled without silent weakening.
- [ ] Life-specific consent authority and its relationship to LifeConsent are explicitly decided.
- [ ] Each permission-controlled purpose has a data-category and operation scope.
- [ ] Absence, uncertainty, staleness, and authority outage fail closed for protected processing.
- [ ] Grant and material change are attributable and versioned.
- [ ] Withdrawal has an immediate authoritative fence and acknowledgement semantics.
- [ ] Prior ambiguous egress reconciliation cannot delay withdrawal.
- [ ] Withdrawal and deletion are distinct and their user-facing effects are explicit.
- [ ] Derived-data invalidation and serving-time eligibility checks align with HOS-004.
- [ ] Tombstones are not assumed; any permitted marker has strict purpose, minimization, access, and finite retention rules.
- [ ] Data classification, logging, audit, export, erasure, retention, and backup requirements are defined or explicitly assigned.
- [ ] Provider terms and account-specific retention/training settings are evidence-bound and current.
- [ ] Operator roles, exception authority, recovery ownership, and escalation are assigned.
- [ ] Every unresolved legal/policy question has an owner and blocks affected implementation where necessary.
- [ ] No implementation or compliance certification is implied.

## 18. Approval record

**Document:** HOS-009  
**Version:** 0.2  
**Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
**Governance State:** Pending Explicit Owner Approval  
**Implementation Authorization:** None

- [ ] Authority hierarchy and C-17 alignment accepted.
- [ ] Permission model and Life consent ownership resolved.
- [ ] Immediate withdrawal and pending reconciliation semantics accepted.
- [ ] Derived-data invalidation and deletion/retention boundaries accepted.
- [ ] Audit, processor, and operator-governance requirements accepted.
- [ ] Unresolved decisions and named owners assigned.
- [ ] HOS-005 through HOS-012 handoffs accepted.

**Authorization boundary:** Approval of HOS-009 accepts a privacy and governance policy baseline only. It does not authorize database/schema changes, API or service implementation, AI-provider routing changes, frontend implementation, deployment, or TECO changes. Any implementation requires separate technical specifications and explicit authorization.
