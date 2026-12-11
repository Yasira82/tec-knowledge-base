# TEC Life — Human OS Domain Model & Ontology

**Document ID:** HOS-003  
**Version:** 0.4  
**Date:** 2026-12-09  
**Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
**Governance State:** Pending Explicit Owner Approval  
**Implementation Authorization:** None  
**Scope:** TEC Life / Human OS

> This document proposes a domain model and information ontology for Human OS within TEC Life. It is a design artifact, not evidence of implementation or authorization to create database models, APIs, services, or user-facing features.

## 1. Purpose

HOS-002 established the system inventory, gap analysis, conceptual domains, operational layers, and UX architecture requirements. This document narrows the next architectural question: what concepts does Human OS need to represent, what does each concept mean, how are concepts related, and which historical concepts should be retained, transformed, or left unresolved?

The objective is a coherent semantic model that:
- reuses existing TEC Life records and capabilities where appropriate;
- distinguishes source information from derived understanding and user decisions;
- preserves provenance, time, context, uncertainty, and correction;
- avoids turning temporary events or interpretations into permanent descriptions of a person;
- reconciles historical Human DNA Graph material without adopting it wholesale; and
- remains independent of TECO Decision Core.

## 2. Scope and non-goals

### In scope
- Canonical semantic concepts and their definitions.
- Distinctions between declared information, observations, evidence references, patterns, interpretations, proposals, and decisions.
- Mapping to historical Human DNA Graph and Human Development Core Model concepts.
- Logical relationships, lifecycle constraints, unresolved ontology decisions, and acceptance criteria.
- Mapping principles for existing TEC Life records.

### Out of scope
- Prisma schema, database tables, migrations, indexes, or persistence design.
- API contracts, event schemas, service boundaries, or implementation tasks.
- A universal psychological, medical, moral, or personality model.
- A final scoring or confidence formula.
- Adoption of the historical closed relationship list or historical state machines without review.
- TECO implementation, shared storage, or runtime coupling.

## 3. Source basis and truth classification

This proposal is grounded in the following repository documents and the HOS-002 baseline:

| Source | Source status and use |
|---|---|
| `audits/HOS-002_HUMAN_OS_SYSTEM_INVENTORY_UX_ARCHITECTURE_2026-12-09.md` v0.5 | Current Human OS working baseline; draft and pending owner approval |
| `audits/LIFE_HUMAN_DEVELOPMENT_REPORTS_2026-10-17.md` | Historical owner design record; explicitly Future Vision / Draft / Assumed, not code |
| `audits/LIFE_MEMORY_AND_HUMAN_BUILDING_2026-10-23.md` | Historical record describing then-current and planned memory work; its dates and governance labels remain attached to its claims |
| `knowledge-base/C-02___CURRENT_STATE_.md` | Current-state navigation and status record; 8 December 2026 snapshot says Human OS vision and Problem State O1+O2 specification were merged, nothing built |

### Truth State
- **Current State:** only a capability explicitly described as present in inspected TEC Life source or a current-state record, with the date and verification limits retained.
- **Historical Design:** concepts and rules from the October 2026 Human Development reports. They are not automatically current or approved.
- **Proposed:** the canonical ontology and mappings recommended in this document.
- **Unresolved:** a question requiring owner or engineering decision.

### Governance and verification
- Governance State: Draft; pending explicit owner approval.
- Verification: Documentation Verified for the listed KB sources; implementation claims remain bounded by HOS-002's source register and verification limitations.
- No statement in this document upgrades a historical proposal to current implementation.
- GitHub merge, local checks, or document approval do not prove runtime behavior.

## 4. Modeling principles

1. **One concept, one semantic responsibility.** A concept must answer a distinct question and must not silently combine source, interpretation, and decision.
2. **Provenance is mandatory.** Every source-derived or derived statement must be traceable to its origin or explicitly marked unknown.
3. **Time and context are first-class dimensions.** A statement may be valid only for a particular period or context.
4. **Declared is not inferred.** A person's statement and a system-generated hypothesis must never share an indistinguishable status.
5. **Evidence quality is not claim confidence.** The quality or type of a source does not, by itself, establish the truth of a causal interpretation.
6. **Unknown is legitimate.** Missing, ambiguous, conflicting, stale, or insufficient information must not be converted into a positive conclusion.
7. **No automatic epistemic promotion.** Repetition, model output, or user acknowledgement does not automatically transform an interpretation into an objectively verified fact.
8. **No permanent trait from a temporary observation.** Observations remain bounded to their event, period, and context.
9. **Human authority is explicit.** A proposal is not a decision; a decision is recorded only after explicit user choice.
10. **Reuse before creation.** Existing TEC Life records are preferred over duplicate Human OS representations.
11. **No premature physical model.** Logical concepts and relationships do not imply database tables or service boundaries.
12. **No universal human model.** The ontology describes information and system reasoning boundaries, not a complete definition of a person.

## 5. Canonical conceptual model — proposed

The following concepts form the proposed semantic vocabulary. The labels are conceptual and do not prescribe physical entities.

### 5.1 Source Record

**Definition:** An original record or information source from which a statement or analytical result may be derived.

Examples include a user-kept journey summary, a recorded step outcome, a user-entered goal, or a permitted external record.

Rules:
- The source remains the authoritative origin for its own content.
- A derived result references its source; it must not copy source content merely to avoid source deletion or consent controls.
- Source type, owner, creation time, applicable context, and permission basis must be identifiable where relevant.
- A source record is not automatically verified merely because it is stored.

### 5.2 Declaration

**Definition:** Information explicitly stated or selected by the person.

A declaration may concern an event, intention, goal, reflection, preference, value, or reported outcome. It records what the person declared, not an independent proof that every interpretation of the declaration is objectively true.

Rules:
- Preserve the person's wording where product policy and consent permit.
- Distinguish a direct declaration from a normalized paraphrase.
- A declaration about an internal experience may be authoritative as a report of what the person says they experienced, without proving an external cause.
- A declaration can be corrected or withdrawn under the applicable data policy.

### 5.3 Event

**Definition:** A bounded occurrence or action situated in time and context.

An Event may be declared by the person or recorded by an application process. Its provenance must identify which.

Rules:
- Do not infer an event solely from a generalized pattern label.
- An event record must not be treated as a permanent person-level trait.
- Multiple records describing the same occurrence must not automatically count as independent events.
- Event immutability and correction strategy remain a persistence decision, not an ontology decision.

### 5.4 Context

**Definition:** The relevant circumstances that qualify how a source, event, observation, or interpretation should be understood.

Historical Human Development material names time, environment, resources, relationships, and constraints as context categories. These remain candidate dimensions, not a closed universal taxonomy.

Rules:
- Context must be relevant to the claim or analysis; do not collect it indiscriminately.
- Context may change over time.
- The same event or behavior may have different meanings under different contexts.
- Missing context must remain visible as a limitation.

### 5.5 Goal and Intention

**Goal:** A user-controlled desired outcome represented through the existing TEC Life Goals capability where applicable.

**Declared Intention:** A direction or intended action explicitly expressed by the person.

**Inferred Intention:** A possible interpretation generated from evidence. It is not a user declaration and must not be presented as one.

Rules:
- Reuse existing Life Goal records; do not create a parallel Human OS Goal concept without a demonstrated gap.
- Do not infer commitment, consent, or authorization from a goal or intention.
- An inferred intention remains a hypothesis and requires cautious presentation and user correction.

### 5.6 Evidence Reference

**Definition:** A traceable reference to one or more source records that support, contradict, qualify, or contextualize an observation or claim.

Evidence Reference is a logical relationship/recording responsibility, not a decision to create a generic Evidence table.

Rules:
- No floating evidence without an identifiable source.
- Preserve source identity, relevant time range, method of extraction, and applicable permission context.
- Evidence may support or contradict; contradictory evidence must not be silently discarded.
- Evidence reference validity depends on source availability and applicable deletion/withdrawal policy.
- Evidence quality and claim confidence are separate assessments.
- Evidence status must not be inferred from the display readiness of a UI component.

### 5.7 Observation

**Definition:** A bounded description produced from one or more source records using an identified method, over a defined period and context.

The existing `src/lib/life/observation.ts` contract is an application-layer observation contract, not proof of a persistent Observation database entity.

Rules:
- An observation must expose source references, period, method, and generation time where applicable.
- It must distinguish recorded facts from computed summaries.
- It must not exceed what its sources support.
- It may become stale and require recomputation.
- It is not a personality trait or a final explanation.

### 5.8 Pattern

**Definition:** A candidate recurring relationship or regularity supported by multiple sufficiently independent observations in a relevant context and period.

Rules:
- A single event cannot establish a pattern.
- Repeated references to one event are not independent support.
- Supporting and contradictory observations both matter.
- A pattern is scoped to context and time; it may weaken, change, or cease to be useful.
- A pattern description must avoid fixed identity labels.
- No universal threshold, confidence formula, or lifecycle state machine is adopted by this document.
- Existing Pattern Engine rules are narrow implementation rules and must not be generalized into a universal Human OS evidence threshold.

### 5.9 Interpretation

**Definition:** A revisable possible explanation or meaning assigned to evidence, observations, or patterns.

Rules:
- Interpretations must be distinguished from declarations and verified facts.
- Competing interpretations may coexist.
- An interpretation must expose its supporting and contradicting evidence.
- A user's acceptance means the user acknowledges or chooses to work with the interpretation; it does not objectively verify it.
- The system must preserve uncertainty and allow correction or rejection.
- Causal claims require a separate causal methodology; sequence or correlation alone does not establish causation.

### 5.10 Development Proposal

**Definition:** A suggested opportunity, experiment, practice, or next step derived from a reviewed understanding.

Rules:
- A proposal is not a fact, diagnosis, obligation, or decision.
- It must identify the interpretation or evidence basis and its limitations.
- If proposing an experiment, define the intended outcome and evaluation criteria before execution where practical.
- The person may accept, modify, defer, or reject it.
- No proposal becomes an active commitment without explicit user choice.

### 5.11 Human Review and Human Decision

**Human Review:** The person's consideration of a proposal, evidence, or interpretation.

**Human Decision:** An explicit choice made by the person, including acceptance, modification, deferral, or rejection where the product supports those choices.

Rules:
- Review is not itself consent to persist or execute a decision.
- A decision must be attributable to an explicit user action.
- A system-generated recommendation is never a Human Decision.
- A change of mind must be representable without treating the earlier decision as a permanent trait.
- Execution authorization is a separate control where an action has external effects.

### 5.12 Selected Step, Action, and Outcome

**Selected Step:** A concrete step chosen by the person from a proposal or their own plan.

**Action:** An execution record or occurrence associated with a selected step. It may be user-reported or observed by an authorized system.

**Outcome:** A reported or recorded result associated with an action or experiment. It may be expected, unexpected, mixed, or unknown.

Rules:
- A selected step is not proof that an action occurred.
- An action is not proof that the intended outcome occurred.
- An outcome must retain its source and time context.
- A causal effect must not be asserted merely because an outcome followed an action.

### 5.13 Reflection

**Definition:** A person's own retrospective account, assessment, or learning about an event, action, or outcome.

Historical design specifies Reflection as declared information. This proposal retains that distinction: system-generated summaries or interpretations must not be stored or presented as the person's own reflection unless the person explicitly adopts or edits them.

### 5.14 Follow-up Reference

**Definition:** A reference to later information relevant to a selected step, action, experiment, or outcome.

A follow-up reference supports continuity; it does not guarantee that a reminder, scheduled review, or future contact mechanism exists.

Rules:
- Do not promise a follow-up without a real mechanism.
- Missing follow-up is unknown unless the system has reliable evidence that the follow-up was due and not completed.
- Follow-up records do not automatically prove causality or success.

### 5.15 Explicit non-examples by canonical concept

The following non-examples are part of the semantic boundary for each canonical concept. They supplement, rather than replace, the definitions and rules in §§5.1–5.14.

| Canonical concept | Explicit non-example |
|---|---|
| Source Record | A derived Observation, Pattern, or summary is not the original source record and does not become a second authoritative source merely because it copies source content. |
| Declaration | A person's declaration is not independent verification of every external cause or interpretation associated with what was declared. |
| Event | Multiple records describing the same underlying occurrence are not automatically multiple independent Events. |
| Context | A context dimension is not a universal fixed taxonomy or a permanent identity label. |
| Goal | A user-controlled Goal is not an inferred intention, consent, commitment, or authorization to execute an action. |
| Declared Intention | A Declared Intention is not an inferred intention or proof that an action occurred. |
| Inferred Intention | An Inferred Intention is not a user declaration, commitment, consent, or authorization. |
| Evidence Reference | An Evidence Reference is not copied source content, a UI display-readiness flag, or an interpretation-confidence score. |
| Observation | An Observation is not the original source event, a universal Pattern, a permanent trait, or a final causal explanation. |
| Pattern | A Pattern is not a single event, duplicate copies of one source, a diagnosis, a fixed identity label, or a universal threshold result. |
| Interpretation | An Interpretation is not a verified Fact, diagnosis, or causal conclusion established only by sequence or correlation. |
| Development Proposal | A Development Proposal is not a Fact, diagnosis, obligation, active commitment, or Human Decision. |
| Human Review | Human Review is not consent to persist or execute a decision. |
| Human Decision | A Human Decision is not a system recommendation and does not by itself authorize an external action. |
| Selected Step | A Selected Step is not proof that an Action was executed. |
| Action | An Action is not proof that its intended Outcome occurred or that causation was established. |
| Outcome | An Outcome is not causal proof merely because it followed an Action. |
| Reflection | A system-generated or AI-authored summary is not the person's Reflection unless the person explicitly adopts or edits it. |
| Follow-up Reference | A Follow-up Reference is not proof that a reminder, scheduled review, or future contact mechanism exists. |

## 6. Canonical epistemic distinctions

| Information class | Answers | Must not be confused with |
|---|---|---|
| Declaration | What did the person explicitly say or select? | External verification or system inference |
| Event | What bounded occurrence is recorded? | A recurring pattern |
| Evidence Reference | Which sources support or challenge a statement? | A confidence score |
| Observation | What does a defined method summarize from sources? | An explanation or permanent trait |
| Pattern | What recurrence is supported across independent observations? | A diagnosis, identity label, or cause |
| Interpretation | What are plausible explanations? | Established fact |
| Development Proposal | What could the person consider doing? | A decision or obligation |
| Human Decision | What did the person explicitly choose? | A model recommendation |
| Action / Outcome | What was done and what result was recorded? | Proof of causal effect |
| Reflection | What did the person themselves make of it? | AI-authored narrative |

### 6.1 Evidence quality vs interpretation confidence

These are separate dimensions.

- **Evidence quality** concerns the source and its fitness for a particular question.
- **Interpretation confidence** concerns how strongly a specific interpretation is supported, considering independent evidence, context, recency, and contradiction.

A self-report may be strong evidence of what the person reports feeling, while remaining insufficient to establish an external cause. An external record may verify a transaction date but not the person's motive. Do not assign a universal quality rank to source types independent of the question.

No numeric confidence formula is adopted here. A future specification must define any calculation, validation, calibration, and user-facing explanation before implementation.

### 6.2 Unknown, insufficient, stale, and conflicting

The ontology must preserve at least these semantic conditions:
- **Unknown:** the system does not know.
- **Insufficient:** available evidence does not meet the requirements for the requested conclusion.
- **Stale:** the information may no longer represent the relevant period or state.
- **Conflicting:** available sources materially disagree.
- **Supported:** identified evidence supports a bounded statement.
- **Contradicted:** identified evidence challenges a bounded statement.

These are semantic conditions, not an adopted enum or database schema. Their exact lifecycle and precedence require a later specification.

## 7. Proposed logical lifecycle

The proposed lifecycle is:

`Source Record → Declaration / Event → Evidence Reference → Observation → Pattern (when justified) → Interpretation → Development Proposal → Human Review → Human Decision → Selected Step → Action → Outcome / Reflection → Follow-up Reference`

Important qualifications:
- Not every record traverses every stage.
- A declaration may be useful without becoming a pattern.
- An observation may remain an observation without interpretation.
- Multiple interpretations may be generated from the same evidence.
- A person may reject a proposal; no action follows automatically.
- An action may occur without a prior system-generated proposal.
- Follow-up may be unavailable; the system must not fabricate it.
- This is a logical lifecycle, not a required workflow engine or persistence graph.

## 8. Logical relationship catalogue — proposed

The following relationship names are descriptive candidates, not an approved closed enum.

| Relationship | From → To | Meaning / constraint |
|---|---|---|
| sourced_from | Evidence Reference → Source Record | Identifies origin |
| declared_by | Declaration → Person/account boundary | Identifies who declared it |
| occurred_in | Event → Context | Places an event in relevant circumstances |
| observed_from | Observation → Source Record / Evidence Reference | Identifies input to observation |
| supports | Evidence Reference / Observation → Claim or Interpretation | Provides support |
| contradicts | Evidence Reference / Observation → Claim or Interpretation | Provides counter-evidence |
| contextualizes | Context → Event / Observation / Interpretation | Qualifies meaning |
| pursues | Person/account boundary → Goal | Connects a person-controlled goal |
| expresses | Declaration → Intention / Goal / Reflection | Records declared meaning |
| exhibits | Observation → Pattern | Candidate support for recurrence |
| interpreted_as | Evidence / Observation / Pattern → Interpretation | Links a possible explanation |
| proposes | Interpretation → Development Proposal | Explains proposal basis |
| reviewed_in | Proposal / Interpretation → Human Review | Records review context |
| decided_as | Human Review → Human Decision | Records explicit choice |
| selects | Human Decision → Selected Step | Connects choice to step |
| executes | Action → Selected Step | Connects execution to chosen step |
| results_in | Action → Outcome | Records associated outcome, not causation |
| reflects_on | Reflection → Event / Action / Outcome | Identifies subject of reflection |
| followed_up_by | Selected Step / Action → Follow-up Reference | Connects later evidence |

**Evidence-assessment alignment with HOS-004:** The supports, contradicts, and related rows above are semantic descriptions of how information may relate to a bounded claim or interpretation; they do not prescribe persistent graph edges or a direct mutable relationship from an input Evidence Reference to a future output. Where an analytical method evaluates evidence against a produced statement, HOS-004 governs the operational semantics: the assessment is a run-produced association identifying the specific Analysis Run, output statement, input Evidence Reference, scope, and relationship. It is distinct from input lineage and must not create a circular dependency. The catalogue's Claim label is a generic semantic target for a bounded statement, not an additional canonical entity type. Likewise, HOS-004's Derived Statement is an umbrella term for an output whose canonical semantic type remains Observation, Pattern, or Interpretation as defined in this ontology; it does not create a competing ontology type. Implementations must preserve these distinctions and must not infer that a missing assessment means contradiction or non-support.

No relationship is approved as a database relation or event contract. Cardinality, temporal validity, deletion behavior, and referential integrity remain to be specified.

## 9. Historical Human DNA Graph reconciliation

The 17 October 2026 report records a historical Human DNA Graph v0.1 and later Human Development Core Model v1.0. The source labels the material Future Vision / Draft / Assumed and explicitly says it is not code.

### 9.1 Historical concepts and proposed disposition

| Historical concept | Historical role | Proposed disposition | Rationale / open point |
|---|---|---|---|
| Person | Root identity node | Reuse existing account/person boundary conceptually; no new HumanProfile | No demonstrated need for a parallel profile entity |
| State | Versioned snapshot | Unresolved; retain as a possible analytical snapshot concept only | Needs precise scope, dimensions, immutability, and source derivation |
| Event | Immutable occurrence, DECLARED / OBSERVED | Retain conceptually with provenance distinction | Immutability and correction mechanics are not decided |
| Context | Time, environment, resources, relationships, constraints | Retain as a qualifying dimension | Taxonomy and minimization need definition |
| Intention | DECLARED / INFERRED | Split into Declared Intention and Inferred Intention | Prevents inference from masquerading as user intent |
| Goal | Desired outcome | Reuse existing LifeGoal where applicable | Avoid duplicate goal model |
| Choice | User choice | Map to Human Decision | Must be explicit and attributable |
| Action | Executed action | Map to Action / execution record | Distinguish selected step from actual execution |
| Outcome | Expected / unexpected / mixed | Retain Outcome concept | Must preserve source and avoid causal overclaim |
| Reflection | DECLARED | Retain as person-authored Reflection | AI summary is not user reflection |
| Evidence | Immutable evidence with event_ref | Reframe as Evidence Reference to original source | Avoid duplicate source content and premature Evidence table |
| Claim | Broad statement with provenance/status/confidence | Split by semantic class | A single Claim type risks mixing fact, observation, interpretation, and proposal |
| Pattern | Behavioral recurrence and lifecycle | Retain as derived, scoped Pattern | Historical thresholds/state machine not adopted |
| Trajectory | State references and turning points | Map partially to existing trajectory capability | Existing implementation has date/measurement limitations; see HOS-002 |
| Gap | Development opportunity | Map to Development Proposal only after review | Do not label a person as deficient |
| Intervention | Designed change with success criteria | Map to proposal / selected step / experiment lifecycle | Requires separate experiment specification |
| Source | QURAN / SUNNAH / SCHOLARLY / BEHAVIORAL_SCIENCE | Not part of the generic core ontology in this document | Any domain-specific reference system needs separate governance and scope |

### 9.2 Historical relationship vocabulary

The historical reports include relationships such as HAS_STATE, CONTAINS, OCCURRED_IN, INTENDS, PURSUED_FOR, CHOSE, EXECUTED, RESULTED_IN, REFLECTED_ON, CHANGED, SUPPORTS, CONTRADICTS, EXHIBITS, PART_OF, PRECEDES, FOLLOWS, DERIVED_FROM, ADDRESSES, EVALUATED_BY, GROUNDED_IN, APPLIES_IN, and TURNING_POINT_IN.

Disposition:
- Preserve the historical list as source material.
- Do not adopt it as a closed production relationship enum.
- Map only relationships whose endpoints and semantics are unambiguous.
- Rename or split relationships when necessary to make direction and meaning explicit.
- Define temporal behavior and deletion semantics before any persistence design.
- Treat RESULTED_IN as association unless a separate causal method establishes causality.
- Treat CHANGED as requiring explicit before/after or state-transition semantics; do not use it as an unconstrained edge.

### 9.3 Historical state machines and thresholds

The historical Human Development Core Model proposes Pattern states (HYPOTHESIZED, ACTIVE, WEAKENED, RETIRED), Claim states (PROPOSED, VALIDATED, CONTESTED, REVISED, REFUTED), and numeric or percentage-based transition rules.

These are not adopted by HOS-003. Reasons:
- The evidence independence and context rules require validation first.
- A universal threshold is not established by the inspected Life implementation.
- Evidence quality and interpretation confidence must remain distinct.
- A numeric confidence formula must be testable and calibrated, not supplied by an LLM.
- Lifecycle transitions need explicit semantics, correction, and audit behavior.

A later Evidence and Provenance specification may propose state models after the ontology is accepted.

## 10. Mapping to existing TEC Life capabilities

This section maps concepts to the known implementation inventory; it does not claim a one-to-one database mapping.

| Ontology concept | Existing Life capability / record family | Mapping status |
|---|---|---|
| Goal | LifeGoal and goal APIs | Existing capability; reuse |
| Progress / Action evidence | LifeGoalProgress, LifeStepDay, journey step records | Partial; distinguish recorded progress from a verified action |
| Measurement | LifeGoalMeasurement | Existing capability; measurement semantics and dates matter |
| Skill | LifeSkill | Existing capability; do not assume every skill is a Pattern |
| Vision | LifeVision | Existing capability; relation to goals requires separate mapping |
| Event / Reflection source | LifeJourneyEntry and kept journey summaries | Partial; field semantics and provenance need detailed mapping |
| Memory / Declaration | LifeMemoryAnswerRow and related kept memory records | Existing historical capability; current runtime and consent paths require re-verification before implementation claims |
| Preferences | LifePreference | Existing capability; not automatically a value or intention |
| Consent | LifeConsent | Existing governance mechanism; scope and purpose must be mapped |
| Audit | LifeAuditLog | Existing audit capability; not a substitute for provenance on each derived statement |
| Conversation | LifeConversation | Source/context candidate; a conversation is not automatically a verified Event or evidence of every statement within it |
| عدسة | Existing reflection/trajectory path | Derived view; not a canonical person trait or source record |
| Pattern | Pattern Engine computation | Narrow derived capability; not a general persistent Pattern entity |
| Friction | Friction Engine rules | Contextual derived signal; not a person-level defect |
| Observation | `src/lib/life/observation.ts` | Application-layer contract; not a persistent table |

### Mapping constraints
- Existing record families remain owned by their current modules unless a separately approved architecture decision changes ownership.
- The seven Human OS conceptual domains are not the Prisma `LifeArea` enum.
- The six operational layers are not entities and do not imply six services.
- Do not create a generic HumanProfile, Evidence, Observation, Pattern, Claim, or State table solely to mirror this ontology.
- Exact field-level mappings require a fresh source audit with file SHAs before being marked Code Verified.

## 11. Seven conceptual domains and six operational layers

The seven Human OS domains remain conceptual lenses:
Processor, Software, Memory, Firmware, Battery, Bugs, and Antivirus.

They classify areas of human-development discussion; they are not ontology entity types, medical categories, database tables, or mandatory navigation sections.

The six operational layers remain responsibility groupings:
1. Life Core
2. Evidence
3. Understanding
4. Development
5. Review & Choice
6. Execution & Follow-up

They organize system responsibilities; they do not define a mandatory graph depth, service count, or data hierarchy.

## 12. Ontology invariants

The following invariants are proposed as non-negotiable semantic rules:

1. A system inference must never be represented as a user declaration.
2. A declaration must not be upgraded to external verification without separate evidence.
3. A source-derived statement must retain provenance.
4. A pattern requires multiple independent observations; repeated copies of one source are not independent.
5. A pattern is scoped by context and time.
6. Contradictory evidence remains visible to the reasoning process.
7. An interpretation is revisable and is not a fact.
8. User acceptance of an interpretation does not prove objective truth.
9. A proposal does not become a decision without explicit user choice.
10. A selected step does not prove execution.
11. An action does not prove its intended outcome.
12. Temporal succession does not establish causation.
13. Unknown, insufficient, stale, and conflicting remain distinct conditions.
14. Temporary observations do not become permanent identity labels.
15. Source deletion or permission withdrawal must trigger the applicable invalidation behavior; exact mechanics belong to HOS-004 and HOS-009. Withdrawal acceptance/fencing must take effect independently of reconciliation of an earlier ambiguous egress attempt; unresolved transport history must never postpone the person's ability to stop future protected processing.
16. No schema, service, or API is implied by a logical concept or relationship.

## 13. Unresolved decisions

| ID | Decision required | Why it remains open | Proposed handling |
|---|---|---|---|
| O-01 | Is State needed in the canonical ontology? | Historical model proposes immutable snapshots; HOS-002 does not establish a current need | Keep out of canonical core pending concrete use case |
| O-02 | Should Claim remain as a generic umbrella? | It may collapse declarations, facts, interpretations, and proposals | Prefer typed semantic concepts; revisit only if a precise umbrella definition is needed |
| O-03 | What constitutes an independent observation? | Multiple records may refer to one underlying event | Define in HOS-004 per source and analysis method |
| O-04 | What are valid context dimensions? | Historical categories are not a complete or universal taxonomy | Start from minimum relevant context; do not create a closed enum yet |
| O-05 | What is the lifecycle of a Pattern? | Historical states and thresholds are unvalidated as a universal model | Define after evidence rules and validation |
| O-06 | How are confidence and evidence quality represented? | Historical model proposes numeric confidence; HOS-003 rejects unvalidated numeric precision | HOS-004 to propose transparent, testable treatment |
| O-07 | What is the boundary between Event and Observation? | An event is an occurrence; observation is a derived description, but some application records may combine both | Field-level source audit and examples required |
| O-08 | How should Goal, Intention, and Vision relate? | Existing Life capabilities overlap conceptually but are not identical | Map existing product semantics before changing model |
| O-09 | How are experiments represented? | Historical reports propose Intervention and experiments; current Life records may not cover the full lifecycle | Separate proposal, selected step, action, outcome; experiment model needs later spec |
| O-10 | Are domain-specific reference sources part of Human OS core? | Historical reports include a reference/source model with separate governance | Keep outside generic core ontology; decide separately if needed |

## 14. Risks and mitigations

| Risk | Consequence | Mitigation |
|---|---|---|
| Treating historical proposal as current design | False architectural authority | Preserve historical status and explicit disposition |
| One generic Claim type | Epistemic ambiguity | Use typed semantic distinctions |
| Pattern overreach | Unsupported identity labels | Require independent evidence, context, period, contradiction handling |
| Numeric confidence without validation | False precision | No formula until calibration and testing are specified |
| Duplicate data model | Conflicting sources of truth | Reuse Life Core and reference original records |
| Inference presented as declaration | Loss of trust and user autonomy | Explicit provenance labels and UX distinction |
| Relationship list adopted too early | Rigid or misleading graph | Keep relationship catalogue proposed and open |
| State snapshots added without use case | Unnecessary sensitive data and complexity | Defer State |
| Outcome treated as causal proof | Misleading recommendations | Separate temporal association from causal inference |

## 15. Acceptance criteria for HOS-003

HOS-003 is ready for owner approval only when:
- every canonical concept has a distinct definition and non-example;
- declared, observed, inferred, and externally sourced information are distinguishable;
- Evidence Reference, Observation, Pattern, Interpretation, Proposal, and Decision are not conflated;
- historical Human DNA Graph concepts have explicit dispositions;
- historical thresholds and state machines are not silently adopted;
- mappings to existing Life capabilities do not claim unsupported one-to-one equivalence;
- seven conceptual domains remain separate from LifeArea and ontology entities;
- six operational layers remain separate from data entities and services;
- unknown, insufficient, stale, and conflicting information remain expressible;
- unresolved decisions are visible and assigned to later specifications;
- no implementation authorization is implied.

## 16. Dependencies and next documents

| Document | Dependency on HOS-003 |
|---|---|
| HOS-004 — Evidence & Provenance Architecture | Uses the approved source, evidence, observation, and pattern semantics |
| HOS-005 — Human Development Model & Lifecycle | Uses proposal, review, decision, action, outcome, and reflection distinctions |
| HOS-006 — Human OS Engines Architecture | Uses canonical concepts and relationship boundaries |
| HOS-007 — Operations Research Architecture | Uses Goal, Context, constraints, decision, action, and outcome semantics without coupling to TECO |
| HOS-008 — UX/UI Detailed Architecture | Presents declaration, evidence, uncertainty, interpretation, proposal, and choice distinctly |
| HOS-009 — Privacy, Consent & Governance | Defines permission, withdrawal, deletion, and derived-data invalidation |
| HOS-010 — System Integration & API Contracts | Depends on approved semantic boundaries and later interface decisions |
| HOS-011 — Architecture Decision Records | Records material decisions affecting canonical concepts, ontology boundaries, and unresolved semantic dependencies |

## 17. Approval record

**Document:** HOS-003  
**Version:** 0.4  
**Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
**Governance State:** Pending Explicit Owner Approval  
**Implementation Authorization:** None

Review checklist:
- [ ] Canonical concepts and definitions accepted.
- [ ] Epistemic distinctions accepted.
- [ ] Historical Human DNA Graph dispositions accepted.
- [ ] Existing Life mapping accepted with stated limitations.
- [ ] Ontology invariants accepted.
- [ ] Unresolved decisions accepted for later treatment.
- [ ] HOS-004 and subsequent dependencies accepted.

**Authorization boundary:** Approval of HOS-003 accepts a semantic design baseline only. It does not authorize database/schema changes, API or service implementation, AI behavior changes, frontend implementation, deployment, or TECO changes. Such work requires separate specifications and explicit authorization.
