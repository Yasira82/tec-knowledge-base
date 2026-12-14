# TEC Life — Life Intelligence: Mockup 2 and the engineering implementation plan (2026-11-28)

> Truth State: **[Planned State]** — except **C0, A1 and A2, built and deployed** (Tec-Life #135–#140, 28–29 Nov;
> `memory/sessions/session-69.md`).
> Governance State: **[Governance Approved]** for the design decisions and the execution order (owner,
> 2026-11-28) · **[Draft]** for everything else. **Approval to write code is given step by step** (C0, A1 and A2
> so far, §6); no backend change, migration, merge or deploy is approved by this file.
> Verification: **[Code Verified]** for every statement about what exists today — read on 2026-11-28 in
> tec-core-backend `main` (`e64ab24e`: tec-life-service schema, controller, service; tec-commerce-service
> payouts) and Tec-Life `main` (`0a00a38`: BFF routes, hooks, tests). No item is called "frontend only"
> unless that reading showed the API and the data already support it.
> Context: `memory/sessions/session-68.md` (the redesign and the study) · KB PR #240 · C-106 §5 (privacy).
> Mockup: <https://claude.ai/artifact/U1Fn7FjCWbihajm79ToZdK> (page «Mockup 2»; private to the owner).

**The principle (owner):** TEC Life does not tell a person how to live their life; it helps them discover
what their recorded life shows, understand it, and make better decisions.

## 1. Decisions (owner, 2026-11-28)

| Topic | Decision |
|---|---|
| Structure | Four tabs (Today · My goals · My mirror · Me); no fifth tab |
| Identity | Life Memory, Life Patterns and Life Friction are the core; the rest is built around them |
| Budget | In **Me**. My goals shows no money limit next to a goal until the person links them themselves (a real link) |
| Cash flow | In **My mirror › Month** only in Phase 1 (hidden under Week and 3 months) |
| Confidence | No numeric confidence. Show the number of records per group and whether the evidence suffices |
| Patterns minimum | **5 valid, independent days per group**; at that level the screen says «ملاحظة أولية» (a preliminary observation), never «a stable pattern»; groups defined the same way over the same period; association, never cause |
| Your words return | Off by default; the person turns it on in Me and can turn it off at any time; only the kinds of sentence they chose; obstacles off by default; never reworded; from the **same conversation** the stuck step came from; nothing shown from a stored copy once the conversation is deleted or consent withdrawn |
| Re-evaluation | Patterns: every 7 days, or sooner when enough new data arrives · Friction: on any change to the goal or step, and every 7 days · Memory: none (a record); the «still useful?» answer updates on reply. Every observation shows its last update and is never shown as fresh after it expires |
| Step-answer window | Extend beyond 14 days **before** Patterns launch fully; study ~30 days first — a starting point, not a final choice — after measuring the real distribution of answers |
| Evidence Graph | Backend deferred to its own ADR; an **Observation Contract** in the frontend now |
| Decision Replay | Phase 2; not imitated from current summaries |
| Obstacles in Memory | Collapsed by default; still in the filter; never deleted because they are collapsed |
| «Not now» on Friction | Removed from the first version; returns only with reliable backend storage and a chosen duration |

Also fixed by the owner: at most one Friction point on Today; nothing old shown as new; no Patterns without
enough evidence; no extra copy of the person's words kept for showing them again; Memory follows the current
deletion and privacy rules; **local tests passing never replace checking the effect in production.**

## 2. Facts from the code that the plan rests on

1. Step answers (`life_step_days`) are kept with no pruning; only the read returns the last 14 days
   (`STEP_DAYS_BACK`). A longer window is a **read change, no migration**.
2. Every progress move is logged with its date (`life_goal_progress.created_at`) but no endpoint returns
   it. «Progress stopped since…» needs an **endpoint, no migration**.
3. Consent is "absence is a no" (`LifeConsent`, enum `LifeDataCategory`). A new permission is a new enum
   value — a **migration**, safe: no one is granted anything they did not grant.
4. `life_preferences` takes **any key** (no allow-list) and is **served to TEC AI** through the context door
   when PREFERENCES is granted. The new Life Intelligence settings must not be kept there.
5. **Existing issue (not from this work):** `GET /commerce/payouts/mine` returns the last **200** payouts and
   the Life cash-flow BFF does not flag a cut list, so a seller with many payouts could see "in"
   understated without a warning.
6. The new work lands in the redesign only, which is switched on for the owner alone — every item can be
   checked in production on one account before anyone else sees it.

## 3. The Observation Contract (C0)

Every Patterns, Friction and Memory observation carries: `source_records` (openable) · `period` ·
`method` (in plain words) · `evidence_count` (independent days, not answers) · `evidence_status`
(`insufficient` | `preliminary`) · `generated_at` · `review_at`. On screen it is one line, «كيف عرفنا هذا؟»,
that opens. Friction is computed from live data on every load, so its last update is the load and a change
re-evaluates it at once.

## 4. Plan per item

Legend: **FE** = frontend (Tec-Life) only, confirmed against the code · **BE** = tec-life-service change ·
**MIG** = database migration.

### Phase 1A — Budget and cash flow

**A1 · Budget in Me — FE** — ✅ **Done** (Tec-Life #136, BFF #137 · #138, display #139; checked on the owner's phone 29 Nov — `memory/sessions/session-69.md`)
- Files: `src/app/app/redesign/me/MeBudget.tsx` (new), `MeView.tsx`. Existing and unchanged: `useBudget`,
  `/api/bff/life/budget`, `src/lib/life/money.ts`.
- Data: caps from tec-life-service; spent from payment-service history (completed, ≤ 100 a month, else
  `partial`). Missing: nothing.
- Risks: an unread spend must never read as 0 (`composeBudget` already does this); owner from the session (P6);
  amounts as strings, DECIMAL(20,8).
- Acceptance: set and remove a cap; over-cap stated in words, not colour alone; unread → «could not read»;
  `partial` stated; digits per language; 12 languages, RTL/LTR; the current design unchanged.
- Independent: yes.

**A2 · Cash flow in My mirror (Month) — FE only** — ✅ **Done** (Tec-Life #140, 29 Nov; checked on the owner's phone — `memory/sessions/session-69.md`). Planned as «FE + a Life BFF change»; the BFF route already existed, and the read limits it needed (the 200-row payout cap → `partial`) were fixed earlier, in #137 — so #140 changed the frontend only
- Files: `MirrorView.tsx`, `src/app/app/redesign/mirror/MirrorMoney.tsx` (new); `useCashflow` and
  `/api/bff/life/cashflow` exist.
- Data: out = completed payments; in = seller payouts with status `SENT`. Missing: campaign rewards (said on
  screen); the 200-row cut (§2.5).
- Fix in the Life BFF: 200 rows returned with the oldest inside the month → `in_status: 'partial'`. No backend.
- Acceptance: Month only; a net only when both sides are known; per-side failed/partial states with retry; a
  test for the 200-row case.
- Independent: yes.

### Phase 1B — Life Memory and «your words return»

**B1 · Life Memory — FE (without the «still useful?» answer)** — approved (29 Nov); implemented in Tec-Life #143, **open, not merged**
- Files: `src/lib/life/memory.ts` (pure timeline builder), `src/app/app/redesign/mirror/MemoryView.tsx`; reads
  existing `/journey`, `/goals`, `/self`.
- Data: helped, tried, triggers, reason, practice, words, feelings, before/after measures with dates, goal
  start dates, «I'm becoming…». Missing: decisions (Phase 2); storage for the «still useful?» answer
  (BE + MIG, deferred to backend batch 1); the journey read caps at 500 → «at least».
- Privacy: nothing shown while JOURNEY is off; no copy on the device; words shown exactly as written
  (`bdi`, `translate="no"`); obstacles collapsed by default.
- Acceptance: date order with a source per item; JOURNEY off → no data; a deleted summary disappears; the 500
  cap; the filter; obstacles collapsed.
- Independent: yes.

**B2 · Your words return — BE + MIG**
- Files: Tec-Life `src/lib/life/words-return.ts`, `TodayView.tsx`, `MePrivacy.tsx`, new BFF routes;
  tec-life-service: a consent value `WORDS_RETURN`, a small settings table (chosen kinds, hidden sentences),
  endpoints, and the new table in purge, erasure and the deletion replay.
- "Related to the step" = the same journey entry holds the step and the sentence — the only link the data
  supports; a semantic match would need AI and is refused.
- Privacy: off by default (no row = no); the sentence is read from the entry every time, never copied, so a
  deletion or a withdrawal removes it at once; consent changes audited.
- Acceptance: nothing without opt-in; only chosen kinds; obstacles off by default; nothing unless from the
  stuck step's own entry; deletion/withdrawal → nothing; verbatim; at most once a day; deletion tested on a
  real Postgres.
- Depends on: backend batch 1.

### Phase 1C — Life Friction and Life Patterns

**C0 · Observation Contract — FE, first** (`src/lib/life/observation.ts` + tests; §3). ✅ **Done** (Tec-Life #135, 28 Nov).

**C1 · Life Friction — FE for four rules; one rule BE** — the four FE rules implemented in Tec-Life #144, **open, not merged**; its approval is not recorded (opened after the owner's «كمل»)
- Files: `src/lib/life/friction.ts` (fixed rules, fixed precedence), `GoalsView.tsx` (one state per goal),
  `TodayView.tsx` (one point at most).
- Rules available now: a goal with no steps · steps with none ticked · «not yet» 3 days in a row (within the
  window) · a «before» measure with no «after».
- Needs BE (no MIG): «progress stopped since…» (§2.2). Not possible: tick dates are not stored, so no «no
  follow-up for N days».
- Risk: tone — describe the state, never judge the person; checked in all 12 languages.
- Acceptance: one point at most on Today; fixed precedence; «how we know» opens the records; no data → no point.
- Independent: yes, with the four rules.

**C2 · Life Patterns — BE (MIG with B2's batch)**
- Files: Tec-Life `src/lib/life/patterns.ts`, the weekly discovery card in `MirrorView`, a switch in Me;
  tec-life-service: a `days` parameter on the step-answer read, a consent value `DISCOVERIES`.
- Data: step answers per day; «after a conversation» = the day after a kept summary (needs JOURNEY).
- Missing: a longer window (read only); the on/off (MIG); **the distribution study** — an admin endpoint
  returning counts only (like `admin/outcomes`): how many people have ≥ 10 answered days in 30.
- **Statistical rule:** a small, fixed list of comparisons declared in advance (one or two). Never search
  many comparisons and show the one that differs — some will by chance.
- Rules: each day counted once; «partly» is not «done»; unanswered days not counted; ≥ 5 days per group;
  labelled preliminary; no percentage; reviewed every 7 days or on enough new data; hidden once expired.
- Depends on: C0, backend batch 1, the distribution study before a full launch.
- **Group attribution (owner, 2026-11-28, after the review of Tec-Life #135).** C0 guarantees the COUNT once a
  record is classified; it does not prove the classification. So C2 derives every record's group itself, from
  the source data, and never accepts a `group` handed to it:
  - **`after`** = an answered day (any answer: done, partly, not yet) that is **the day immediately after** a
    day on which a summary was kept — not any later day (otherwise almost every day follows the first summary
    and `other` empties);
  - **`other`** = every other answered day;
  - **the outcome compared** = the days answered «done» within each group («4 of 5» vs «2 of 6»). The answer is
    never part of the group: a group of «done» days only would always read 100% and the comparison would mean
    nothing (an error in the first wording of this rule, corrected before it was used).
  - Days are extracted and compared one way everywhere (the person's calendar day, as the step answers already
    are), so a time zone cannot move a record from one group to the other.
  - Edge cases with their own tests: a summary and an answer on the same day (`other` — it is not the day
    after) · several answers on one day (one day, its best answer) · no summary at all (everything `other` →
    insufficient) · an answer that is not «done» (stays in its group, not counted as done).

### Phase 2 — Decision Replay and new integrations (all BE + MIG)

| Item | Needs |
|---|---|
| Decision Replay | A decisions table (decision, why, expected, expected-by date, outcome, outcome date, status), endpoints, a consent, purge/erasure/replay; estimate feedback only after ≥ 3 closed decisions |
| One-week experiment | Start, end, a measure, adherence — fields or a table |
| TEC activity ↔ goals | A link table event → goal, **idempotent** (an event counted once), explicit confirmation and its meaning; never counted as progress automatically |
| Budget ↔ goal link | A column or table; made by the person only |
| Weekly brief | Mostly frontend over existing data |
| Evidence Graph | Its own ADR |

## 5. Execution order (approved) and conditions

1. No backend: **C0 → A1 → A2 → B1 → C1 (four rules)** — each in its own PR with acceptance tests, inside the
   redesign only, touching neither the current design nor any service.
2. **Backend batch 1** (one migration): `WORDS_RETURN` + `DISCOVERIES` consent values · the words settings
   table · the «still useful?» answer · `days` on the step-answer read · last progress per goal · the
   distribution-study endpoint (counts only).
3. Then **B2 · C1 (stopped progress) · C2**.
4. Phase 2 after an ADR for the Evidence Graph.

Each PR is checked in production on the owner's account after deploy; GitHub Actions does not start for this
account, so local runs are recorded as such and CodeQL is listed as not run.

## 6. Approvals

| Action | State (updated 2026-11-29) |
|---|---|
| Design decisions (Mockup 2) | Approved |
| Execution order | Approved |
| Writing code (starting with C0) | Approved step by step: **C0** (#135) and **A1** (#136–#139) and **A2** (#140) approved, merged and deployed (28–29 Nov); **B1** approved (#143, open) · C0's rename approved (#142, open) · C1 (#144, open) — approval not recorded |
| This file in the KB | Merged with the owner's approval (KB #241, 28 Nov) — the plan is approved as a reference; code is not |
| Merge or deploy | Per PR, each with the owner's own approval (#135–#139 merged that way) |
