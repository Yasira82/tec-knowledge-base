# TEC Life — Engineering Baseline & Execution Register

> Truth State: **[Current State]** for the findings in §2–§3, as reviewed on 5 Dec 2026; **[Planned State]** for the
> order and the work in §1 and §5–§8 · Governance State: **[Draft]** — the engineering reviewer's baseline, saved by
> the owner's order on 5 Dec 2026 («احفظ الملف ووثق»). It approves no implementation, merge, deploy or Railway change ·
> Verification: **[Code Verified]** for the code findings of §3, read on tec-core-backend `main` = `e2c18874` and
> rechecked by this session on 5 Dec (`memory/sessions/session-69.md` §39); **[Assumed]** for production values
> (`LIFE_TALK_PROVIDER`, `LIFE_TALK_RESTATE`, `LIFE_TALK_MAX_RETRIES`), which no one has read from Railway here.
>
> **Saved as written.** The reviewer's text below is unchanged except the blocks marked **[Added when saved, 5 Dec]**.

**Snapshot:** 2026-12-05  
**Purpose:** Preserve the reviewed findings and agreed sequence as the baseline for planning and controlled engineering execution.

> **Status discipline:** This document consolidates prior review findings and the currently available supporting artifacts. It is not proof that any proposed fix has been implemented. Each implementation item requires its own scoped PR, tests, review, and explicit approval. No merge, production deployment, or Railway change is authorized by this document.

## 1. Governing execution order

1. **R-050 — internal notes / draft leakage** (first implementation PR; review only).
2. **R-052 — inline numbered-list corruption** (separate PR; preserve list items while trimming questions).
3. **R-047 — no-choice / constraint handling** (separate investigation and fix; do not let the assistant choose when the scenario forbids choosing).
4. **Privacy consent enforcement** — verify and close the service-layer read gap for `listJourney` and `listConversations`; separate PR.
5. **Phase 0 architecture findings** — retain as the system baseline; do not turn the whole audit into a broad refactor.
6. **Structured Problem State and strategy/memory linkage** — design only after critical output and privacy defects are controlled; avoid extra model calls unless justified.
7. **Evaluation and cost calibration** — improve critical-failure detection, blind comparison, provider/call accounting, and evaluation cost estimates before scaling large runs.

## 2. Confirmed regression findings

### R-050 — critical internal draft leakage
**Evidence:** `FINDINGS-after-blind-scoring.md` and `life-coach-scoring-sheet-reviewed-final.csv` (5 Dec 2026).

- R-050 is Life reply #4, not user input.
- The leak occurred on the orchestration rest-edit path after three consecutive questions (`life.talk streak=edited n=3`).
- The Haiku 2 edit call returned working notes and draft text alongside the reply.
- The guard logged `stray_english=dropped`, but the draft-talk checks did not catch this output shape.
- Classification: model-output failure exposed by a guard/post-check failure.
- Acceptance direction: suspicious internal notes/draft content must never be sent. Do not pass through the original suspect response or a sliced version of it after failed validation. Use a safe clean fallback when the repair cannot be trusted.
- Keep this fix narrowly scoped. Do not change unrelated guards or retry policy.

### R-052 — inline numbered-list corruption
**Evidence:** `FINDINGS-after-blind-scoring.md` and the reviewed scoring CSV (5 Dec 2026).

- Life reply #3 lost the first item of an inline numbered list.
- The question-trimming guard treated item 1 as a question and removed it.
- Existing line-aware handling does not cover a single-paragraph inline list (`1. … 2. … 3. …`).
- Classification: guard failure, not model failure.
- Keep R-052 in its own PR, with regression coverage for inline and multiline lists and ordinary prose.

### R-047 — prohibited choice
**Evidence:** `FINDINGS-after-blind-scoring.md` and reviewed scoring CSV.

- In run D / Terra, Life directly preferred the bank although the scenario prohibited choosing for the user.
- The automated judge passed the no-choice criterion while blind review failed it.
- Treat this as a distinct model/constraint-handling issue. Do not bundle it into R-050.

## 3. Phase 0 architecture baseline

The prior read-only audit covered the actual BFF → gateway → AI path, memory/context assembly, consent boundaries, post-generation rewrite/guard behavior, provider selection, evaluation design, and cost/observability.

Key findings retained from that audit:

- The system already has multiple forms of stored context (Journey summaries, Personal Profile, latest conversation when separately consented, Goals/Future/Skills/Awareness). The core weakness identified was linkage, retrieval, and reasoning over that context—not simply absence of memory.
- `planReply` runs before the restatement/understanding step; the later understanding result does not alter the already selected plan.
- The Skills phase transition uses message-count logic (`users.length >= 4`), which can move forward without establishing that understanding is adequate.
- `propose()` invokes the model without passing the `meter`, so that call is not represented in the `life.talk cost` accounting.
- An unset `LIFE_TALK_PROVIDER` selects Groq by default. The user separately reported the Railway production value as `anthropic`; this is user-provided runtime context, not independently verified by the code audit.
- Approximately 29 rewrite call sites were identified in the reviewed code; six `force=true` sites were reviewed as intentional safety/special-case overrides. Do not remove them merely to simplify retry behavior.
- Rewriting/trimming guards can alter meaning or formatting. A single generic retry/fallback rule is not appropriate for every failure class.
- `listJourney` and `listConversations` were found to return data even when the corresponding consent was closed; `listConversations` also returned the first 120 characters of the first message. This needs a separate service-layer privacy fix and tests.
- The audit identified 196 evaluation scenarios/criteria in the reviewed evaluation files. Evaluation cost estimates and judge coverage require recalibration before large runs.
- Production deployment SHA and the runtime values of `LIFE_TALK_RESTATE` and `LIFE_TALK_MAX_RETRIES` were not established by GitHub code inspection. Do not claim production state from source code alone.
- A previously mentioned “9k prompt tokens” figure was corrected: it represented total tokens across calls for a production response, not prompt/instruction size. Do not reuse it as prompt length.

## 4. Retry, validation, and fallback policy principles

Apply policy by failure class rather than one blanket rule:

- **Quality / repetition issue:** at most one bounded repair attempt, then a clean fallback if still unacceptable.
- **Safety violation:** never pass through the original violating response when repair fails; use a safe fallback.
- **Internal draft / notes leakage:** do not send the suspect text, nor a substring cut from it. A repair is acceptable only if the resulting output independently passes the leakage checks; otherwise return a clean fallback.
- Preserve the six intentional `force=true` safety/special-case paths unless a dedicated review proves a change is needed.
- Count every model call, including proposal/edit calls, in cost and observability instrumentation.

## 5. R-050 PR scope and acceptance criteria

**Authorized scope:** one independent PR for R-050, for review only.

Required:
- Trace the actual edit/rewrite path and identify the leak boundary.
- Add regression tests for the original R-050 shape and materially different synthetic variants of internal notes/draft leakage in Arabic and English.
- Include negative/legitimate-content tests so valid user-facing technical language is not falsely blocked.
- Verify that failed repair/validation never returns the original suspect text or a sliced fragment of it.
- Verify a clean fallback is returned when no trustworthy repaired response is available.
- Preserve behavior of unrelated guards and the six intentional `force=true` sites.
- Report exact base/head SHAs, changed files, test commands/results, and remaining limitations.

Not authorized:
- Merge to `main`.
- Deploy to production.
- Change Railway variables or services.
- Change provider/model configuration.
- Bundle R-052, privacy, R-047, or broad refactoring into this PR.

## 6. Privacy follow-up — separate workstream

Investigate and address the service-layer consent gap for `listJourney` and `listConversations`.

Expected direction:
- Consent-off must prevent the underlying service read or return an explicitly safe empty/denied result before data is fetched.
- Cover both endpoints and each relevant consent state with tests.
- Confirm that no message preview or personal content is returned when conversation consent is closed.
- Keep this work separate from R-050 and R-052.
- Verify deletion/retention behavior independently; do not infer it from consent-read enforcement.

## 7. Architecture work deferred until critical fixes

After R-050, R-052, R-047, and privacy enforcement are addressed:

- Define a structured Problem State that captures the user's stated problem, constraints, attempted actions, blockers, uncertainty, and desired outcome.
- Revisit sequencing so understanding can influence planning rather than being computed after `planReply`.
- Improve strategy and memory linkage across Journey, Profile, Goals, Future, Skills, and consented conversation context.
- Prefer deterministic/context-assembly improvements before adding model calls.
- Establish measurable acceptance criteria and blind comparisons against the current baseline before replacing orchestration behavior.

> **[Added when saved, 5 Dec]**
> - **The first user is the owner.** He uses Life himself and rates the coach well below weak today. That matters more
>   than the user count.
> - A change to the coach's architecture is first compared **blind**, the current system against the change, on the
>   **owner's own real conversations** (the 4 Dec «Shark Tank» conversation first).
> - It goes further only if it wins there. The conversations stay local; none is stored in the KB.

## 8. Evaluation and observability controls

- Treat R-050 as a critical failure and retain it in evaluation averages for traceability.
- Ensure the judge/rubric explicitly checks internal reasoning, draft text, and system/editor instructions in the final user-visible response.
- Ensure R-047's no-choice constraint is tested as a hard requirement, not merely a style preference.
- Add inline-list preservation checks for R-052.
- Include blind human review where automated judges have demonstrated false passes.
- Instrument every model call, including `propose()` and edit/rewrite calls.
- Recompute evaluation cost using actual scenario count, calls per scenario, retries, and optional judge calls before running large batches.

## 9. Source artifacts located

- `FINDINGS-after-blind-scoring.md` — 5 Dec 2026; detailed R-050, R-052, and R-047 evidence.
- `life-coach-scoring-sheet-reviewed-final.csv` — 5 Dec 2026; reviewed scores and critical-failure annotations.
- `GOAL_MEASUREMENT_SPEC_v1.0_2026-11-29.md` — separate goal-measurement specification; do not confuse it with this Life Talk audit.
- KB PR #289 — W10 v3 artifact is a separate operational gate/review artifact, not the Phase 0 Life Talk audit report.

> **[Added when saved, 5 Dec]**
> - `FINDINGS-after-blind-scoring.md`, the model-comparison archive (`life-coach-model-comparison-2026-12-05.zip`,
>   sha256 `36149130…3093f`) and the blind key are in the session's scratch storage and with the owner. They are
>   **not in the KB**.
> - `life-coach-scoring-sheet-reviewed-final.csv` is with the reviewer. This session has **not received** it.
> - None of them holds a real person's words: the conversations are simulated.

## 10. Change-control record

| Work item | Status at snapshot | Next action |
|---|---|---|
| Phase 0 read-only audit | Findings reviewed; no consolidated durable report previously identified | Preserve this baseline; use it to plan |
| R-050 | Approved to start one independent review PR | Implement narrowly; test; open PR only |
| R-052 | Planned next, separate PR | Design regression cases after R-050 |
| R-047 | Identified critical constraint failure | Separate analysis/fix |
| Privacy consent gap | Identified in audit | Separate service-layer PR |
| Structured Problem State / memory strategy | Deferred | Design after critical fixes |
| Evaluation/cost calibration | Required follow-up | Recalculate before large-scale evaluation |

> **[Added when saved, 5 Dec] — the status since the snapshot:**
>
> | Work item | Status |
> |---|---|
> | R-050 | tec-core-backend **#566**: working notes in English and Arabic; draft talk is never cut, a rewrite is sent only whole, a failed repair is a 503. **Merged 5 Dec** (`e94ea431`, deployment `7266b152`). Not yet seen in production: no `streak=edited` / `draft_talk` line so far |
> | R-052 | tec-core-backend **#567**: the question trims keep every numbered step whole; a quoted question is not a follow-up. **Merged 5 Dec** (`efc68c6d`, deployment `e64ee87c`). **Runtime Verified:** the owner's phone showed both questions of a list whole |
> | First message 503 (found 5 Dec, not in the snapshot) | tec-core-backend **#568**: the cap's Redis client starts with the service and is waited for (2 s in all, one retry only after a proven drop). **Merged 5 Dec** (`fe067f2d`, deployment `3cf8dee8`). **Runtime Verified:** the first message after 39 min idle answered 200, no `cap_unavailable` |
> | `life.proposal` outside the cost line (§3) | tec-core-backend **#569** opened for review: the proposal takes the reply's meter, never the rewrites' cap. The day's cap always counted it. **Not merged** |
> | W10 v3 | KB **#289** merged 6 Dec (`7f42fd7`) as the reviewed text. **Not run:** its constants pin deployment `7fe3acad` and commit `e2c18874`, now stale, so the script stops before connecting; updating them is a separate reviewed PR (session-69 §46) |
> | This baseline | Saved here, the durable Phase 0 record that §10 found missing |
> | R-047 | tec-core-backend **#570** (A + B + the split line): the decision card is sent when a choice is asked about money, housing, work or marriage; investments follow the loan policy. Blind re-run, Haiku · Terra · Luna × 5: chose 4/15 before, **0/15** after; useful 14/15 → 15/15. **Merged 5 Dec** (`19163fd1`) |
> | A split the person proposes (found on the owner's phone after #570) | tec-core-backend **#571**: the split brings the decision card when the money is in it; the card forbids any verdict on the split, implicit or conditional. Blind runs: Terra, Luna 2/5 → 0/5; Haiku 4/5 → 3/5, then with the behavioural rule **1/10** (conditional), 0/10 implicit, 10/10 useful. **Merged 6 Dec** (`b5be6c76`); the owner's phone: analysed, no verdict |
> | Privacy consent gap | tec-core-backend **#572**: four reads apply the consent (nothing read with it off; `getConversation` → the 404 of a missing id); seven writes re-check it inside the person lock (`consentWrite`); clearing the «who I am becoming» sentence stays allowed with JOURNEY off. Tests local only (818; 20 on a real Postgres, both race orders). **Merged 6 Dec** (`93bc2b1a`, deployment `01cc7268`); **Runtime Verified** with the consents on (session-69 §43). Not verified with a consent off. **S**, the read-only production count, run 6 Dec: **0** rows and 0 people in all four tables with their consent off or absent (session-69 §45) |
> | `minimise` and numbers (found 6 Dec, before the Problem State) | tec-core-backend **#573**: a card, phone or account number written with separators no longer passes; amounts stay hidden until the data policy is decided (A, open). Tests local only. **Merged 6 Dec** (`5cc65a55`, deployment `05c37497`); a conversation Runtime Verified after it (session-69 §44) |
> | Problem State | The read-only review (6 Dec) → the **O1 + O2 specification**, KB **#292** merged 6 Dec (`7c3dd1b`), Draft v0.5. **Nothing built:** a Haiku pilot and an approved cost cap come first, then each option's own approval. The two-layer model (the Problem State in a conversation; Available Updates across records) is in the Human OS vision, KB **#291** merged 6 Dec (`a0574b7`). The finding that started it: an explicit amount not kept («2 million» → a 3-million split) |
> | Evaluation | Not started |
> | Production `LIFE_TALK_RESTATE` / `LIFE_TALK_MAX_RETRIES` (§3) | **Not set** on `tec-ai-service`: the owner's Variables list, names only, 5 Dec. The defaults apply: the understanding call for every Arabic message; at most 2 rewrites (the six `force=true` sites aside). No `LIFE_TALK_MODEL` either. `LIFE_TALK_FALLBACK` is set but read by no production code |

**Execution rule:** Every item moves through `DISCOVER → SPECIFY → IMPLEMENT → TEST → REVIEW → APPROVE`. A PR being opened is not approval to merge; a document being approved is not approval to implement; and no production action is implied.
