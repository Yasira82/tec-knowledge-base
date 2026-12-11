# TEC Life — UX/UI Detailed Architecture

> **Document ID:** HOS-008  
> **Version:** 0.4  
> **Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
> **Governance State:** Pending Explicit Owner Approval  
> **Date:** 2026-12-09  
> **Implementation Authorization:** None

## 1. Purpose

HOS-008 translates the Human OS system, ontology, lifecycle, evidence, privacy, OR, and integration requirements into a detailed UX/UI architecture. It defines user tasks, journeys, information architecture constraints, screen responsibilities, interaction states, evidence presentation, consent behavior, accessibility, responsive behavior, and usability acceptance criteria.

This document is a UX architecture specification. It is not a final visual design, frontend implementation, approved navigation redesign, or authorization to change TEC Life.

## 2. Scope and boundaries

### In scope
- User-task and journey architecture.
- Information architecture and navigation constraints.
- Screen inventory and responsibility definitions.
- Evidence, uncertainty, interpretation, proposal, decision, and outcome presentation.
- Consent, withdrawal, deletion, and pending-reconciliation UX.
- OR result and solver-state presentation.
- Interaction states, accessibility, localization, and responsive requirements.
- Usability validation plan and measurable acceptance criteria.

### Out of scope
- Final colors, typography, component styling, pixel-level layouts, or production assets.
- Backend/API/data model changes.
- Final service ownership or transport design.
- New navigation destinations without a validated user task.
- Claims of accessibility conformance or usability success without testing.
- UX behavior that contradicts HOS-009 policy or HOS-010 integration contracts.

## 3. Authority and source basis

| Source | UX responsibility |
|---|---|
| HOS-002 v0.5 | Existing capability inventory, product boundaries, UX principles, journeys, and baseline acceptance requirements |
| HOS-003 v0.4 | Distinction among declarations, evidence, observations, patterns, interpretations, proposals, decisions, actions, outcomes, and reflections |
| HOS-004 v0.6 | Provenance, eligibility, uncertainty, invalidation, and withdrawal/egress pending state |
| HOS-005 v0.3 | Lifecycle transitions and explicit human-choice boundary |
| HOS-006 v0.2 | Logical capability and engine boundaries |
| HOS-007 v0.5 | OR problem/result semantics and solver status |
| HOS-009 v0.3 | Permission, withdrawal, deletion, retention, processor, and governance policy |
| HOS-010 v0.5 | Interface states, pending/timeout/reconciliation, and integration failure semantics |

All upstream HOS documents are drafts pending explicit owner approval. UX/UI behavior must be revised if upstream policy or contract decisions change.

## 4. UX governing principles

1. **Tasks before architecture:** users interact with meaningful tasks and outcomes, not internal engine names or system layers.
2. **Progressive disclosure:** show the most useful explanation first and make supporting detail inspectable.
3. **Evidence transparency:** distinguish user records from derived outputs and show relevant sources/periods.
4. **Visible uncertainty:** unknown, insufficient, stale, conflicting, unavailable, and failed are not interchangeable.
5. **User authority:** no proposal becomes a decision without explicit user choice.
6. **Permission clarity:** explain the data purpose and consequence of a permission change in understandable language.
7. **Immediate withdrawal:** once the authoritative fence is committed, the UX acknowledges that withdrawal is effective even if prior-attempt reconciliation remains pending.
8. **No dark patterns:** no pressure, shame, forced completion, deceptive urgency, or obstructive withdrawal.
9. **Reuse before expansion:** audit existing TEC Life screens and capabilities before introducing new destinations.
10. **Reversibility where supported:** correction, rejection, deferral, cancellation, and withdrawal remain discoverable.
11. **Privacy by design:** do not expose unnecessary internal identifiers or source content.
12. **Accessibility and localization:** preserve meaning and task completion across supported languages, assistive technologies, and device sizes.

## 5. Information architecture

### 5.1 Navigation principles

The seven conceptual domains and six operational layers in HOS-002 are not mandatory navigation destinations. Navigation must be derived from existing capabilities, user tasks, journey frequency, ownership, and permission boundaries.

Candidate areas for evaluation include:

- Home / Today;
- Goals and Progress;
- Skills and Development;
- عدسة (Lens);
- Conversation and Problem-solving;
- Planning;
- Privacy and Data Controls.

These are candidate groupings, not an approved final menu. Before adding a destination:
- identify the user task it serves;
- identify the existing screen/capability that may already serve it;
- show why a separate destination is necessary;
- map its source/permission dependencies;
- define entry and exit paths;
- validate discoverability and cognitive load.

### 5.2 Information hierarchy

A user-facing result should generally follow this hierarchy:

1. **What is available:** a concise statement of the record, result, or proposal.
2. **What kind of information it is:** declaration, observation, pattern, interpretation, proposal, decision, action, outcome, or reflection.
3. **Why it is shown:** the relevant goal/question, period, and reason.
4. **What supports it:** concise source/evidence summary.
5. **What is uncertain:** missing, stale, conflicting, or insufficient inputs.
6. **What the user can do:** inspect, correct, question, accept, modify, defer, reject, or dismiss as appropriate.

Do not require users to understand Analysis Run IDs, event schemas, engine names, or internal service topology.

## 6. Core user journeys

### Journey A — Review progress

**Goal:** Understand what has changed over a selected period.

1. User opens an existing progress surface.
2. System states the relevant period and data coverage.
3. Recorded activity is distinguished from derived summaries.
4. User can inspect the records behind a summary.
5. Missing, stale, or conflicting information is disclosed.
6. User can correct or question a record where supported.

**Acceptance:** The user can tell what was recorded versus computed and can identify the period and evidence basis.

### Journey B — Discuss a current problem

**Goal:** Clarify a user-initiated problem without silently creating a persistent decision.

1. User initiates a conversation or problem-solving task.
2. System clarifies the question, context, and constraints.
3. Known declarations/records are separated from assumptions and inferred possibilities.
4. The system may present competing interpretations or ask for missing information.
5. Optional proposals are shown with rationale and limitations.
6. User chooses whether to accept, modify, defer, reject, or stop.

**Acceptance:** Conversation content does not silently become a permanent decision, commitment, or profile fact.

### Journey C — Review an available update

**Goal:** Decide whether a supported proposal is useful.

1. System shows only eligible proposals.
2. The user can see why the proposal appeared and which period/sources informed it.
3. Evidence and uncertainty are available without overwhelming the primary view.
4. User can inspect, correct, question, accept, modify, defer, or reject.
5. Only an explicit user choice creates a Human Decision.
6. A Selected Step is created only when a concrete choice exists.

**Acceptance:** Proposal, review, decision, and selected step are visibly distinct. Rejection is not framed as a personal failure.

### Journey D — Planning and optimization

**Goal:** Explore a bounded planning problem.

1. User states the planning question and selects the scope.
2. System collects only required variables and constraints.
3. User can distinguish fixed constraints from preferences.
4. Missing, unknown, stale, or conflicting inputs are disclosed.
5. A validated mathematical model is executed by an identified solver.
6. Result status is shown accurately: optimal, feasible, infeasible, insufficient, invalid, timeout, approximate, or error.
7. Assumptions, trade-offs, and sensitivity are explained at an appropriate level.
8. User compares, modifies, rejects, or chooses an option.
9. External action requires a separate authorization and confirmation.

**Acceptance:** A model suggestion is not called a solver result unless a solver actually ran; a solver result is not treated as a user decision.

### Journey E — Consent and data controls

**Goal:** Understand and control data use.

1. User can find the relevant permission and purpose.
2. The UI explains data categories, purpose, recipient/processor class, and material consequences.
3. User can inspect current permission state.
4. Where permission is withdrawable, the withdrawal action is direct and discoverable.
5. The UI acknowledges withdrawal only after the authoritative fence is committed.
6. If a prior egress attempt is ambiguous, the UI states that withdrawal is effective and that reconciliation of the earlier attempt remains pending.
7. Deletion is explained as a separate control with its actual scope and exceptions.
8. The UI does not claim that already handed-off bytes can be recalled.

**Acceptance:** Users can distinguish effective withdrawal from pending reconciliation and can distinguish withdrawal from deletion.

### Journey F — Correction and source lifecycle

**Goal:** Correct an inaccurate source or understand why a result changed.

1. User opens the relevant source/result.
2. System identifies whether the displayed item is a source record or derived result.
3. User corrects or contests the source/interpretation where supported.
4. System explains that dependent results may be reassessed or become unavailable.
5. New results identify the relevant source/method change.
6. Old results are not silently represented as current eligible conclusions.

**Acceptance:** A correction or invalidation is not hidden by overwriting the earlier result without traceable lifecycle behavior.

### Journey G — Action and follow-up

**Goal:** Record what the user chose and what happened.

1. User reviews a Selected Step.
2. Any external effect is described with consequence and reversibility.
3. User separately authorizes the action where required.
4. System distinguishes action requested, action accepted, action completed, and outcome recorded.
5. User may record an outcome or Reflection.
6. AI-generated text is not stored as the user's Reflection unless explicitly confirmed.

**Acceptance:** Selection, execution, completion, outcome, and reflection remain distinct.

## 7. Screen and surface inventory

This is a responsibility inventory, not a fixed screen count or approved navigation structure.

| Surface | Primary task | Required content | Required states |
|---|---|---|---|
| Home / Today | Orient the user to relevant tasks and records | Existing product summaries and clear entry points | Loading, empty, partial, stale, error |
| Goals / Progress | Review user-controlled goals and progress | Period, recorded progress, source links, limitations | Empty, stale, conflicting, unavailable |
| Evidence detail | Inspect why a derived result exists | Source summary, period, method category, support/contradiction, limitations | Permission denied, source deleted, incomplete lineage |
| Understanding / Interpretation | Review possible explanations | Distinct interpretations, evidence basis, alternatives, uncertainty | Insufficient, conflicting, stale, rejected |
| Available Update / Proposal review | Choose whether a proposal is useful | Rationale, optionality, effort, consequence, reversibility | Pending review, accepted, modified, deferred, rejected |
| Planning / OR | Explore a mathematical planning result | Inputs, units, constraints, objective, alternatives, solver status | Insufficient, infeasible, timeout, error, approximate |
| Action / Follow-up | Review selected and completed actions | Selected Step, authorization, action status, outcome | Not started, pending, cancelled, completed, unknown |
| عدسة (Lens) | Reflect on user-kept records | User-authored reflection, selected period, source references | Empty, partial, source unavailable |
| Privacy / Data Controls | Inspect and control permission/data rights | Purpose, categories, permission, withdrawal, deletion, retention explanation | Active, withdrawn, pending reconciliation, unavailable |
| Conversation | Clarify a user-initiated problem | Known facts, assumptions, questions, optional proposals | Provider unavailable, permission denied, context insufficient |

Every surface must reuse existing TEC Life components and navigation where appropriate. A new surface requires a documented task and a duplication check.

## 8. Evidence and uncertainty presentation

### 8.1 Information labels

The interface must distinguish, in plain language and consistently:

- **Your statement / declaration:** what the person explicitly said or selected.
- **Recorded event:** a bounded occurrence or action recorded by the person or an authorized process.
- **Observation:** a bounded description computed from identified records.
- **Pattern:** a scoped candidate recurrence supported by sufficiently independent observations.
- **Interpretation:** a possible explanation, not a verified fact.
- **Proposal:** an optional suggested next step.
- **Decision:** an explicit choice made by the person.
- **Action:** what was reported or observed as done.
- **Outcome:** the reported or recorded result.
- **Reflection:** what the person said or confirmed about the experience.

Exact Arabic/English labels and translations require product-language review; labels must preserve the semantic distinction.

### 8.2 Evidence summary

Where relevant, show:
- source category or recognizable record label;
- relevant period/time range;
- whether the source is user-declared or system-recorded;
- whether evidence supports, contradicts, or qualifies the displayed statement;
- method category/version where useful;
- limitations and missing inputs;
- whether the result is eligible for current use.

Do not expose internal IDs by default. Provide a controlled path to inspect underlying records where the user has permission.

### 8.3 Uncertainty states

| State | User-facing meaning | Required interaction |
|---|---|---|
| Unknown | The system does not know | Do not imply a positive or negative conclusion |
| Insufficient | Available information does not support the requested conclusion | Explain what is missing at an appropriate level |
| Stale | Information may no longer reflect the relevant period | Show time basis and avoid presenting as current |
| Conflicting | Relevant sources disagree | Preserve the disagreement; allow inspection/correction |
| Unavailable | Source or service cannot currently be reached | Do not fabricate a result |
| Invalidated | Result is no longer eligible for current use | Stop presenting as a current conclusion; explain reason category |
| Partial | Only part of the requested analysis completed | Clearly identify completed and missing parts |
| Failed | Operation did not complete successfully | Explain safe next step; do not imply success |

No numerical confidence indicator may be introduced unless its calculation, calibration, and limitations are separately approved and validated.

## 9. Review and choice interaction requirements

A proposal review must make the following actions understandable where supported:

- Accept;
- Modify;
- Defer;
- Reject;
- Ask for clarification;
- Choose a user-authored alternative.

Before confirmation, show:
- the exact proposal or selected step;
- its rationale and evidence basis;
- important assumptions and limitations;
- material effort, consequence, and reversibility;
- what record or action will result from confirmation.

Rules:
- No preselected acceptance.
- No misleading urgency or countdown.
- No guilt, shame, or negative identity framing on rejection.
- Dismissal, timeout, and navigation away are not acceptance.
- A Human Decision is created only after explicit user action.
- Execution authorization remains separate when external effects are involved.

## 10. Consent, withdrawal, and deletion UX

### 10.1 Permission information

For each permission-controlled purpose, explain in plain language:
- what data categories are used;
- why the data is used;
- what operation occurs;
- whether an external processor is involved;
- what is retained and for how long, where approved;
- whether derived results may be created;
- how to change or withdraw permission.

Do not use a generic consent label when different purposes or recipients require separate permission decisions.

### 10.2 Withdrawal behavior

The withdrawal action must be discoverable and direct.

The UI must:
- submit the withdrawal to the authoritative permission authority;
- show a pending state only while the fence itself is not yet confirmed;
- acknowledge effective withdrawal only after the authoritative fence is committed;
- immediately show that future protected processing/handoffs are blocked after acceptance;
- distinguish pending reconciliation of an earlier ambiguous egress attempt from the effectiveness of withdrawal;
- never imply that previously handed-off bytes can be recalled.

If the permission authority is unavailable and the fence cannot be committed, do not show a success acknowledgement. Explain that the request could not yet be confirmed and keep the protected processing path fail-closed.

### 10.3 Deletion behavior

Deletion must be a separate journey from withdrawal. The UI must explain:
- the data categories in scope;
- which owning services/processors are involved;
- what may be retained under an approved exception;
- whether derived outputs are invalidated or recomputed;
- what happens to backups/logs/replicas where the policy is known;
- what confirmation is required;
- the status and completion evidence available.

Do not promise complete erasure, instant purge, or deletion from third-party systems unless verified by the approved contract and runtime evidence.

## 11. OR result presentation

### 11.1 Primary result view

Show:
- the bounded question;
- solver result status;
- the recommended/feasible alternative where one exists;
- key constraints and trade-offs;
- assumptions and important missing data;
- the user's next available choices.

### 11.2 Detailed view

Where useful, allow inspection of:
- decision variables and units;
- objective(s) and user-approved priorities;
- hard constraints versus soft preferences;
- alternative solutions;
- binding constraints;
- sensitivity to changed inputs or weights;
- solver/method version and tolerance category.

### 11.3 Result-state mapping

| HOS-007 result status | UI behavior |
|---|---|
| `OPTIMAL` | State that an optimum was found for this model and its assumptions; do not call it universally best |
| `FEASIBLE_NOT_PROVEN_OPTIMAL` | Present only a validated feasible incumbent; clearly state that optimality was not proven |
| `INFEASIBLE` | Explain that no solution satisfies the current encoded hard constraints; offer review of inputs/constraints |
| `UNBOUNDED` | Do not present a recommendation; report a formulation/bounds issue |
| `INSUFFICIENT_INPUT` | Identify missing or unsupported required inputs; no allocation is shown |
| `INVALID_FORMULATION` | Explain that the model needs correction; no allocation is shown |
| `TIMEOUT` | State that no conclusive status was obtained. Do not call it infeasible. Show a feasible allocation only if the contract supplies an incumbent that has been independently validated and label it `FEASIBLE_NOT_PROVEN_OPTIMAL`; otherwise show no allocation |
| `CANCELLED` | State that the run was cancelled; show no allocation unless a separately validated incumbent is explicitly supported by the contract |
| `APPROXIMATE_NOT_ALLOWED` | Explain that only an approximation was available and P0 does not permit presenting it; show no allocation |
| `ERROR` | Show no result; do not substitute an AI-generated answer as a solver output |

## 12. Interaction and system states

Every relevant surface must specify these states:

| State | Required behavior |
|---|---|
| Initial/loading | Identify what is loading or being calculated |
| Empty | Explain that no relevant record/result is available and provide a safe next action |
| Partial | State what is available and what is missing |
| Insufficient | Explain why a supported conclusion cannot be made |
| Stale | Show time basis and avoid current-state wording |
| Conflicting | Preserve conflict and offer inspection/correction |
| Permission denied | Explain that the data cannot be used for this purpose |
| Permission unknown | Fail closed and do not display protected data/result |
| Consent withdrawn | Show the effective permission state and scope |
| Pending withdrawal request | Do not imply effectiveness until the fence is committed |
| Withdrawal effective / reconciliation pending | State that future protected processing is blocked; prior attempt reconciliation remains pending |
| Source invalidated | Stop serving dependent result as currently eligible |
| Provider/solver unavailable | Do not invent a result or silently downgrade privacy |
| Pending review | Make clear that a proposal is not a decision |
| Action pending | Distinguish requested/accepted from completed |
| Action outcome unknown | Preserve unknown and avoid duplicate execution |
| Completed | State exactly which operation completed; do not imply unrelated steps completed |
| Error | Explain failure and safe next step without exposing sensitive internals |

## 13. Accessibility requirements

HOS-002 proposes WCAG 2.2 Level AA as a target for applicable web interfaces. This target remains subject to explicit scope and validation planning.

The detailed design must address:
- semantic headings, landmarks, and control labels;
- keyboard navigation and visible focus;
- screen-reader announcement of dynamic loading, result, and error states;
- text contrast and non-color-only status indicators;
- scalable text and reflow at narrow widths;
- meaningful alternative text for informative graphics;
- accessible tables/charts or equivalent text summaries;
- touch target size and spacing;
- reduced-motion preferences;
- clear validation errors and recovery guidance;
- accessible confirmation and cancellation dialogs.

No WCAG conformance is claimed until the selected scope is tested and evidence is recorded.

## 14. Responsive behavior

Define and test:
- mobile-first priority for primary tasks;
- tablet adaptation for evidence details and comparisons;
- desktop information density without hiding uncertainty;
- responsive charts/tables with text alternatives;
- keyboard, touch, and pointer behavior;
- narrow-width wrapping for long evidence labels and consent text;
- safe scroll/focus behavior for sheets, dialogs, and expanded details.

Responsive design must preserve functionality and meaning, not merely shrink a desktop layout.

## 15. Localization and content design

- UX content must preserve the semantic differences defined in HOS-003/HOS-005.
- Translation must not turn an interpretation into a fact, a proposal into an instruction, or withdrawal into deletion.
- Consent text must be reviewed for legal and product accuracy in each supported locale.
- Dates, time zones, units, number formats, and currencies must follow explicit locale and source semantics.
- Text expansion, right-to-left layout, mixed-direction identifiers, and accessibility labels must be tested.
- Provider names, retention claims, and legal terms must match the current approved policy and verified configuration.
- Avoid idioms that create shame, pressure, or a fixed identity label.

## 16. Usability validation plan

Validation must use representative users and task scenarios, not internal team preference alone.

Required task families:
1. Distinguish a user declaration from a system interpretation.
2. Inspect evidence and identify its period and limitations.
3. Understand why a proposal appeared.
4. Reject or defer a proposal without unintended commitment.
5. Correct a source or challenge an interpretation.
6. Understand an OR infeasible/insufficient result.
7. Withdraw a permission and understand the pending-reconciliation state.
8. Distinguish withdrawal from deletion.
9. Identify whether an action was selected, executed, or completed.
10. Complete core tasks using keyboard and assistive technology.

Before formal testing, define:
- participant profile and recruitment rationale;
- task script and success criteria;
- completion/error/time measures;
- comprehension questions for evidence, uncertainty, consent, and decision states;
- accessibility scope and test tools;
- severity classification for usability findings;
- remediation owner and retest requirement.

No usability test, accessibility audit, or user outcome is claimed by this document.

## 17. UX acceptance criteria

HOS-008 is ready for owner review only when:

- [ ] Navigation is derived from validated user tasks and existing capability reuse.
- [ ] The seven conceptual domains and six operational layers are not treated as mandatory menu destinations.
- [ ] Core journeys A–G are represented in the screen/task inventory.
- [ ] Every analytical result distinguishes source declaration from derived observation/pattern/interpretation.
- [ ] Evidence period, source summary, method limitations, and eligibility are understandable.
- [ ] Unknown, insufficient, stale, conflicting, unavailable, invalidated, partial, and failed states are specified.
- [ ] No unsupported numerical confidence indicator is introduced.
- [ ] Proposal, review, Human Decision, Selected Step, Action, and Outcome are distinct.
- [ ] No persistent decision is created without explicit user action.
- [ ] Rejection and deferral do not produce shame, pressure, or negative identity framing.
- [ ] Withdrawal acknowledgement follows authoritative fence commitment.
- [ ] Effective withdrawal is distinct from pending reconciliation of prior egress.
- [ ] Deletion is explained separately and no unsupported deletion/recall promise is made.
- [ ] OR solver states and trade-offs are accurately presented.
- [ ] Accessibility target, scope, and test plan are defined; no conformance claim is made without evidence.
- [ ] Responsive and localization requirements are testable.
- [ ] Usability validation tasks, metrics, and remediation process are defined.
- [ ] Existing TEC Life screens and components are audited before new destinations are approved.

## 18. Dependencies and handoffs

| Document | HOS-008 dependency / handoff |
|---|---|
| HOS-002 — System Inventory & UX Requirements | Existing surfaces, product boundaries, baseline UX principles |
| HOS-003 — Domain Model & Ontology | Semantic labels and information-class distinctions |
| HOS-004 — Evidence & Provenance | Evidence display, uncertainty, invalidation, pending egress reconciliation |
| HOS-005 — Human Development Lifecycle | Journey and transition semantics |
| HOS-006 — Engines Architecture | Capability outputs and failure states |
| HOS-007 — Operations Research | Mathematical result statuses, assumptions, and trade-offs |
| HOS-009 — Privacy, Consent & Governance | Permission wording, withdrawal, deletion, retention, and user rights |
| HOS-010 — System Integration & API Contracts | Loading, pending, timeout, cancellation, reconciliation, and error states |
| HOS-011 — Architecture Decision Records | Records material UX architecture decisions; HOS-008 owns UX acceptance criteria and usability methods, while HOS-012 governs release evidence |

## 19. Unresolved decisions

| ID | Decision | Why unresolved | Owner / next step |
|---|---|---|---|
| UX-01 | Final navigation model and screen grouping | Requires existing screen audit and user research | Product/design owner |
| UX-02 | Exact user-facing terminology for each semantic class | Requires content and localization review | Product/content owner |
| UX-03 | Which evidence details are primary versus progressive disclosure | Requires usability testing | Design/research |
| UX-04 | Exact consent text per purpose/provider/locale | Depends on HOS-009 and legal review | Privacy/product owner |
| UX-05 | Withdrawal pending/failure wording | Must match actual fence/authority behavior | HOS-009/HOS-010 owners |
| UX-06 | Deletion journey scope and completion evidence | Depends on verified service/processor behavior | HOS-009 and service owners |
| UX-07 | Accessibility standard scope and audit method | HOS-002 proposes WCAG 2.2 AA; scope not finalized | Accessibility owner |
| UX-08 | Supported device/browser matrix and breakpoints | Product support policy not specified here | Product/design owner |
| UX-09 | Usability participant profiles and thresholds | Requires research plan and target users | Research owner |
| UX-10 | Chart/table patterns for OR comparisons | Depends on selected first OR use case | HOS-007/design |

## 20. Risks and mitigations

| Risk | Consequence | Mitigation |
|---|---|---|
| Internal architecture exposed as navigation | High cognitive load and duplicate destinations | Task-oriented information architecture |
| Interpretation shown as fact | User misunderstanding and loss of trust | Persistent semantic labels and evidence access |
| Uncertainty hidden | Unsupported confidence | Explicit uncertainty states |
| Proposal treated as commitment | Loss of user agency | Explicit choice and separate action authorization |
| Withdrawal UI waits for reconciliation | User control is delayed | Acknowledge after fence; reconciliation shown separately |
| Deletion promise exceeds actual behavior | Misleading privacy assurance | Evidence-bound wording and verified completion states |
| Solver failure shown as recommendation | False mathematical authority | Explicit solver-state mapping |
| Accessibility treated as visual checklist | Exclusion and non-conformance | Task-based assistive-technology testing |
| New screens duplicate existing Life features | Fragmented product | Existing-screen audit and reuse-first review |

## 21. Approval record

**Document:** HOS-008  
**Version:** 0.3  
**Status:** DRAFT — FOR ARCHITECTURAL REVIEW  
**Governance State:** Pending Explicit Owner Approval  
**Implementation Authorization:** None

- [ ] Information architecture and user-task journeys accepted.
- [ ] Evidence, uncertainty, and proposal/decision presentation accepted.
- [ ] Consent, withdrawal, deletion, and pending-reconciliation UX accepted.
- [ ] OR result-state presentation accepted.
- [ ] Accessibility, responsive, localization, and usability requirements accepted.
- [ ] Screen inventory and open decisions reviewed.
- [ ] HOS-011 decision-record handoff and HOS-012 verification-evidence handoff accepted.

**Authorization boundary:** Approval of HOS-008 accepts a detailed UX/UI architecture specification only. It does not authorize visual implementation, frontend changes, new navigation, backend/API/schema changes, provider changes, deployment, or TECO changes. Any implementation requires separate design approval, technical specification, and explicit authorization.


## Source baseline correction — 2026-12-09

The HOS-007, HOS-009, and HOS-010 source baseline references are corrected to current v0.4, v0.3, and v0.5 respectively; no UX behavior or interaction requirement is changed.
This is a non-normative reference correction under HOS-012 cross-document reference consistency; it does not approve the upstream documents or authorize implementation.
