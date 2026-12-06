# TEC Life — Human Operating System: Product Vision & Problem State Design — Draft v0.1 (6 Dec 2026)

> **Truth State:** **[Future Vision]** for the vision; **[Planned State]** for the design. Nothing here is built.
>
> **Governance State:** **[Draft]**, for the reviewer's review only. The three things below do not change before
> the owner approves:
> - the UX;
> - the code;
> - the charter (C-106).
>
> **Verification:** **[Code Verified]** for every row marked *Existing* in §4. Each cites the file it was read in, on
> `main` on 6 Dec (tec-core-backend `93bc2b1a`, Tec-Life `main`). Everything else is **[Assumed]**.
>
> **Where it comes from:**
> - the owner's direction in conversation (6 Dec): the person as a machine whose processor and software Life
>   upgrades; «النسخة الجديدة من الإنسان»; one magic button and a second one that brings people back by their own
>   choice;
> - the assistant's proposal;
> - the reviewer's five notes, which are folded in here.
>
> **What it continues:**
> - `audits/LIFE_MEMORY_AND_HUMAN_BUILDING_2026-10-23.md` (memory → engine → future; «أنا بتغيّر»);
> - `audits/LIFE_FOUNDATIONAL_HUMAN_REFERENCE_v0.1_2026-10-17.md`.
>
> It proposes; it does not amend C-106. No `C-NN` is assigned here: a human assigns numbers.

---

## 0. The governing principle

> **Life does not make a new version of you. Life helps you make it yourself.**
> لايف مبيعملش منك نسخة جديدة. لايف بيساعدك تعملها بنفسك.

The machine is the **language** of the product; the person is the **owner of the machine**. Every rule below follows
from that sentence. Life proposes and the person chooses. Life records what the person did. It never rates who they
are.

## 1. The vision

**TEC Life = the Human Operating System. «النسخة الجديدة من الإنسان».**

> مفيش استثمار أغلى من إنك تستثمر في نفسك.
> The most valuable asset you will ever invest in is yourself.

Life treats a person's abilities, knowledge and habits as something that can be updated, step by step, the way a
system is updated. The point is not that a person is a machine without feelings. It is that every ability can grow,
and growth can be seen.

**Success is measured outside the app.** Life succeeds when the person changes something in their life, not when
they open Life more often. A return to Life must come from value the person feels, never from guilt.

## 2. The machine map — one model over what Life already has

| In the machine | In the person | In Life today (§4 has the evidence) |
|---|---|---|
| Processor | thinking, focus, decisions | the conversation and its understanding step |
| Software | skills, knowledge, habits | skills (a ladder, no score) · the step on each kept summary |
| Memory | what was learned and tried | «رحلتي» — the kept summaries and their memory fields |
| Firmware | values, the «why» | the `reason` field of a summary |
| Battery | energy, rest, sleep | **not built**: only the feelings at the start and end of a conversation (one of them is «متعب») |
| Bugs | patterns that keep stopping them | C2 «Patterns in your days» · the `triggers` field · C1 «progress stopped» |
| Antivirus | protection from scams and rushed decisions | the scam check in Life's coach; the decision guidance inside Life's coach (R-047) — an internal instruction, not a card shown in the app |

The battery belongs in the map on purpose. A machine that runs without charging fails, so the metaphor stays
healthy: rest is part of the update, not a pause from it.

## 3. The design

### 3.1 The magic button — «حدّث نفسك» ⚡ (UPDATE MYSELF)

It lives on **Today**. There are four tabs and no fifth (the owner's decision, C-02 row 37). It opens a flow of five
screens:

| # | Screen | What happens | Rule |
|---|---|---|---|
| 1 | **فحص النظام** (scan, ~30 s) | three short questions: energy, focus, what is on your mind | answers are the person's own; nothing inferred is shown as theirs |
| 2 | **تحديثات متاحة** (available updates) | the updates Life can **support with evidence** from the person's own records (§3.3) | **at most three, and fewer when the evidence is thin.** Never filled to make three. With no evidence: say so, and offer a conversation as the scan |
| 3 | **ثبّت** (install) | **the person chooses** one and taps «ثبّت» | Life never installs on its own (R-047: Life never picks a path of a person's life) |
| 4 | **جاري التثبيت** (installing) | the step is done in their life, over days | progress is real (§3.5) |
| 5 | **تم التحديث ✓** (updated) | recorded with the evidence the person gave | it is "verified" only by the rule in §3.4 |

### 3.2 The cycle — SCAN → IDENTIFY → UPGRADE → VERIFY → EVOLVE

| Stage | Meaning | Mapped to |
|---|---|---|
| SCAN | where am I now | screen 1, and the conversation |
| IDENTIFY | which update matters now | screen 2: **Available Updates** (§5.2), built on what the Problem State of each conversation understood (§5.1) |
| UPGRADE | do the step | screens 3–4; the step and its daily answer |
| VERIFY | did it really change | the "before and after" measure; step days on separate days (§3.4) |
| EVOLVE | what is next | the weekly and monthly reviews; «لسه مفيدة؟» on their words |

### 3.3 An available update — what it must show

Each update on screen 2 carries five things:
- **what** — the area, in the person's words when they exist;
- **why** — the records it rests on, each with its date and source, as C1 «how do we know» already shows;
- **the evidence** — how many separate days it was seen on;
- **what is unknown** — said plainly;
- **a first step**, which the person can edit.

**Confidence is never a number.** The Observation Contract (C0, Tec-Life #135) has no numeric confidence. Life says
"seen on 4 separate days" or "not enough to say". This is the reviewer's note 2, kept inside C0: **unknown is never
evidence for.**

### 3.4 The version — «إنت v1.7»

Three things are kept apart (reviewer's note 3):

| Element | What it is | What it is **not** |
|---|---|---|
| **Version number** | the count of **completed and evidenced** updates; a history index | a rating of the person; v2.0 is not "better" than v1.7 as a human |
| **Changelog** (سجل التحديثات) | what changed, in the person's words, dated | a performance review |
| **Current state** | what needs work now (§5.2) | a verdict |

**Rules:**
- **The version never goes down — while the records it rests on are kept.** A month away leaves v1.7. There is no
  streak to break and nothing taken back.
- **Withdrawing JOURNEY is the one exception** (review of #291). Turning JOURNEY off deletes the journey, and the
  version and the Changelog are derived from it, so they go too. Turning JOURNEY on again starts a new record at
  v1.0. Life keeps no number derived from data it deleted: keeping one would need its own, explicit privacy decision,
  and none is made here.
- An update counts toward the version only when it is **evidenced**. Two candidate definitions, for the reviewer to
  choose from (§8):
  - (a) the step answered «عملتها» on ≥ N separate days;
  - (b) a "before and after" measure with a follow-up recorded.

  Either way, the person's own answer is the evidence, never a model's guess.
- **«رحلتي» becomes the Changelog:** «v1.7 — تثبيت: النوم قبل 12 · 5 أيام من 7». The «أنا أتغيّر» card in Me
  already holds the person's own sentence about who they are becoming. It is the natural home of the version line.

### 3.5 The helper button — «تحديث قيد التثبيت — كمّل» 🔄 (CONTINUE MY UPDATE)

It shows only when an update the person chose is still open. The pull comes from **their own unfinished choice**, not
from notifications or guilt.

- **The progress bar is real** (reviewer's note 4). It is days answered out of days planned, from the daily step
  answers («يومين من 5»). It is never a made-up percentage.
- **«التحديث الجاي جاهز»:** after one finishes, the next available update shows its title only. If nothing is
  evidenced, nothing is shown.
- **A small update (~2 min)** counts toward the big one **only when it is a step of that update's plan**. Otherwise it
  is its own small update.
- **Reminders** are only at the time the person sets, under the existing CHECKIN consent, and stop with one tap. No
  reminder is sent without that consent: absence is a NO.

## 4. Existing · Proposed · Not implemented — with evidence

| Part | Status | Evidence (read 6 Dec) |
|---|---|---|
| Four tabs: Today · My goals · Lens · Me | **Existing** | `Tec-Life/src/app/app/redesign/{today,goals,mirror,me}/` |
| The conversation + an understanding step | **Existing** | `tec-core-backend/tec-ai-service/src/modules/life-talk/understand.ts`, `…/life-talk/life-talk.controller.ts` |
| After the person agrees to a step, Life may propose ONE thing to keep — a goal with its steps, or a skill; written only on the person's tap | **Existing** | `tec-core-backend/tec-ai-service/src/modules/life-talk/proposal.ts`; `Tec-Life/src/app/app/components/ProposalCard.tsx` («nothing is written without the tap») |
| Kept summaries with memory fields (tried · helped · triggers · reason · practice · words) | **Existing** | `tec-core-backend/tec-life-service/src/modules/life/life.service.ts` (`EDITABLE_FIELDS`); `tec-core-backend/tec-life-service/prisma/schema.prisma` (`LifeJourneyEntry`) |
| Feelings at the start and end (calm … tired, anxious …), chosen by the person | **Existing** | `tec-core-backend/tec-life-service/prisma/schema.prisma` (`enum LifeFeeling`) |
| Daily step answers (done / partly / not yet) | **Existing** | `tec-core-backend/tec-life-service/src/modules/life/step-days.ts`; `…/prisma/schema.prisma` (`LifeStepDay`) |
| A step reminder after 3 days with no answer, stale after 30 | **Existing** (CHECKIN) | `tec-core-backend/tec-life-service/src/modules/life/step-days.ts` (`NUDGE_AFTER_DAYS = 3`, `NUDGE_MAX_AGE_DAYS = 30`); `…/modules/life/checkin.sweeper.ts` |
| Weekly check-in, one alert a week · monthly review | **Existing** (CHECKIN) | `tec-core-backend/tec-life-service/src/modules/life/checkin.ts`, `…/modules/life/review.ts` |
| "Before and after" measure on a step (a value before, a follow-up later) — separate from the daily answer | **Existing** | `tec-core-backend/tec-life-service/src/modules/life/life.service.ts` (`setJourneyMeasure` / `setJourneyFollowup`); `…/prisma/schema.prisma` (`enum LifeFollowupStatus`) |
| Goal measurement beyond π | **Existing** (in production) | `tec-core-backend/tec-life-service/src/modules/life/measures.ts`; session-69 §35 |
| Skills as a ladder, never a score | **Existing** | `tec-core-backend/tec-life-service/prisma/schema.prisma` (`enum LifeSkillLevel`, LEARNING → EXPERT) |
| C1 «progress stopped» · C2 «Patterns in your days» | **Existing** | `Tec-Life/src/lib/life/friction.ts`, `Tec-Life/src/app/app/redesign/FrictionNote.tsx`, `Tec-Life/src/app/app/redesign/mirror/PatternsCard.tsx`; `tec-core-backend/tec-life-service/src/modules/life/patterns.ts` |
| «لسه مفيدة؟» on their words (B2) | **Existing** | `tec-core-backend/tec-life-service/src/modules/life/life.service.ts` (`setMemoryAnswer`); `Tec-Life/src/app/app/redesign/today/TodayView.tsx` (the answer) · `Tec-Life/src/app/app/redesign/me/MeWords.tsx` (the settings) |
| «أنا أتغيّر» — one sentence about who they are becoming | **Existing** | `tec-core-backend/tec-life-service/src/modules/life/life.service.ts` (`getSelf` / `setSelf`); `Tec-Life/src/app/app/components/Becoming.tsx`, shown in `Tec-Life/src/app/app/redesign/me/MeView.tsx` |
| The scam check in Life's coach | **Existing** | `tec-core-backend/tec-ai-service/src/modules/life-talk/scam.ts` |
| The decision guidance (R-047): an internal instruction card that tells the coach never to choose for the person — **not** a card shown in the app | **Existing** | `tec-core-backend/tec-ai-service/src/modules/life-talk/cards.ts` (`id: 'decision'`) |
| Consent applied on reads, writes under the person lock (JOURNEY · CONVERSATIONS) | **Existing** (6 Dec) | tec-core-backend #572; `tec-core-backend/tec-life-service/src/modules/life/life.service.ts` (`consentWrite`) |
| The buttons «حدّث نفسك» / «كمّل» | **Proposed** | — |
| The scan (three questions) | **Proposed** | — |
| The Problem State inside a conversation (§5.1) | **Proposed — not implemented** | baseline §7 (KB #290, not merged): the next item after privacy; today the plan is computed before the understanding step (`tec-core-backend/tec-ai-service/src/modules/life-talk/life-talk.controller.ts`, lines 389 and 408) |
| Available Updates across a person's records (§5.2) | **Proposed — not implemented** | — |
| Version number · Changelog view | **Proposed — not implemented** | — |
| Battery (energy as its own signal) | **Not implemented** | only the feelings above |

A concept in this design is **not** evidence that a function exists. Only the rows marked *Existing* are.

## 5. Two layers: the Problem State (in a conversation) and Available Updates (across a person's records)

**Corrected on review (6 Dec).** v0.1 made the baseline's *Problem State* the engine of screen 2. The baseline
(`audits/LIFE_ENGINEERING_BASELINE_2026-12-05.md` §7, KB #290) defines it inside **one conversation**. They are two
layers:

```
the current conversation
  → Problem State: the problem · the constraints, numbers and budget · what was tried · the blockers ·
                   what is unknown · the outcome wanted
  → understanding that shapes the plan          (before planReply, not after it)
  → the plan and the steps
  → kept only on the person's tap, under its consent
  → kept summaries
  → Available Updates: the updates proposed across the person's records (screen 2)
```

### 5.1 Layer 1 — the Problem State, inside a conversation

What Life needs to understand the problem **before** it plans the reply:
- the problem, and the outcome the person wants;
- the constraints, the numbers and the budget they stated;
- what they already tried;
- the blockers;
- what is not known.

**Today** (read 6 Dec; tec-core-backend `tec-ai-service/src/modules/life-talk/life-talk.controller.ts`), the order is
the other way round. The plan (`planReply`, line 389) is computed **before** the understanding step (`understand`,
line 408), so understanding cannot shape it. The baseline asks for that order to be revisited.

**It must keep** what the person stated:
- explicit constraints. The open finding: «2 million» was not kept, and a 3-million split followed;
- no extra model call unless it is justified and measured. The baseline prefers deterministic context assembly first.

**It cannot recover what never reached the model.** Before a message leaves for the model, `minimise`
(`tec-core-backend/tec-ai-service/src/modules/life-talk/minimise.ts`) replaces any run of 6+ digits with `[NUMBER]`.
So «معايا 2000000 جنيه» reaches the model as «معايا [NUMBER] جنيه». Whether amounts may pass is a **separate privacy
decision**, analysed for the reviewer on its own. It is not changed by this design.

### 5.2 Layer 2 — Available Updates, across a person's records

The engine of screen 2. Its job: from the person's own **kept** records — the summaries that layer 1 helped
produce, and what follows them — find what keeps coming back and is still open, and turn it into at most three
evidenced updates.

**Inputs, each with its consent and where that consent is enforced today:**

| Input | Consent | Enforced by (6 Dec) |
|---|---|---|
| The kept summaries (`problem`, `triggers`, `tried`, `helped`) | JOURNEY | the service: `listJourney` reads nothing with JOURNEY off (tec-core-backend #572) |
| The daily step answers | JOURNEY | the service: read with the summaries in `listJourney` (#572), or in `getPatternDays` (below) |
| C2 patterns | DISCOVERIES **and** JOURNEY | the service: `getPatternDays` refuses unless both are on (403 `DISCOVERIES_OFF`, then `JOURNEY_OFF`), in one REPEATABLE READ transaction, never a partial list — C2's own check, not #572 |
| C1 friction | none of its own | computed in Tec-Life (`Tec-Life/src/lib/life/friction.ts`) from the goals and the journey reads above; its journey inputs are empty with JOURNEY off |
| The goals and their progress | **none** — goals are self-declared, not consent-gated | `listGoals` reads them for their owner only |

Available Updates add no read path of their own; if they ever do, that path needs its own consent check in the
service.

**Output, per update:** the five things of §3.3. It holds no text of a conversation that was not kept.

### 5.3 What neither layer may do

- choose for the person;
- rank people;
- store a conclusion the person never saw.

The deferred planning study (`audits/LIFE_PLANNING_OR_STUDY_DEFERRED_2026-12-03.md`) stays deferred. A weekly
optimised plan is **not** part of this design.

## 6. Privacy, consent and choice

- **No update without the person's tap.** Life proposes; it never installs.
- Every input respects its consent. With a consent off, the updates built on it disappear, as the reads now enforce.
- The version and the Changelog come from kept records only. Turning JOURNEY off deletes them with the journey, and
  a new record starts if it is turned on again (§3.4). No number derived from deleted data is kept.
- Reminders only under CHECKIN, at the person's time, and they stop with one tap.
- No religious discourse is shown, and no inner truth is measured (the Foundational Reference, §1).

## 7. Risks

| Risk | Why it matters | Mitigation in this design |
|---|---|---|
| "Upgrade / new version" read as "the current you is defective" | Life speaks to people in hard moments; a support message exists for a heavy load | the governing principle (§0); the version never drops while the journey is kept (§3.4); the wording is tested in Arabic and the 12 languages before launch |
| The version read as a score of the person | contradicts "no score" and the Foundational Reference | a history index only (§3.4); never compared between people; never shown to others |
| Three updates invented to fill a screen | unknown treated as evidence | at most three, fewer when thin, none when there is nothing (§3.3) |
| The "force them back" goal drifts into dark patterns | trust; Pi Browser users; P6 | the pull is only the person's own open update; reminders consented and stoppable (§3.5) |
| Scope creep in Phase 0 | the reviewer's order | design only; built after approval, in small PRs |

## 8. Decisions needed

1. **The owner:** adopt §0–§1 as Life's Product Vision, and decide whether C-106 is amended (a human assigns any
   number).
2. **The owner:** the wording — «حدّث نفسك» / «كمّل تحديثك» / «إنت v1.7» / «النسخة الجديدة من الإنسان» — and
   whether "Upgrade" appears in any language.
3. **The reviewer:** what "an evidenced update" is (§3.4 a or b, and N).
4. **The reviewer:** the Problem State in a conversation (§5.1) and the inputs and output of Available Updates (§5.2); whether a model call is needed at all for either.
5. **The reviewer:** the scan's three questions, and whether «battery» becomes a recorded signal (a new consent? a new
   table?) or stays a question of the moment.
6. **The owner:** where the version shows: only in Me («أنا أتغيّر»), or on Today too.

Until these are decided: no UX change, no code, no deploy.
