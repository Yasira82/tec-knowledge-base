# Session 69 — Life Intelligence starts: the Observation Contract (C0), the budget (A1), the cash flow (A2), Life Memory (B1) and Life Friction (C1), verified on the owner's phone; backend batch 1 merged and deployed; B2 «your words return» built, deployed and checked on the owner's phone; the goal-measure backfill dry run on production, clean (28 Nov – 7 Dec 2026)

> Truth State: **[Current State]** for what is merged and deployed (§1–§3) · **[Planned State]** for §5.
> Verification: **[Code Verified]** — type-check, lint, Vitest and the Playwright e2e run locally on every PR
> (GitHub Actions does not start for this account; CodeQL was not run; see §4 on the e2e counts before #144) ·
> **[Runtime Verified]** for A1, A2 and C1 —
> the owner read, added and removed a cap, and read the month's cash flow, in production in Pi Browser on Android
> (29 Nov); the Vercel deployment of each merge was READY with no runtime errors in the following window.
> Follows [session 68](session-68.md). Plan of record: `audits/LIFE_INTELLIGENCE_IMPLEMENTATION_PLAN_2026-11-28.md`.

## 1. What shipped — Tec-Life, merged to `main` with merge commits, one approval per PR

| PR | Merge | What |
|---|---|---|
| #135 | `adbab62` | **C0 — the Observation Contract** (`src/lib/life/observation.ts`): every observation carries its `source_records`, `period`, `method` (a key in a closed list, its definition in plain words), `evidence_count` (independent days, computed — never passed in), `evidence_status` (`insufficient` / `preliminary`, no numeric confidence), `generated_at`, `review_at` (7 days; none for Memory). The comparison groups are **derived from the records' dates** and only the method's own groups are accepted; the minimum is fixed at **5 valid days per group** |
| #137 | `92bafd7` | The budget and cash-flow BFF call a reading complete only when it is: payment history is complete only when `pagination.hasNext === false`; a skipped row → 502; seller payouts are always `partial` at the 200-row read cap (commerce orders by `created_at`, the month counts by `sent_at`); timestamps strict ISO 8601 |
| #138 | `05080dc` | The budget BFF reads the caps strictly (`readCaps`): a malformed list is an unread budget (502), never an empty one. identity sends `String(Prisma.Decimal)`, which prints `"1e-8"` for a tiny cap — read exactly by `plainDecimal` |
| #136 | `ae450e4` | **A1 — the budget in «أنا / Me»**, between «رحلتي» and «الخصوصية». Existing route and data only. What it shows is read strictly (`budget-view.ts`): one item of the wrong shape → unread with a retry, never «no caps»; a spend, bar, «left», «over» or «spent with no cap» only when the month was read completely; «over the cap by Nπ» in words, computed from the exact decimals; the cap sent as the exact decimal typed. 12 languages |
| #140 | `389ba8c` | **A2 — the cash flow in «مرآتي › شهر»**, its own section under «Month» only (its numbers come from the payment service and Commerce, not from Life). Existing route only. Read strictly (`cashflow-view.ts`): a side complete, or said to be partial / unreadable, never 0; a total its own lines do not add up to makes the whole answer unread; the net only when both sides are complete, computed from the exact totals and said in words; the calendar month named on the card. Owner review: «partial» is a fixed read limit, so it is explained with no retry; a retry clears the earlier figures at once |
| #139 | `1c843c8` | Display fixes the owner found on the phone: «spent with no cap» was one RTL sentence and the browser joined Latin names into one block — **amounts showed beside the wrong apps** (Connection showed Assets' 12π). Each app and amount is now its own direction-isolated chip (`<bdi>`). Pace and the Pro goal insights (reused from the current design) now show Arabic digits on Arabic screens — in both designs |
| #141 | `46159ea` | The three folds of the redesign show an arrow (⌄/⌃): a flex `<summary>` had lost the browser's triangle, so «حسب التطبيق» gave no sign it opens |
| #142 | in `678a4fb` | **C0: `evidence_status` → `display_readiness`** (`not_enough` / `preliminary`) — spec §17. It decides only whether, and how cautiously, an observation is shown; C-47 §10's five evidence statuses stay untouched (they exist only in the KB); a test fails if any module but C0 reads the field |
| #143 | `678a4fb` | **B1 — Life Memory**, read-only, in My mirror: goals started, the kept summaries' own words (helped · tried · obstacle · reason · practice · words), measures before/after, «I'm becoming…» — each with its date and source, filters by kind. No storage. Owner review: the goals and «I'm becoming…» are read only while «keep my journey summaries» is on; deleting the journey empties it (e2e) |
| #144 | `3761d39` | **C1 — Life Friction**, frontend only: four rules (`no_steps` · `steps_none_ticked` · `not_yet_3_in_a_row` · `measure_without_followup`), at most one point on Today by a fixed precedence, one state per goal in My goals, no «on track» label (absence is not evidence). Owner review: «كيف عرفنا هذا؟» shows the record itself (step lines; the goal's last change labelled «not when this began»; the three dated answers; the measure's value and date) and opens its source; unreadable dates and answers never throw (`isDayKey`, one copy in C0); every point passes `canShow` |
| #145 | `6451c6b` | My goals: «افتح الهدف» removed from the goal's own card (it held three buttons to one sheet — found by the owner on the phone); Today keeps it |
| #146 | `955cfd4` | **One name for the journey: «رحلتي»** (owner, 29 Nov). The drawer, menu, «saved in…», the privacy switch («الاحتفاظ برحلتي») and the delete text said «مسيرتي» while the buttons said «افتح رحلتي»; Arabic only, both designs, text only. A test scans every source file for «مسير» |

## 2. Production state (29 Nov)

- `life.tecosystem.app` = `dpl_FwRPAPPU4mpsN9m7JHHoTJWjfFUf` (`955cfd4`, #146) — READY, no runtime errors in the
  following window. Rollback chain: `dpl_okw8tC6zmpFtkvWhaM7Lc8et1yJd` (#145) ←
  `dpl_8eFiKWHDxDaT3YsK1p35fnYSuSqW` (#144) ← `dpl_99pwwTxHhNbgoFLix2KfnbAXaWgs` (#143, with #142) ←
  `dpl_5R2g6ZgeEghHNYW92dgQdYD3vxYK` (#141) ← `dpl_6uAuZ9mXzpPzKruKzQcTxSDrwDKX` (#140) ←
  `dpl_E7uHafaS6WdRxJCG1Aavc44hMQqB` (#139) ← `dpl_5UWmcgjXzsp1KpS3sF2uFRrHoitt` (#136) ← `dpl_FXBYnHVAN78EXrEUqJvD8rxmUtfb` (#138) ←
  `dpl_gSxJaqL3Pk1UWffQd9yKs9oV2EdT` (#137) ← `dpl_AWr81FhqAmgj4CptVnYw1WXLsSTx` (#135) ←
  `dpl_cuiiGgyTegWcL3JxXpb6vCcVwxCf` (#134).
- The redesign is still switched on for the owner only (session 68 §2).
- **A1 checked by the owner in Pi Browser (Android), 29 Nov:** the budget read completely (the «spent with no
  cap» line appears only then); a cap added for Ecommerce (65 of 250π, «باقي ١٨٥π», the bar a quarter full from
  the right) and for Assets (12 of 180π, «باقي ١٦٨π»); a cap removed with ×; Arabic digits throughout. After
  #139: each app beside its own amount; Pace and the insights in Arabic digits.
- **A2 checked by the owner in Pi Browser (Android), 29 Nov:** «أموالك في نوفمبر» under «شهر» only — in **٠π**
  (no payout this month), out **١٢١π**, «الخارج أكثر من الداخل بـ ١٢١π»; the calendar-month sentence shown. The
  out total equals the sum of the same month's spending in «أنا › ميزانيتي» (Ecommerce ٦٥ + Assets ١٢ + Life ١٠ +
  other ١٠ + Zone ١٠ + System ٤ + Alert ٥ + Connection ٥ = ١٢١): the two screens read the same payments and agree.
  Found: «حسب التطبيق» showed no sign it opens (a flex `<summary>` loses the browser's triangle) — fixed for all
  three folds of the redesign in Tec-Life #141 (merged 29 Nov, `46159ea`).
- **C1 checked by the owner in Pi Browser (Android), 29 Nov:** Today showed one point — «measure with no result» for
  «أيام الصلاة في المسجد», above the goals' «no steps» by the precedence, with no button (its text says where to record
  it); My goals › «اصحى بدري»: «no steps», and «كيف عرفنا هذا؟» showed the rule, «last change to the goal: ٢٨ نوفمبر —
  not when this began» and when it is checked again; the other goal had the short label; completed goals none.
  Found: in My goals the card held three buttons to the same edit sheet («اكتب أول خطوة», «افتح الهدف», «تعديل») —
  «افتح الهدف» removed there, kept on Today (Tec-Life #145, merged 29 Nov).

## 3. Decisions by the owner

- C2's rule (owner, 28 Nov): `after` = an answered day immediately after a day a summary was kept; `other` =
  every other answered day; «done» is the outcome compared; groups come from the source dates, never passed in.
  Recorded in KB #242 — merged 29 Nov (`d960616`).
- #139: the two display fixes in one PR.
- **Goals measured beyond π** (owner, 29 Nov): «I want to use Life for my life, not only Pi». A specification
  first, no code: `audits/GOAL_MEASUREMENT_SPEC_v1.0_2026-11-29.md` — NONE / QUANTITY / MONEY / PI, exact numbers
  off `Float` with a reviewed report before any rounding, no mixing of units or currencies, no ETA in v1, a
  separate default-denied `MEASUREMENTS` consent covering every reader. Reviewed five times by the owner, approved
  as a **Draft** and merged (KB #244, `7ea49f0`). Approving it approves no implementation: each step is its own PR.
- **§17 of that spec — `display_readiness`** (owner, 29 Nov): C0's `preliminary` means «ready to be shown with
  care», not the Kernel's `partial`; the field is to be renamed `display_readiness`, keeping C-47 §10 at five
  statuses. The owner then approved the rename on its own (29 Nov): it is **Tec-Life #142**, merged
  29 Nov (with #143, in `678a4fb`).
- **C1's approval** (owner, 29 Nov): #144 had been opened after a «كمل» with no option chosen; the owner reviewed it
  three times and merged it («ادمج»).
- **`review_at` is per computation — the recomputation is the review** (owner, 29 Nov, review of #144): no storage
  and no API in C1. Every load recomputes a point from the records just read, so a change removes it at once;
  `review_at` = `generated_at` + 7 days for that computation only — an indicative date, not a deadline across
  visits; nothing claims a point stops after 7 days. Keeping a first-observed date and a fixed deadline across
  visits needs storage or a backend field: a separate architectural decision. Written into C0 and C1's code.
- **One name for the journey — «رحلتي»** (owner, 29 Nov; Tec-Life #146).
- Correction made during the review: `audits/TECO_DECISION_CORE_ASSESSMENT_2026-10-04.md` exists — TECO's
  Decision Core is a documented `[Future Vision]`, not something absent from the KB as first said.

## 4. Residual risks (known, not fixed)

- A seller with 200 or more payouts in the read always sees «in» as partial.
- If commerce changes its timestamp format, payouts read as unreadable (fail closed, by design).
- `CAP_CATEGORY` checks the slug's shape only, not that the app exists; an invalid `updated_at` is ignored.
- Still Western digits on Arabic screens: the admin readings and the Life Pro card (reused components).
- **E2E counts before #144 did not cover the redesign.** The redesign suite skips unless `JWT_SECRET` and
  `LIFE_REDESIGN_ENABLED` are set in the Playwright process too; they were set on the server only, so the redesign
  tests were skipped in the local runs reported for the earlier redesign PRs. Found during #144's review. At #144,
  the integrated redesign suite was run with the variables set in both processes: 37 passed, 0 skipped. That
  verifies the integrated suite at that commit, not the historical runs — those runs still skipped it.
- A friction point that does not change is shown for as long as it holds (no first-seen date; see §3).

## 5. Left open

1. **Goal measurement**: the spec is approved as a Draft; every implementation step (§14 of the spec) needs its
   own approval.
2. ~~Backend batch 1~~ — merged and deployed 29 Nov (§6). ~~B2~~ — done 30 Nov (§7). ~~C1-advanced~~ — deployed 30 Nov
   (§8). ~~C2~~ — deployed and checked on the owner's phone 30 Nov (§10). The Life Intelligence order
   (C0 → … → C2) is complete; what comes next is the owner's choice.
3. GitHub Actions does not start; CodeQL has not run on #135–#146.
4. `check-verification-freshness` fails on `main` already: C-13 and C-14 were last verified 2026-09-24.
5. Tec-Life #128 stays unmerged (unchanged).
6. The Arabic zero «٠» reads like a dot at large sizes (seen in My mirror); kept, by the rule «Arabic digits with
   Arabic» — the owner may decide otherwise.

## 6. Backend batch 1 — merged and deployed (29 Nov)

tec-core-backend **#551** (squash `dba5e147`), tec-life-service only. One design document,
`tec-life-service/docs/BACKEND_BATCH_1_DESIGN.md` — reviewed nine times, then approved for implementation
on one condition (a test where recording the hold itself fails); §10 of it records how the code differs from
the text, the code review's findings and the owner's decisions. No second design document or design PR (owner).

**What it adds** (API + schema, approved for this batch):
1. Consent categories `WORDS_RETURN` and `DISCOVERIES` exist but are **not grantable** (`PUT /consent` true → 409)
   and are not returned to the apps, so a rollback can never meet a granted row the old code cannot read.
2. «Your words return» settings and hidden sentences · 3. «Still useful?» answers on kept sentences ·
4. `GET /journey?days=1–60` (absent = 14, unchanged) · 5. `GET /goals/last-progress` ·
6. `GET /admin/step-days-distribution` — counts only, <5 → null, the reader excluded, refused while any
   deletion is open, audited in the same transaction. It decides whether Patterns (C2) can widen.

**Safety:** a composite FK so an answer or a hidden mark can only belong to its entry's owner; a per-person
advisory lock at `READ COMMITTED` between writes and deletions; an entry asked to be deleted goes with
everything on it (owner, design review 4); `DeletionGuard` tracks deletions «in flight» and holds a person
before releasing them on any failure — **behaviour change for every Life deletion: a person whose deletion is
not yet confirmed gets 503 until a sweep confirms it** (normally within a minute). Migration
`20261130000000_life_batch_1` is additive, in one `BEGIN … COMMIT`. `scripts/rollback-life-batch-1.sql` must
pass (`after=0`) before any rollback to an older build.

**Owner's decisions:**
- **Fault isolation** (code-review finding 7): a failed deletion whose hold is recorded refuses that person
  only; the 5-minute service-wide stop stays for what cannot be isolated — a hold that could not be recorded,
  or the ledger unreachable.
- Unchanged on purpose: `days=N` covers N days before today plus today (accepted in the design review).

**Verified (local — GitHub Actions does not start; CodeQL not run):** 394 tests incl. real Postgres 16, type-check,
lint, build, migrations match the schema, the template-copy checks; mutation checks (no person lock → 6 race
tests fail; `REPEATABLE READ` → 2; a swallowed confirm → 4; the guard before isolation → 2).

**Production (owner, Railway, 29 Nov):** `LIFE_DELETION_LEDGER=on`, Healthcheck `/health`, 1 replica (US West).
Life's database is `tec_life` on the `notification-realtime` server, so the checks ran in **tec-life-service's
Console**, read-only (`SET TRANSACTION READ ONLY`, Life's own role): before the merge all six «absent» values
true and `ready_to_deploy` true; after the deploy (ACTIVE, Deployment successful) all five «new» values false
and `no_failed_migration` true — the migration applied, nothing pending. A merge to `main` deploys
tec-life-service at once (every service's history shows unrelated commits), so the owner's «ادمج» was confirmed
as merge **and** deploy before merging. The deploy log lines (`[migrate] schema up to date.`,
`life.consent.ungated_rows=0`) were not read; the database state was.

**Runtime Verified 29 Nov:** the owner opened Life on the phone after the deploy — goals and the journey work.

**Left open:** B2 · C1-advanced · C2 (each its own approval).

## 7. B2 «your words return» — designed, built, deployed, checked on the owner's phone (30 Nov)

When the person is stuck on the step they follow, Life shows **one sentence they wrote themselves**, from the
**same kept summary**, verbatim, only from the kinds they chose. Off until they turn it on. No copy of a sentence
is stored anywhere, and no record of what was shown.

**One design document, five revisions:** Tec-Life `docs/B2_WORDS_RETURN_DESIGN.md` (Tec-Life #147, merged).
Approved by the owner on rev. 5, with three implementation conditions. The owner's decisions:

| # | Decision |
|---|---|
| D1 | «Stuck» = the step's latest answer is «not yet», today or yesterday, by the phone's local day |
| D2 | One sentence a day, picked as `hash(localDay + entry.id) mod pool.length` (FNV-1a), the same all day. A sentence hidden or answered «no longer useful» **today** stays in the pool, so **nothing replaces it that day**; deleting the summary or withdrawing the consent hides it at once |
| D3 | «Still useful?» on the sentence. «No longer useful» cannot be undone for one sentence: only the reset undoes it, and the backend enforces that (409) |
| D4 | «Show them all again»: a count, never the sentences. It resets the hidden marks and the «no longer useful» answers **of the chosen kinds only**, never the consent or the choices |
| D5 | No kind pre-checked; obstacles off unless chosen |
| D6 | An event's day is the phone's local day **when it happened**, stored with it (`local_day`). A later change of time zone never moves it; the day is stored, not the zone |

**Backend — tec-core-backend #552** (squash `c17a1523`), deployed `cbb7e8f0`:
- `WORDS_RETURN` is grantable but not listed by `GET /consent`. Both privacy screens draw one switch per category
  returned, so it would otherwise have shown as a raw switch, or under «what TEC AI may read».
- Migration `20261201000000_life_b2_local_day`: two nullable `DATE` columns, additive.
- `local_day` is required on a hide and on an answer, with no server default. It is a range check, not proof that
  the phone's clock is right.
- `POST /words/reset` takes no body: it reads the kinds from the database, inside its lock, and is all or nothing.
- **A per-person «words key»** (advisory lock, exclusive) is taken after the person key by every write of the
  feature. The person key alone (shared) ordered nothing, and a row lock orders nothing when no row exists yet.

Checks:
- **450 tests on real Postgres**, including the races in each order, a control that fails without the key, and
  15 rounds with a purge in which every outcome is pinned (owner review).
- Pre-deploy: a read-only query in tec-life-service's console found nothing pre-existing (all `true`, counts 0).
  The client check covered every repository's `main`; production logs were not read.
- Post-deploy: the columns exist, the migration is recorded, and no migration has failed.

**Frontend — Tec-Life #148** (merge `f9926e19`), in the redesign only (the owner's account):
- **Me:** a section of its own.
- **Today:** one sentence under a stuck step.
- **BFF routes** forward only the named fields; the reset forwards `{}`.
- Copy in 12 languages, reusing B1's names for the six kinds.
- The owner's review changed two things:
  - the pick's hash input now matches §4.2 exactly, with a fixed-value test;
  - the event's day is read **at the tap**, not when the card is drawn, with a test across midnight.

Tests: 1311 Vitest and 38 e2e passed (none skipped).

**Runtime Verified 30 Nov on the owner's phone (Arabic):**
- In screenshots:
  - the section is off, with no kind pre-checked;
  - three kinds chosen;
  - «not yet» answered → one obstacle sentence shown verbatim, with its summary date in Arabic digits;
  - «don't show this again» → the card is gone and **no other sentence took its place**;
  - Me shows «hidden or no longer useful: ١» and the reset's confirmation.
- **The owner reports, without a screenshot:** the reset brought the sentence back, and turning the feature off
  removed it.

**Left open:**
- **GitHub Actions does not start for this account.** On every PR the jobs end in about 1 s, with no log (404);
  CodeQL has never run on #552 or #148. Local runs are the only test evidence.
- A correction made during the review: «type-check» had been reported for Tec-Life, but its script is
  `typecheck`, and `npm run -s type-check` checked nothing. The direct `tsc --noEmit` run had passed, and the
  right script passes.
- The built-in GitHub tool was retired mid-session (30 Nov); merges now go through `gh api`.

## 8. C1-advanced «progress stopped» — designed, built, deployed (30 Nov)

A fifth Life Friction rule, frontend only: **no backend change, no migration**. It reads `GET /goals/last-progress`
from backend batch 1 (§6).

**The design:** one document, three revisions. Tec-Life `docs/C1_ADVANCED_DESIGN.md` (#149, merged). The reviewer
approved rev. 3 as Design Only, with one implementation condition: test duplicate ids in **both** lists.

**The rule:** `progress_stopped` holds for a goal when all of these are true:
- the goal is `ACTIVE`;
- it has a logged step (a goal never progressed is not «stopped»);
- its π target is not reached;
- it has had no step for **14 calendar days or more**, counted on the phone's calendar, never in hours.

A correction (a lowering of the total) is not a step: the server's read excludes it.

**Precedence:** `not_yet_3_in_a_row` → `measure_without_followup` → `progress_stopped` → `steps_none_ticked` →
`no_steps`. A goal has one state.

**The π contract:** `target_amount: null` is the only «no target». A value of `0`, a negative number, `NaN`, a
string or a missing value makes the goal unevaluated. `progress` must be a finite number ≥ 0.

**When the reads cannot be trusted (§5 of the design):** the two reads, `GET /goals` and `last-progress`, must be in
step:
- no empty or duplicated id, counted on the **raw** lists of both reads;
- the same set of ids in both.

If they are not, every goal is unevaluated:
- Today shows no goal rule;
- My goals shows no state on any goal, not even a lower one;
- the journey rules are unaffected.

While the read is in flight, every goal is unevaluated: the previous answer is never reused. The read runs only
after the goals are read, and again whenever they are re-read (after progress is logged). The journey rules do not
wait for it.

**Frontend — Tec-Life #150** (merge `dfa002d`; #149 merged first as `c77b6cb`). Production deployment READY on
Vercel; the redesign only (the owner's account).

Tests, all local:
- **Vitest:** 1362 passed, 51 of them new.
- **Playwright e2e:** 39 passed. The new e2e runs in Arabic at Pi Browser width (390px): 44×44 controls, nothing
  scrolls sideways.
- **Typecheck and lint:** clean.

**Mutation checks** (breaking the code on purpose): each of these made a test fail:
- removing the duplicate check, the length check, or the «unknown goal blocks Today» check;
- using the UTC day instead of the phone's;
- moving the 14-day edge;
- reading a target of 0 as «no target»;
- dropping the «reached» condition.

**Said in the PR:** two checks cannot fail a test on their own: a duplicate in `last-progress` and an empty id in
`GET /goals`. Equal id sets mean the other check always catches what they would; they are defence in depth.

**A change found while building:** the Today card briefly disappeared while `last-progress` was re-read. The
journey rules now no longer wait for that read, as the design says.

The reviewer approved the merge after reading the PR on GitHub. The owner gave the word to merge both.

**Checked in production, 30 Nov:**
- **Read-only query** in tec-life-service's console, on the owner's goals:
  - the only goals with logged steps (51 and 52 days ago) are `DONE`;
  - the three `ACTIVE` goals have no step.
  - So the rule must not appear on any goal.
- **The owner's phone** (My goals, Arabic): no goal shows the rule. The active goals show their lower states (no
  steps; steps not ticked), and the completed goals show none.
- This confirms the «must not appear» case, and that the reads came back in step: a failed or mismatched read would
  have removed those states too.

**Not yet seen in production:** the rule's card itself. It needs an active goal whose last step is 14 days old or
more. The owner may test it by reopening the goal «100» (100 of 120π, last step 51 days ago); that is optional.

**Left open:**
- C2, with its own approval; the step-days distribution is read first.
- GitHub Actions still does not start: local runs are the only test evidence.

## 9. C2 — the data read first, then the design opened (30 Nov)

The plan requires the step-days distribution to be read before C2 is designed. No screen in Life reads
`GET /admin/step-days-distribution`, so, by the owner's choice, it was read with a **read-only query** in
tec-life-service's console, with the endpoint's rules:
- 30 days;
- one day per person, whatever the answer;
- the owner left out;
- every count under 5 hidden.

That query writes no audit row and is not refused while a deletion is open, as the endpoint is.

| | Result |
|---|---|
| People with at least one answered day in 30 days | **fewer than 5** (every count hidden) |
| People with 10 or more answered days in 30 | fewer than 5 |

**The owner's own account, over 90 days** (read-only). It is an estimate: the summary day was taken in UTC, while
C2 uses the phone's day.

| | Days |
|---|---|
| Answered days | 2 |
| Summary days | 4 |
| Answered days right after a summary day | **0** |
| Other answered days | 2 (1 «done») |

C2 needs 5 days in each group. **Nobody is near it**, the owner included.

**The owner's direction (30 Nov):**
- record this;
- design C2 with «not enough» from the start, with:
  - a **data-sufficiency gate** that is not one day count only;
  - an output that never claims more than the evidence;
- collect real data before any generalisation;
- C2 must never judge the person for not answering.

**Design opened:** Tec-Life #151, `docs/C2_PATTERNS_DESIGN.md` rev. 1. **For review: no code, not merged.**

**What the design proposes:**
- one comparison fixed in advance;
- **a gate**, where all four must hold:
  - C0's 5 days in each group;
  - 5 summary days;
  - a 14-day span;
  - a complete read;
- **five states:**
  - off;
  - journey off;
  - unknown, which shows nothing;
  - not enough, with no counts and no target to reach;
  - preliminary, with counts only and no percentage or «because»;
- no C2-derived comparison result is persisted: `DISCOVERIES` stores consent state only, and source records (`kept_day`
  included) follow their existing retention and deletion policies;
- nothing is compared across people;
- a separate PR brings the distribution report into Life.

**Revisit point proposed:** 5 or more people with 10+ answered days in 30, followed by a review, never an
automatic launch.

**In production,** only «off», «not enough» and the switch can be checked with today's data. The comparison is
verified by fixtures until real days exist.

## 10. C2 «Patterns in your days» — designed, built, deployed, checked on the owner's phone (30 Nov)

**The design:** Tec-Life `docs/C2_PATTERNS_DESIGN.md`, approved on **rev. 5.1** (Tec-Life #151). The owner's review
took it through six revisions, each blocking until it was settled:

| Rev. | What the owner's review required |
|---|---|
| 2 | Completeness stated by the API contract, never inferred from a count. The code showed «fewer than 500 entries» was not even guaranteed: count-then-create without a lock |
| 3 | The read bounded to what the comparison needs; the 2000 cap applied after bounding, never to the whole history |
| 4 | A summary's day: entries stored no zone and no local day, so the day cannot be recovered. **D7:** store `kept_day` from now on; older summaries are unknown-day, and the answered days they could affect are left out and counted |
| 5 | The window: exactly 60 calendar dates, today included, with an upper bound on every list |
| 5.1 | The switch's state: its own read (`GET /patterns/settings`), and two coded refusals (`403 { code: DISCOVERIES_OFF / JOURNEY_OFF }`); anything else is unknown |

**Backend — tec-core-backend #553** (squash `447138eb`), deployed:
- `GET /patterns/days` takes no parameter. It reads in one `REPEATABLE READ` transaction, carries no text, and
  returns `complete: false` with both lists empty when a list is over 2000.
- `GET /patterns/settings` → `{ granted }`.
- `DISCOVERIES` is grantable.
- Migration `20261202000000_life_c2_kept_day`: one nullable DATE column, no backfill.

Its tests:
- **495 passed on real Postgres.**
- **The snapshot test has a control:** under `READ COMMITTED`, the same deletion shows the summary without its
  answers, so the test can fail.
- **The routes end to end:** the real gateway proxy in front of a stand-in Life, and the service over HTTP. The
  403 body arrives as exactly `{ code }`.

**Checked in production:**
- a read-only query: the column is a nullable `date`, the migration finished and was not rolled back, and
  `with_day = 0`;
- the deploy logs: both routes are mapped, «Life is ready».

**Frontend — Tec-Life #152** (merge `9fd2bde`), in the redesign:
- the card in My mirror, after Life Memory;
- the switch in Me, beside «your words return»;
- `kept_day` sent with every kept summary, in **both** designs, since the conversation is shared. If the server
  refuses the day, the summary is kept without it.

The owner's review of #152 made the contract strict:
- `created_at` must be UTC with `Z`;
- the window must be exactly 60 dates;
- no field the contract does not name is accepted.

Its tests: **1461 Vitest and 40 e2e passed.**

**Mutation checks** (breaking the code on purpose). Each made a test fail. Two first survived, and each showed a gap
in the tests, which was fixed:
- a time-zone fixture that could not tell the zones apart;
- a mutation that crashed the component, so the screen stayed empty.

**Runtime Verified 30 Nov** on the owner's phone (Arabic):
- **Me:** the switch is off, then on, then off; the description says the feature is optional.
- **My mirror, switch on:** «not enough» is shown with no number.
- **My mirror, switch off:** the card is gone.
- **A new summary kept:** stored with `kept_day = 2026-11-30`, the phone's day at the tap. The older summaries have
  `null` (read-only query).

**Not seen in production:** the comparison itself («first observation»). It needs 5 + 5 days over two weeks;
fixtures cover it until real days exist.

**Left open:**
- Tec-Life #151 (the design document) is not merged.
- The distribution report in Life is a separate PR, not started.
- The revisit point (D5): 5 or more people with 10+ answered days in 30, then a review, never a launch.
- GitHub Actions still does not start: local runs only.


## 11. The step-days reading — the D5 numbers on the owner's screen (30 Nov)

**Order of the work:** Tec-Life #151 (the C2 design document, rev. 5.1) merged first (`aa020b2`), as the reviewer
recommended. Then the distribution report, in its own PR.

**Tec-Life #153** (merged `59b2377`, deployed): the existing audited report
`GET /identity/life/admin/step-days-distribution` (backend batch 1, item 6, §6) gets a BFF route and an admin
reading, like «outcomes». It shows how many people answered their step, and on how many days, in the last 30.

- **No backend change**, no schema, no new endpoint, no privacy rule touched. The service already does what keeps it
  safe: counts under 5 are null, the reading admin is left out, every read is audited, reads are refused (503) while a
  deletion is open, and no name, id, date or text is returned.
- **The BFF:** GET only. **Any query string → 400**, nothing forwarded, so no filter can narrow the report to one
  person.
- **The reading** (redesign only, in Me's admin readings, after «outcomes»; the current design untouched):
  - people; the bands 1–4, 5–9, 10–19, 20–31 answered days; 10 days or more. A null reads «fewer than 5».
  - **D5 stated as a fact:** «5 people with 10 or more answered days in 30» — «reached, a review can be asked for;
    nothing changes by itself», or «not reached yet». It launches and gates nothing.
  - **The words count days; they never judge people.** A test forbids words such as better, active, engaged, should,
    launch.
  - **403 or any failure → nothing.** A 503 shows «a deletion is in progress» only when its body is
    `error: 'DELETION_OPEN'` — the service sends that after its admin check, so only an admin can get it. Any other 503
    (the gateway down) reaches every person, so it shows nothing: the admin card never appears to someone else.
- **The owner's review of #153** blocked the merge on one point: `parseStepDays` checked values but let an extra field
  through. It now accepts **exactly the contract's keys**, at the root and inside `by_days`; an extra field (such as
  `user_ids`) refuses the whole report. Mutation check: removing either exact-keys check fails two tests.

Its tests: **1492 Vitest and 40 e2e passed**; typecheck and lint without errors (one pre-existing lint warning).

**In production (30 Nov):** the deployment is READY on `life.tecosystem.app`; a request with a query string returned
**400** with nothing forwarded.

**Runtime Verified 30 Nov** on the owner's phone (Arabic, Pi Browser, redesign › Me): the card «الأيام المُجاب عنها —
القراءة» appears after «outcomes». Every count reads «أقل من 5» (people, the four bands, 10 days or more), and the D5
line reads «لم تتحقق بعد» — the same as the earlier read-only query (§9). No name, date or text on the card.

**Left open:**
- **The D5 review** waits for real data (5 people × 10+ answered days in 30). Earlier counts were all under 5 (§9).
- Goal measurement beyond π: still the Draft (`audits/GOAL_MEASUREMENT_SPEC_v1.0_2026-11-29.md`); each step needs its
  own approval.
- GitHub Actions still does not start: local runs only.

## 12. Goal measurement beyond π — reviewed, specified (v1.1), designed, Backend A deployed (30 Nov)

**The order of the work.** Each step had its own review and the owner's word.

1. **Engineering review of the spec — KB #256.** `audits/GOAL_MEASUREMENT_SPEC_REVIEW_2026-11-30.md`. The direction stood. The spec misstated today's code in five places (F1–F5):
   - π does **not** auto-complete a goal;
   - π is **clamped**;
   - a hand-set total writes the log;
   - two more `Float` columns exist (the journey's before/after measure);
   - the real list of readers is longer.

   It also missed what was built after it (G1–G5), and six decisions (D1–D6) were needed.
2. **Spec v1.1 — KB #257.** Still a Draft.
   - D1: π keeps clamping; MONEY/QUANTITY may pass the target; below zero is refused.
   - D2: nothing auto-completes.
   - D3: the journey's two columns go in the report only.
   - D4: a migrated row's unknown day is `observed_on = NULL`, allowed only with `legacy_progress_id`.
   - D5: the goal's creation day through UTC + 1, inclusive.
   - D6: the measure is fixed after the first entry; the target may change, audited; a hand-set total for π only.

   The owner refined the review's first recommendations for D3–D6. **The review's first D5 would have refused every past reading** (`parseStepDay` is «today only»), and was corrected before the spec.
3. **The data-model design — tec-core-backend #554**, `tec-life-service/docs/GOAL_MEASUREMENT_DATA_MODEL_DESIGN.md`, with decisions M1–M5:
   - M1: `measurement_type` is NULL until migrated;
   - M2: currencies are an enum;
   - M3: the D6 rule is enforced by **two triggers** plus the service;
   - M4: a **temporary composite FK** to the old π log;
   - M5: the writes are behind `LIFE_MEASURES_ENABLED`, closed unless it is exactly `true`.

   The SQL was run on PostgreSQL 16 while designing, and that caught two real defects:
   - **A CHECK passes on NULL**, so the combination table is wrapped in `COALESCE(…, false)`.
   - **A race:** an entry's FK takes only `KEY SHARE` on the goal, so a change to the measure and the first entry both committed (3/3). A second trigger now locks the goal row on every insert.
4. **CI — #554 and #555.**
   - CI's real-database step had run `erasure-db` alone, so Life's other `-db` specs never ran in CI. It now runs every `-db` spec.
   - identity's `deletion-ledger-db` now runs in CI, on a schema pushed with `prisma db push`.
   - **A mistake of this session, found and fixed:** #554 wrote `npx jest -- '-db\.spec' --runInBand`. Everything after `--` is a path pattern, so the specs ran **in parallel on one database**. It passed by luck with six specs and failed intermittently with seven. #555 put the options before `--`: 20 s, 5/5 green, against 15 s and red before.
5. **Backend A — #556, merged and deployed.**
   - **The migration** `20261203000000_life_goal_measures`: additive only, one transaction.
     **Its date is a sequence, not the deploy date** (owner review of #258): Life's migrations are named so that each
     sorts after the latest one, and B2's `20261201…` and C2's `20261202…` were dated ahead of 30 Nov the same way. It
     was written, merged, deployed and verified on 30 Nov. It adds 6 enums, 7 nullable columns, `life_goal_measurements`, 8 CHECKs, the keys, the temporary FK, 2 triggers, and `MEASUREMENTS` (not grantable).
   - **The service:** measured goals (MONEY/QUANTITY) and `POST /identity/life/goals/:id/measurements`. **π stays on its own path until Backend B.**
     - Old goal answers keep their exact shape.
     - A not-grantable category is no longer drawn as a consent switch. The code intended this but did not filter for it.
     - Erasure and the deletion replay delete the measurements before the old log.
   - **The pinned ISO 4217 List One:** SIX's file, published 2026-09-17, downloaded after the environment was given `www.six-group.com`.
   - **The read-only report**, tested against Python's 1,200-digit vectors.
   - **The owner's review** sent back one point, D5's lower bound. I had added a day of tolerance the spec does not have; it was removed.
   - **Tests:** 527 unit; 58 on a real database; CI's command 136/136, 5/5. 8/8 deliberate breakages are caught; the two that first survived each led to a new test.

**Runtime Verified 30 Nov** (owner, Railway console of `tec-life-service`, read-only):
- the migration is `finished`, not rolled back;
- **8 goals, 0 with a measure** (none migrated: M1);
- 0 measurements;
- 8 CHECKs and both triggers present;
- 0 `MEASUREMENTS` consent rows.

**The report on production:** `{"summary":{"exact":15},"people":2}`. **Every one of the 15 `Float` values is exact** at 8 decimals:
- no `rounded`, `invalid`, `negative` or `over_limit`;
- no `log_mismatch`;
- the journey's values included.

**Left open:**
- **The backfill** (spec §6.3, step 3). The report says no value would change, but it is still its own review and approval.
- **Backend B:** dual-write, reads switched, `MEASUREMENTS` grantable. Then the frontend, then the contract step. Each has its own approval.
- GitHub Actions does not start: every check here ran locally or by hand.

## 13. The goal-measure backfill — designed, built, merged; not run (30 Nov – 1 Dec)

**What it is.** Spec §6.3, step 3: copy the π goals and their log into the measurement model. It runs as an admin
route inside `tec-life-service`, behind its own switch, `LIFE_MEASURES_BACKFILL` (closed unless exactly `true`).
**Nothing was run on production, and the switch is closed.**

1. **The design — tec-core-backend #557** (`tec-life-service/docs/GOAL_MEASUREMENT_BACKFILL_DESIGN.md`), decisions K1–K5:
   - K1: an admin route in the service, run with **exactly one replica**;
   - K2: incremental and re-runnable;
   - K3: a goal with a π log and no positive target is left NULL and listed;
   - K4: apply only on a clean read;
   - K5: a copy's `recorded_at` is its original's `created_at`.

   The owner's review sent back two points:
   - **F1:** `DeletionGuard` is per replica. Fixed with the one-replica condition, `anyOpen()` refusing the apply, and the replica id in the answer and the audit.
   - **F2:** a boolean target check merged NULL, zero and negative. Now NONE is only a NULL target with no log; anything else is left NULL and listed.

   **The classification on production** (owner, read-only, 30 Nov):

   | Target | Log | Goals | Rows |
   |---|---|---|---|
   | NULL | none | 6 | 0 |
   | positive | yes | 2 | 2 |

   There is no zero or negative target, and no log without a target.
2. **The implementation — #558, merged 1 Dec (`256c069d`)**, after three review rounds:
   - **Round 1:**
     - **F1:** K4 was checked before the locks. It is now checked **under** them, and no value is assumed exact.
     - **F2:** `apply` with `undo` was not refused. The route now takes one action per request, as the exact JSON bodies:

       ```json
       {}
       {"apply": true}
       {"undo": true}
       {"undo": true, "confirm": true}
       ```

       The first is the backfill's dry run, the second the backfill, the third the undo's dry run, the fourth the undo.
     - **F3:** a dry run could throw on unclean data. It now lists that data under `not_clean`.
   - **The shape that came out of round 1: one transaction for the whole apply.**
     - Phase 1 takes every person's key SHARED and their goals `FOR UPDATE`, then checks every value.
     - Phase 2 writes each person in a SAVEPOINT of their own.
     - One unclean value refuses the whole apply, so nothing is ever partly migrated.
   - **Round 2, F4:** `addProgress` takes **no person key**, only the goal row. A π tap that waits on the backfill's goal lock lands after the run, uncopied.
     - So one run does not prove the copy complete while the old path writes.
     - A test proves how it is caught: a dry run reports it, the next apply copies it with the sum verified, and a dry run after shows 0.
     - A second test covers the reverse deletion order: the backfill holds the person key, a purge waits, then deletes the goals, the old log and the copies together.
   - **Round 3:** two comments that described guarantees the code does not give were corrected.
   - **Tests:**
     - unit: 528;
     - real PostgreSQL: 20 backfill tests; CI's command 156/156, 3/3;
     - deliberate breakages: 9/9, then 10/10, then 2/2 caught. The one that first survived (no person key) led to a tighter test.

**The guarantee at Backend B** (design §3.7) is written there for **Backend B's own approval**; it is not built.
- **(A)** Pause the π path.
- **(B), recommended by both the owner's reviewer and me:**
  1. Dual-write, with the copy in the same transaction and under the same goal lock as the old write.
  2. One final apply, once no instance runs the old-only code.
  3. Switch the reads only after a dry run shows `rows_copied = 0`, `not_clean = []`, `refused = []`.

(B) refines K2.

**Left open. Each step needs its own approval:**
1. Confirm one replica.
2. Open `LIFE_MEASURES_BACKFILL`.
3. A dry run on production, and its review.
4. The apply.
5. Backend B's design.

The deploy of #558 to Railway was **not checked**: the route answers 403 while the switch is closed.
GitHub Actions does not start, so every check here ran locally.

## 14. Backend B — designed and merged; nothing built (1 Dec)

**tec-core-backend #559, merged 1 Dec (`ac730d5b`)** — `tec-life-service/docs/GOAL_MEASUREMENT_BACKEND_B_DESIGN.md`,
one Markdown file. It answers the backfill design's §3.7 with option (B). **No code, no migration, no switch, nothing
run.**

**The shape: three PRs and two operations, each with its own approval, in this order:**
1. **B-1, dual-write**, merged with its switch `LIFE_MEASURES_DUAL_WRITE` **closed**:
   - every π write (`addProgress`, the hand-set total) writes both logs in one transaction, computed once in
     `Decimal`; the old columns become its `Number()`;
   - creating a goal and changing its π target keep `target_amount`, `target_value` and `measurement_type`
     consistent under the goal lock;
   - the daily comparison table ships here.
2. **The backfill's K4 adjustment** — its own PR: exactness for uncopied rows only; copied rows compared bit for
   bit with their copy.
3. **One replica confirmed**, then the switch opened.
4. **The reconciliation** (#558): dry run → review → apply → a dry run that says 0.
5. **The comparison** — the gate to B-2 (W10, the owner's decision): **all of these together**:
   - 7 consecutive UTC days, no gap;
   - 0 mismatches on each;
   - π writes on **at least 3** different days;
   - dual-writes only: the window starts after the last backfill apply, and a later apply that copies a row
     restarts it.
6. **B-2**: the readers move to the new log behind `LIFE_MEASURES_READS` (closing it is the rollback, since B-1
   keeps writing both); `MEASUREMENTS` becomes grantable with every reader tested.

**Found in the code while designing:**
- **F-B1:** spec §4 says π writes take the person key and `assertServing`. `addProgress` and the hand-set total
  take **neither** today. B-1 adds both, unconditionally.
- **Every π reader dates a step by when it was written** (`created_at`). The new log dates π by `recorded_at` (W7);
  dating it by `observed_on` would empty every π pace.
- **The hand-set total has no upper bound today**, while `addProgress` clamps to the target. Each keeps its rule
  (W12).

**Decisions W1–W13** are in the design's §6. The ones a person will see:
- W3: a goal not in step → 503;
- W4: π amounts with more than 8 decimals → 422;
- W5: removing the target of a π goal that has steps → 422;
- W13: a π step or a hand-set total on a goal with no π target → 422.

**The owner's review: four rounds, F-B2-1 … F-B2-8, all resolved before the merge.**
- F-B2-1: the two writers' rules were described as one.
- F-B2-2: the creation and target-change paths were not spelled out.
- F-B2-3: the copy's FK is immediate, so only one write order exists; a failure is injected at each point, and the
  other order is proven refused.
- F-B2-4: the K4 adjustment became its own PR.
- F-B2-5: the comparison's record became a table, `life_goal_compare_days`: one row per UTC day, and a missing day
  is a gap.
- F-B2-6: the advisory lock takes a `bigint`: `hashtextextended(compareKey(day), 0)`.
- F-B2-7: the gate above, decided by the owner.
- F-B2-8: the mismatch audit row is written in the same transaction as the day's row.

**Left open. Each step needs its own approval:** B-1 → the K4 adjustment → one replica + B-1's switch → the
reconciliation → the 7-day gate → B-2 → the reads switch → the frontend → the contract step.
**Not checked:**
- what either screen shows for a 503 on `/progress` (B-1 checks it);
- any reader of goal values beyond the design's list (B-2 checks it).

## 15. Backend B-1 — built, merged and deployed; its switch closed (1 Dec)

**tec-core-backend #560, merged 1 Dec (`632e0e32`)**, built to design #559. **`LIFE_MEASURES_DUAL_WRITE` is closed.**

**What acts in production now:**
- **F-B1, unconditional.** `addProgress` and the hand-set total take the person key SHARED and `assertServing` before
  the goal row, as spec §4 requires of every Life write. A π write now waits for a running deletion of that person, and
  answers 503 while that person is held.
- **The migration `20261204000000_life_goal_compare_days`:** one new table, additive, counts only.

**What waits for the switch:**
- **The dual-write.** Each π write is one transaction, computed once in `Decimal`. The writes go old row → copy (same
  timestamp) → old total as the Decimal's double — the one order the immediate FK allows. The decisions:
  - W12: each writer keeps today's rule;
  - W3: a goal not in step → 503;
  - W13: a goal with no π target → 422;
  - W4: an amount with more than 8 decimals, over 1e9, or not finite → 422.
- **Goals born classified (W6).**
- **The target paths (W5).** Every target change is audited **on the same transaction**, PI → NONE included.
- **The hourly comparison.** One row per UTC day, under a try-lock on `hashtextextended(compareKey(day), 0)`, with its
  mismatch audit row in the same transaction.
- **`GET admin/goal-measures/compare`.** It answers the gate (W10) by condition, behind the backfill's switch.

**The owner's review: three rounds.**
- **F-B1-2:** the target audit was written after the commit, by a helper that swallows its own failure. It is now in the
  transaction.
- **F-B1-3:** PI → NONE wrote no audit row.

Each fix has a real-PostgreSQL test: the audit fails → the change is rolled back; success → exactly one row.

**Tests:**
- `goal-dual-write-db` on real PostgreSQL: 29 tests;
- `goal-dual-write` unit tests: 27;
- unit 555; CI's command 185/185, 3/3;
- deliberate breakages: 15/15 caught, then the two audit fixes.

**Three breakages survived at first, and each led to a fix:**
- **The in-step copy-count check.** New test: uncopied +3/−3 rows.
- **The comparison's kind check.** New test.
- **W5.** Its test passed because `toThrow('text')` matched: a Prisma error quotes the surrounding source lines, which
  held the same text. The assertions now check the exception class and the exact message.

**Checked in Tec-Life `main`:**
- **A 503 or 422 on `/progress`.** The redesign shows its translated «save failed». The current design shows NestJS's
  generic English `error`. Neither is silent.
- **W13 is unreachable from the screens.** The three π log controls render only when `target_amount > 0`.

**Runtime Verified 1 Dec** (owner, `tec-life-service` console, a read-only transaction):
`{"migration_ok":true,"compare_rows":0,"goals_migrated":0,"measurements":0,"goals":8}`.
The Console is bash, not psql: the query runs as `node <<'EOF' … EOF` with Prisma, in `SET TRANSACTION READ ONLY`.

**Not checked:** a π step logged in production after the deploy (F-B1's lock on a real tap).

**Left open. Each step needs its own approval:**
1. The backfill's K4 adjustment, its own PR (W8).
2. One replica, then the switch opened.
3. The reconciliation.
4. The 7-day gate.
5. B-2 and the reads switch.

## 16. The backfill's K4 after the dual-write (W8) — merged; the byte comparison — open (1 Dec)

**tec-core-backend #561, merged 1 Dec (`4b9726e8`)** — the K4 adjustment that Backend B's design §4.1 requires before
any reconciliation. Code only: no migration, no switch, nothing run.

**Why.** After B-1, an old `Float` holds the *double* of an exact decimal (0.6 is not an exact double). The old K4,
«every value exact at 8 decimals», would have called correct dual-written goals unclean.

**`k4Goal`** is one pure function, used both for the first look and for the binding read under the locks:
- an **uncopied** old row: exact, as before;
- a **copied** row: `delta = Number(copy.value)` bit for bit, with the same kind — else `copy_mismatch`;
- `progress`: the double of copies plus uncopied exact values, bit for bit, never negative — else `log_mismatch`;
- a **PI** target: `= Number(target_value)` leaves it untouched; an exact target is re-synced to; anything else is
  dirt;
- any other target: exact.

Any dirt still refuses the **whole** apply. A wrong copy is now caught by K4, before verify; the verify test seeds an
entry with no legacy id instead.

**The owner's review: «bit for bit» was `===` on numbers, which calls +0 and −0 equal.** The comparisons now use the
raw `float8send` bytes against `doubleBits(Number(decimal))`. Only the total can actually differ: a copy is never 0,
and a π target is > 0. **One consequence, written into the backfill design §4.1:** pre-B-1 data with a total stored as
**−0** is now `log_mismatch`. Such a goal is listed and the apply refused; nothing is rewritten. The old K4 called −0
«exact».

**Tests and checks:**
- `goal-backfill-k4-db`: 14 tests, 6 pure and 8 on PostgreSQL;
- deliberate breakages: 10/10 caught, plus the −0 test against the old comparison. The first versions of two breakages
  did not compile and were redone;
- unit tests: 561; CI's command 199/199, 3/3.

**tec-core-backend #562 — open, not merged.** The same byte comparison for the two checks merged in #560: B-1's
`inStep`, and the daily comparison. Submitted as a separate PR; engineering review pending at the time of
writing — reviewed and merged since (§17).
- `doubleBits` moves to `measures.ts`.
- The tests: a goal whose copies sum to 0, with the total stored as −0 → the tap is 503 and the comparison a mismatch;
  as +0 → accepted, clean. The old comparison fails each test.
- CI's command 201/201, 3/3.

**State:** `LIFE_MEASURES_DUAL_WRITE` closed. No backfill, comparison or reconciliation has run.

**Left open. Each step needs its own approval:**
1. #562.
2. One replica + B-1's switch.
3. The reconciliation (dry run → review → apply).
4. The 7-day gate.
5. B-2.

## 17. #562 merged; the pre-switch check on production (1 Dec)

**tec-core-backend #562, merged 1 Dec (`4d791c5c`).** The owner's reviewer approved it after reading the diff.
- B-1's `inStep` and the daily comparison now compare the raw `float8send` bytes against `doubleBits()`, so +0 ≠ −0.
- `doubleBits` lives in `measures.ts`.
- The rules themselves are unchanged.
- KB #262 (§16) was corrected before its merge: it no longer called #562 approved while its review was still pending.

**The pre-switch check: Runtime Verified 1 Dec, read-only.** It was asked for before any decision on
`LIFE_MEASURES_DUAL_WRITE`, and it changed nothing.

**Where every result below comes from:** the **owner** ran it from their own Railway account and sent three screenshots
into the session: the Deployments tab, the Variables tab, and the console output of the commands below. **Neither
Claude nor the owner's reviewer has Railway access.** Claude wrote the commands and read the screenshots; the reviewer
read this record. Nothing in the table was run by either of them.

| Item | Result |
|---|---|
| Replicas | **1** (the Deployments header); the console ran on replica `a18da636…` |
| The active deployment | **ACTIVE**, «Deployment successful», «Merge pull request #562» |
| The deployed commit | `RAILWAY_GIT_COMMIT_SHA = 4d791c5c7c4557f99eff709453a92f4844398965`, which is #562's merge |
| The deployed code | `doubleBits` appears 4 times in `dist/modules/life/goal-compare.js` |
| Health | `GET /health` → **200** |
| The switches | `LIFE_MEASURES_DUAL_WRITE`, `LIFE_MEASURES_BACKFILL` and `LIFE_MEASURES_ENABLED` are all unset. The Variables tab lists 11 service variables, none of them `LIFE_MEASURES_*` |
| Nothing has run | `compare_rows 0`, `measurements 0`, `goals_migrated 0`, `backfill_audits 0`, `compare_audits 0`, `goals 8` |

**The Deploy Logs (deployment `7d321b5f`, read afterwards by the owner, three more screenshots).** This closes the
condition the first check left open: `/health = 200` and «Deployment successful» do not prove, alone, that the
deployment logged no errors or restarts.
- **One start.** `Nest application successfully started`, then `tec-life-service listening`, at 08:28, once, by one
  process (PID 72). After them, `deletion ledger replayed`.
- **No errors.** Every line in view is level `LOG`. Searching the whole log for `error` finds **no line**, and the
  severity filter **`@level:error`**, applied, finds **no log** either. A first screenshot showed the filter typed but
  not applied; it was redone.
- **The migration step.** Searching `migrat` finds `node scripts/migrate.cjs && node dist/main.js`, then `14 migrations
  found in prisma/migrations`, then `[migrate] schema up to date.`: nothing pending. The compare table was applied
  with #560.
- **`life.consent.ungated_rows=2`** is a known `LOG` line from backend batch 1, not an error. It reports two consent
  rows in batch 1's categories, and that a rollback past batch 1 must run its rollback script first. It has nothing to
  do with measurements.

**A staged change found, and discarded.** The deployment page showed «Apply 1 change»: a **CPU limit of 7 vCPU** on
`tec-life-service`, from none, saved in the Railway UI but never applied. It touched no variable and no
`LIFE_MEASURES_*`, but applying it would have redeployed the service in the middle of this check. The owner opened
Details, then pressed **Discard**, which drops the staged change with no deploy. The service still runs with no CPU
limit, as it did at its last successful deployment.

**What «unset» means:** the three `LIFE_MEASURES_*` variables are not set in the service's environment. That says the
switches are closed. It is not, by itself, evidence that no measuring operation ran; that evidence is the zero counts
in the database.

**What `preflight.sh` proves:** its 24/24 passes cover the KB's own local gates only. They say nothing about
production.

**How it was run.** In the console (bash), the environment and the switches were read with `echo`, and the deployed
code with `grep`. The database counts were read with `node` + Prisma, in `SET TRANSACTION READ ONLY`, and `/health`
with `fetch`.

**The resource baseline (Metrics, last week, owner's screenshot).**
- **CPU:** about 0 vCPU all week.
- **Memory:** about 100 MB, with peaks to 200–450 MB.
- **Public network:** peaks to about 1 MB.

Every peak falls on a deploy marker. One reading is the old and new containers overlapping in `Sum` — an inference,
not shown by the graph. The service runs with no CPU limit, the state the owner kept by the discard.

**The final pre-switch review:** `audits/GOAL_MEASUREMENT_PRE_SWITCH_REVIEW_2026-12-01.md`. It holds the evidence
E1–E10, the baseline, and what opening changes, read from the code. **Every one of the 8 goals is NULL until the
reconciliation, so π taps and π target changes on them answer 503 from the switch to the apply, and the first
comparison records 8 mismatches.** It also holds the post-switch check and the rollback. Its proposed verdict is
**GO for readiness only**.

**Decision state:** the owner has **not** approved opening `LIFE_MEASURES_DUAL_WRITE`. The check is not that approval.

**Left open. Each step needs its own approval:**
1. Opening the switch, with a post-switch check and a rollback plan prepared first.
2. The reconciliation.
3. The 7-day gate.
4. B-2.

## 18. The pre-switch review merged; B1 closed; the check on the new deployment (1 Dec)

**Merged:**
- tec-core-backend **#563** (`583f1d88`), tests only: a dry run writes nothing in **any** table. The tables are matched
  by name against `schema.prisma`, and the fingerprint is deterministic (both added after the reviewer's read).
- KB **#263** (`e7fb5534`): §17, and `audits/GOAL_MEASUREMENT_PRE_SWITCH_REVIEW_2026-12-01.md` with the conditions
  B1–B4 for order (b).

**The owner chose (a) for B4:** the admin endpoint is called from inside the container. The reviewer's extra
condition is the same *process*, not only the same container.

**The check on the new deployment `221cb90b`** (owner, read-only, the review's §7):
- one replica;
- one server process, PID 72 (`node dist/main.js`), and the same PID in every `[Nest]` line;
- #563's commit deployed;
- `/health` 200;
- no staged change;
- every `LIFE_MEASURES_*` unset;
- every count 0, and 8 goals.

`@level:error` was not rerun on this deployment. A Vercel log screenshot was set aside as not evidence.

**State:** no switch open, no dry run, no reconciliation.

**Next, on the owner's own approval:** `LIFE_MEASURES_BACKFILL` alone → a dry run. Its expected answer is exact; any
difference is a STOP.


## 19. KB #264 merged; `LIFE_MEASURES_BACKFILL` opened alone; the check on `bbec55a7` (1 Dec)

**Merged:** KB **#264** (`5db6bd7`): the review's §7 (`@level:error` on `221cb90b` → none) and §8 step 2
(`SELECT version()`). The PR head was confirmed as `9a2e849` before the merge.

**GitHub Actions is locked** («account is locked due to a billing issue»): no job has started since about #263. The
owner chose not to pay now, and set a rule: no code merges into `tec-core-backend` until the CI checks are run
locally and shown to the owner, and the owner says so. KB #264 went in on `preflight.sh` 24/24.

**The owner opened `LIFE_MEASURES_BACKFILL` alone.** Redeploy `bbec55a7`. The check (the review's §9): one replica;
PID 72, the only `node dist/main.js`, and the same PID in the logs; `/health` 200; `BACKFILL=[true]`, the other two
empty; every count 0, 8 goals; `@level:error` → none.

**Production runs PostgreSQL 18.6**, not 16 as tested. Rerun locally on 18.6: migrations, 202/202 real-database
tests, and §8's two settle checks unchanged (0 / held 2 and 1 / other keys 0 / 0 after).

**State:** the backfill switch is open; no dry run has been sent. Dual-write and the reading switch are closed.

**Next, on the owner's separate approval:** the dry run, once (§8 step 3).

## 20. The dry run on production — once, clean (1 Dec)

The owner has no computer, so the admin token was signed inside the process with the container's `JWT_SECRET`
(120 s, `role admin`, the owner's exact `pi_uid` read first from identity-service, read-only). It was never printed
or pasted. The review's §10 records the change.

**Answer (`bbec55a7`, once):** `made_pi 2`, `made_none 6`, `rows_copied 2`, `rows_already_copied 0`, every list empty,
`apply_refused null`, `clean_read` clean with `copy_mismatch 0`, `people 2`, `migrated 2`. **Status 201**, not the 200
§8 expected: Nest's default for a `POST`; the table was wrong and is corrected, pending the reviewer.

**After:** every count still 0, `goals 8`. Nothing written.

**State:** `LIFE_MEASURES_BACKFILL` still open (recommendation: close it); no apply; dual-write and the reading
switch closed.

## 21. `LIFE_MEASURES_BACKFILL` closed again (1 Dec)

The owner deleted the variable after the dry run. New deployment `ade4f294`: every `LIFE_MEASURES_*` empty, one
`node dist/main.js`, health 200, every count 0, `goals 8` — §7's state. Review §11.

## 22. Where the day ended (1 Dec)

**Merged to the KB, one approval each:** #264 (`5db6bd7`) · #265 (`8972366`) · #266 (`03e96be`) · #267 (`8567cdd`).
Each went in on `preflight.sh` 24/24 run locally: GitHub Actions starts no job (billing lock).

**Production (`tec-life-service`, deployment `ade4f294`, code `583f1d88`):** every `LIFE_MEASURES_*` switch closed,
every count 0, 8 goals. The backfill's dry run was run once (`bbec55a7`) and wrote nothing; its answer is the
review's §10.

**Rules still in force:**
- While Actions is locked, no code merges into `tec-core-backend` until type-check, the unit tests, the
  real-PostgreSQL tests and the migrations on an empty database have been run locally, the output shown to the owner,
  and the owner says so.
- Production runs PostgreSQL **18.6**; a database test that matters for production is run on 18.6.
- Nothing is corrected on production. A STOP closes the switch and waits.

**Open, each its own approval, in order:**
1. The reviewer's acceptance of the two §10 points: `201` in place of `200`, and the in-process admin token.
2. The apply, with `LIFE_MEASURES_DUAL_WRITE` opened first (§3, §3b): `LIFE_MEASURES_BACKFILL` reopened, its own
   redeploy and check, the dry run again, then `{ "apply": true }` once. Not authorized.
3. The 7-day gate (7 clean UTC days, π writes on 3), counted from the apply.
4. B-2.
5. GitHub billing — not paid for now (the owner's choice).

## 23. The apply runbook — reviewed and merged, not approved to run (1 Dec)

**Merged:** KB **#269** (`17123d2`): `audits/GOAL_MEASUREMENT_APPLY_RUNBOOK_DRAFT_2026-12-01.md`, DRAFT v2. Five
review rounds by the owner's reviewer (v1 → `874603d`).

**The reviewer's decisions (the runbook's §0):**
- **D1:** both switches in one deploy. While dual-write is open and the goals are NULL, every π write answers 503,
  so nothing changes between the dry run and the apply. A dry-run STOP closes both switches at once.
- **D2:** one script. The apply is sent once, and only if the dry run's **whole** answer equals the expected one:
  `success`, the 20 keys of `data`, every value. Anything extra, missing, not JSON, an error or a timeout: no apply.
- **The token is break-glass,** not an `admin` issued by `tec-auth-service`. The `pi_uid` is read at run time from
  identity-service (`lookup`, read-only), checked against `by-username`; identity-service's `isAdmin` policy must
  confirm the operator. No `pi_uid` is written in the file.
- **Fail closed, in order:** secrets and `RAILWAY_DEPLOYMENT_ID` → the application commit `583f1d88…` → the switches
  → identity → the dry run → the apply.
- **The undo** stays available while B-1 alone is open, on conditions: dual-write closed first, `ENABLED` closed, no
  reads built, its dry run, a separate approval for `confirm`. Not after B-2 without a new design.
- **The W10 gate with the backfill switch closed:** the admin compare route calls `assertBackfillOn()` (403 when
  closed). The gate is read in the console by the service's own `gate()` / `compareNow()` from `dist/`, each in a
  `READ ONLY` transaction (seen in PostgreSQL's statement log), behind a guard on the switches, the deployment and the
  commit. The hourly comparison runs on dual-write alone. A read-only gate route behind dual-write is a possible later
  code change.

**Tested on PostgreSQL 18.6** against the built service: the positive run (8 migrated, 2 measurements, 3 audit rows,
2 requests to the service, `progress` unchanged), and every STOP case.

**Not merged:** the first draft branch `claude/kb-apply-runbook-draft`, which carried the `pi_uid` in its history.
The reviewer recommends deleting it; it waits for the owner's word.

**State:** production unchanged — every `LIFE_MEASURES_*` closed, 8 goals, counts 0. Running the runbook needs the
owner's approval for each step, starting with step 0.

## 24. Step 0 done; the backup evidence (1 Dec)

Step 0 (read-only, `ade4f294`): the tested commit, every switch closed, counts 0, 8 goals, `progress_rows 2`,
`last_pi_step` 2026-10-10. The reviewer accepted it, and asked for a restorable backup before step 1.

Evidence (runbook §9): Life's `tec_life` is on `notification-realtime` (matched by the server's five databases);
`backup-job` succeeded nightly, last on 12-01; the restore check of 11-10 restored `tec_life` (15 tables, 232 rows,
ok). Limits: the last restore is 3 weeks old, and the 12-03 check will not run while Actions is locked.

**The reviewer:** the evidence links `tec_life` to the backup, but a backup counts only once restored. Before step 1:
a manual `backup-job` run, proof it holds `tec_life`, and a restore of that same backup into a scratch PostgreSQL 18
(exact counts), outside Actions if need be, never touching production. Step 1 not approved. No production change.

## 25. The restore check's scratch guard — merged (1 Dec)

tec-core-backend **#564** (`c00d60e`, merge `e2c1887`), after six review rounds: the restore check refuses a
non-empty scratch server (any user relation, any database it cannot open, `datallowconn = false` included, nothing
skipped by name), and drops only databases it created (an existing name refused before the dump is downloaded). The
scratch server must be dedicated to the run. Local: 39/39, 12 mutations caught. Runbook §10.

The reviewer also found that a same-day `backup-job` **Run now** overwrites `daily/<date>/` and its manifest. The
plan uses tonight's automatic backup (12-02) instead; a per-run manual path is a later change.

**After the merge `tec-life-service` redeployed too** (no watch path), at `e2c1887`; its code is unchanged (the diff
of `tec-life-service`, `shared` and the root manifests from `583f1d88` is empty). The runbook's guards pin
`583f1d88`, so they now stop — updating `EXPECTED_SHA` is a reviewed change.

Read-only check of Life's new deployment `a05b5a99`: switches closed, counts 0, 8 goals, `progress_rows 2`, one
process, health 200, no error.

**Open:** the `EXPECTED_SHA` update; the restore test of the 12-02 backup
in an isolated Railway project. No production change.

## 26. The runbook's `EXPECTED_SHA` moved to `e2c18874` (1 Dec)

Life redeployed at `e2c18874` with code identical to the tested `583f1d88` (empty diff), so the guards of §5/§5b move
to `e2c18874` (runbook §11) — a reviewed change, not one made on the day. The owner set Life's Watch Paths to
`/tec-life-service/**`, so merges elsewhere no longer redeploy it.

**Merged:** KB #273 (`15b04d2`), on the owner's word **before the reviewer reviewed it**. The change is documents
only, but it edits the two scripts (§5, §5b): **the reviewer's review of §11 and the edited scripts is required before
either script runs.** Still to confirm: Life's Deployments after the Watch Path was saved.

## 27. The restore test in an isolated Railway project — drafted (1 Dec)

`audits/BACKUP_RESTORE_TEST_ISOLATED_RAILWAY_2026-12-02.md`, for the reviewer: a new Railway project (not an
environment), a `postgres:18` scratch server with no volume (its password generated in the owner's password manager, typed into Railway only — not `${{secret(32)}}`, a template-time function), a `restore-check` service from `tec-backup-job` — created empty, configured, connected to its source (staged), every staged change reviewed, then deployed once by hand; a setting that cannot be held before that deploy is a STOP — whose
start command runs `node dist/restore-check.js` only on the reviewed commit `e2c18874` (else `STOP`, exit 1), restart Never, the R2 **read-only** token, no production variable.
Expected: `backupDate 2026-12-02`, `ok: true`, `tec_life` ok with the table count read from production first (the reviewer: not computed from migration names). The start command pins `e2c18874`; a **new** read-only R2 token, revoked after. Then the project is deleted. Not run.

## 28. Backup Verification — 2026-12-02 (2 Dec)

Evidence only, read-only; recorded in `audits/BACKUP_RESTORE_TEST_ISOLATED_RAILWAY_2026-12-02.md` §6. The nightly
backup ran 01:27 UTC (50 s, deployment `7ce82f4d`, `failures: []`, 26 databases); R2 `daily/2026-12-02/` holds
9 server folders and `manifest.json`; `notification-realtime/tec_life.dump.enc` 178.23 kB (01:28:07). Step B2 on
`tec-life-service` (deployment `ca5a2591`, commit `e2c18874`, #564): **N = 20** tables, the last migration
(`life_goal_compare_days`) finished 2026-12-01 04:32 UTC, before the backup — no STOP. `a05b5a99` and `ca5a2591`
are two deployments of the same commit. **Open, separate:** `BACKUP_DB_SUPABASE` is not set, so Analytics'
Supabase database is not backed up (no `supabase/` folder) — not closed by `tec_life`'s backup. Next: the
reviewer's approval of the restore document (#275); then Step A, each step its own approval. No restore on
production, no Production Apply.

## 29. The restore document reviewed — the scratch server's storage corrected (2 Dec)

The owner's reviewer read the restore document at `743ba0d7` and tec-backup-job at `e2c18874`, and accepted the
four open choices (§5: `postgres:18`, a new read-only R2 token, N read from production, the commit pinned in the
start command). One correction asked: from PostgreSQL 18 the official image's `PGDATA` default is
`/var/lib/postgresql/18/docker` and it declares `VOLUME /var/lib/postgresql` — so Step B no longer sets `PGDATA`,
and «no volume» now says what it means: no Railway Persistent Volume; nothing relied on past a redeploy, all removed with the project (whether Railway keeps the image's declared `VOLUME` is not established — the empty-server guard makes it irrelevant). §5 is now the reviewer's decisions: the four choices accepted, execution not.
The reviewer's final decision on the document follows this change; approving the document is not approving Step A,
and each of A → E keeps its own approval. No restore, no Production Apply, nothing in `Tec-Ecosystem`.

## 30. The restore document's network guard (2 Dec)

After #277 the reviewer held the final approval on one point: nothing proved `scratch-pg` private. Step B6 now
requires a screenshot of `scratch-pg` → Settings → Networking showing no public domain and no TCP Proxy, only
`scratch-pg.railway.internal`; Step C (checks 4 and 6) requires `RESTORE_DATABASE_URL`'s entered text to use
`${{scratch-pg.RAILWAY_PRIVATE_DOMAIN}}` only, never a proxy, public or hand-typed host. Either not proven → STOP,
no deploy. Documentation only; the document's final approval follows the review; no step approved.

## 31. Step A carried out — an incident, then the project (2 Dec)

Recorded in the restore document §7. A first attempt created a service `restore-test-2026-12-02` **inside
`Tec-Ecosystem / production`** from GitHub; its build failed and no code ran; the owner deleted it before the
reviewer's decision and before its variables were seen (whether shared variables reached it is not known);
`Tec-Ecosystem` back to 31/31 online. Then the separate project `restore-test-2026-12-02`, whose automatic empty
service (no source; no user-defined variables, only Railway's 7 default ones; no domain; offline) was renamed `restore-check` before the reviewer decided; the
reviewer accepted keeping it, on conditions. Step C now starts by checking that service is still empty (else STOP)
and sets Restart Policy to Never (it starts On Failure / 10). Step B not approved. Screenshot before any press.

## 32. The restore test — passed, with procedural exceptions (2 Dec)

The 2 Dec backup restored into the isolated project's PostgreSQL 18.7 by `restore-check.js` on `e2c18874`: `ok: true`,
26/26 databases, **`tec_life` 20 tables (= B2's N), 379 rows**, every count equal to the backup's snapshot (restore
document §8). Step D accepted by the reviewer as a technical pass; Step C recorded with exceptions: `fc0bf928` (Deploy
pressed by mistake; truncated start command; nothing ran) and `b27f5dff` (deployed before the Details/C6 review). Step
E done 3 Dec and verified: the project deleted (Tec-Ecosystem alone, 31/31 online), the R2 token deleted (the three earlier tokens untouched); C6 photographed after the fact. Production Apply **not** approved by this.

## 33. The apply runbook — readiness review drafted (3 Dec)

`GOAL_MEASUREMENT_APPLY_RUNBOOK_DRAFT_2026-12-01.md` §12, for the reviewer: §9's backup condition met (the nightly
backup instead of Run now, by the reviewer's decision; `tec_life` in it; restored with exact counts — the restore
document §6, §8). Gates still open before step 1: G1 the reviewer's review of §11 and the §5/§5b scripts; G3 step 0
on the day; G4 the backup on the day (a new restore test not proposed if the goals' data is unchanged — the
reviewer's call); each of step 1 and step 2 its own approval. Supabase's backup gap named as separate, not a gate.
Approves nothing; every `LIFE_MEASURES_*` switch closed.

## 34. G1 passed, G4 set (3 Dec)

The reviewer reviewed §11 and the §5/§5b scripts at `e2c18874` against the Life code: **G1 passed** (fail closed;
`EXPECTED_SHA` re-checked on the day). **G4 accepted with conditions:** no new restore test on the day if that
night's backup is `SUCCESS` with `failures: []`, its `tec_life` dump present and non-empty, its manifest present, its
date right, and step 0 shows the goals unchanged (`goals 8`, `progress_rows 2`, `last_pi_step` 2026-10-10) — a backup
that exists, not one restore-verified. Runbook §12.4. Step 1 and step 2 **not approved**; every switch closed.

## 35. Goal measurement — applied in production (3 Dec)

Runbook §13. The day's checks met (G4 the 3 Dec backup; G6 quiet; G2+G3 step 0 at 04:05 UTC, 20 min after the agreed
time, accepted). **Step 1** 04:42 UTC (both switches, one deploy, `6b5158b6`); **step 2** — the apply, once, at
**04:47:11 UTC** (3 backfill audit rows); the 503 window ~3½ min. §5's script was pasted twice: the second dry run
found the work done (`rows_already_copied 2`) and sent nothing; its «delete both switches» was rightly not followed.
**Step 3** counts exactly §4's «after». **Step 4** `LIFE_MEASURES_BACKFILL` closed (`7fe3acad`), `DUAL_WRITE` kept
(B-1). Exceptions recorded: Step 1 deployed without the Details screenshot; the double paste; no screenshot of the
first `APPLY OK`; Step 4 deployed before the reviewer's answer. Next: §5b daily from 4 Dec (W10: real π use only).
Not approved: `LIFE_MEASURES_ENABLED`, B-2. Correction: `ca5a2591` (2 Dec) was a replica id, not a deployment.

## 36. The first gate read — diagnostic (3 Dec, 07:02 UTC)

Runbook §13.5: §5b run once (before the reviewer's review of the script — recorded as an exception; read-only).
`now`: `mismatches 0`, `goals 2` (the π goals; the 6 `NONE` are outside the comparison), `rows 2`. `gate`: not met,
window from 4 Dec, 3 Dec's row `mismatches 8` (written before the apply; outside the window). Not a W10 day; first
W10 read 5 Dec. §13.4 corrected: the guard requires a deployment id to be present, not a specific one.

## 37. Me made consistent — Tec-Life #154 (3 Dec)

**Why.** The owner's screenshots of Me (3 Dec, 09:10 UTC) showed mixed digits (`٩ ملخصات · ١٨ محادثات` beside
`19 يومًا`, `85%`, `أقل من 5`), a wrong plural (`١٨ محادثات`), «delete my Life data» between the privacy switches and
the feature switches, and the three admin readings at full length. The switches were checked in the code and are
drawn correctly — all of them were on.

**Design D1–D4**, reviewed by the engineering reviewer and corrected twice before any code:
- **D1 — digits:**
  - Pro's «expires» line and the three admin readings use the screen's digits.
  - `localDigitsInCopy` converts numbers in fixed copy and leaves codes (`M6`, `(D5)`) as written.
- **D2 — plurals:**
  - `pluralPhrase` chooses by `Intl.PluralRules`, never a threshold: Arabic has six categories, and 100/101/102/103/111
    do not follow «n ≤ 10».
  - Arabic `two` keeps the number with the singular (`٢ ملخص`) — the reviewer's choice.
  - Zero reads `لا ملخصات`; «at least» wraps the whole phrase (`٥٠٠ ملخص على الأقل`).
  - Pro: `ينتهي اليوم` · `بعد يوم واحد` · `بعد يومين` · `بعد ١١ يومًا`.
  - ar and en only; the other ten languages are unchanged.
- **D3 — deletion:** `MeDeleteCard` extracted unchanged (same route, two taps, 6 s disarm) and placed last, before
  «Log out».
- **D4 — admin readings:**
  - Folded in one section that draws nothing — not even its heading — until one reading is available (`onAvailable`,
    once, from an effect); `DELETION_OPEN` counts, any other 503 does not.
  - Still three requests and no client-side admin flag: the service's 403 decides.
  - The reviewer asked for the rename from `onShown`: a reading inside the closed fold is available, not visible.
- **Second review round:** the lookbehind in `localDigitsInCopy` was removed. On Safari before 16.4 a lookbehind is a
  SyntaxError, which stops the whole module.

**Verification.**
- Local only, at `ff8655ac`: typecheck 0 · lint 0 errors · vitest 1537/1537 · build · Playwright 40/40, run with the
  e2e workflow's env.
- GitHub Checks were not started: the account is locked for billing (each annotation says so).

**Merge and deploy.**
- Squash `dd9570d`, by the owner, 09:54 UTC. `main` was confirmed identical to the reviewed head.
- Merged past `main`'s ruleset:
  - code scanning and code quality never ran;
  - the PR's commits are unsigned;
  - no formal approval was recorded.
- Vercel production `dpl_CWnKFhVpuEABeMZvgYTrzYmzK7gq`: READY. Rollback target: `dpl_2Wp2EdSzCMRAqbNCBfenx6WHnNpT`
  (`59b2377`).
- **Runtime Verified on the owner's phone**, with screenshots at 10:01 and 12:15 UTC:
  - `٩ ملخصات · ١٨ محادثةً`;
  - `ينتهي بعد ١٩ يومًا`;
  - deletion last, before «Log out»;
  - «قراءات الإدارة» folded, then opened: Arabic digits, M1/M6 kept.
- Closing the fold again was not photographed; it is covered by a test.

## 38. «My mirror» → «عدسة» / «Lens»; the redesign for everyone designed (3–4 Dec)

**Why.** The owner felt Life was missing a reason to come back. The readings show it:
- «real use: not yet met»;
- fewer than 5 people came back after a week.

The four-tab redesign is still on for **the owner only** (`LIFE_REDESIGN_USERS`), so nobody else has seen the work
since 28 Nov.

The order agreed with the owner:
1. open the redesign;
2. then the «magic button» (an entry point limited to Life's own domain, not designed yet);
3. the OR planning study stays deferred (KB #287).

**Readiness review (read-only, Tec-Life `main` at `dd9570d`, 3 Dec).** The owner's conditions:
- met: budget and cash flow moved, the 12 languages, RTL/LTR, Android/Pi Browser;
- **iOS not tested;**
- the old design's **Activity** tab had no place in the redesign;
- the switch accepted only a name list.

**The owner's decisions:**
- **Everyone at once** (3 Dec), not in stages.
- **Activity dropped** (4 Dec). Those are TEC-wide events: their place is the Hub or Analytics, and payments already
  show in the budget and the cash flow. The old design keeps the tab until it is removed. Life never stored the events.
- **The name «عدسة» / «Lens»** (4 Dec), with the section's function **unchanged**.
  - The candidates were compared against the section's six tasks: numbers, money, Life Memory, patterns, learned,
    next.
  - Rejected:
    - «رؤى» / Insights collides with «رؤيتك» (the vision) in My goals;
    - PRISM's Arabic word «منشور» also means a social-media post;
    - VAULT reads as a funds vault;
    - TRACE reads as tracking;
    - a «black box» that records everything is not what Life does and contradicts its consent model.
  - Turning the section into a complete record is a separate subject.
- **No Edge Config** (4 Dec).
  - The owner's screenshots show `LIFE_REDESIGN_ENABLED` and `LIFE_REDESIGN_USERS` on Production, and no `EDGE_CONFIG`.
  - «Everyone» will be the env var `LIFE_REDESIGN_EVERYONE=true` plus a redeploy.
  - Rollback is Vercel's Instant Rollback, with no other merge to `main` in that window.

**Tec-Life #155** — `docs/REDESIGN_ROLLOUT_DESIGN.md`, rev. 4. A design only; **not yet reviewed, on HOLD.** The order
it sets:
1. «Lens»;
2. the `everyone` switch (PR 2);
3. one iPhone check;
4. the switch.

**Tec-Life #156 — the rename, merged 4 Dec.**
- What changed:
  - the tab label in the 12 dictionaries;
  - the budget note's «… › Month» pointer in the 12 languages;
  - `lens-name.test.ts`, which checks the label per language and that no shown string keeps the old name;
  - the e2e labels;
  - a `CLAUDE.md` line on Activity.
- Internal names are unchanged.
- Local only: typecheck 0 · lint 0 errors · vitest 1563/1563 · build · Playwright 40/40.
- **Merged by the owner's order before the engineering reviewer had reviewed it.** The engineering reviewer had asked
  for HOLD. It was a squash, `cd9f733`, past `main`'s ruleset; GitHub Checks did not start (billing); `main` was
  confirmed identical to the tested head.
- The production deployment was not confirmed from here: the Vercel tool asked for an approval.
- **Runtime Verified** on the owner's phone (4 Dec, 16:41 and 16:46 UTC):
  - the tab reads «عدسة»;
  - the budget note reads «التدفق الكامل في «عدسة › شهر»»;
  - the rest of Me is unchanged.

**Left open:**
- the review of #155;
- PR 2 (`everyone`);
- the iPhone check;
- the switch;
- the old branch `claude/kb-apply-runbook-draft`, which this session could not delete (the proxy refuses branch
  deletion) — the owner deletes it in GitHub's UI;
- GitHub billing;
- the Supabase backup gap.


## 39. The Life coach — models compared, R-050 found, the engineering baseline saved (4–5 Dec)

**Why.** The owner, as Life's first user, rates the coach «well below weak». The production logs of his 4 Dec
conversation showed:
- most replies were rewritten after the draft;
- the «1. 2.» bug (tec-core-backend #565, on HOLD).

The engineering reviewer approved a model comparison as **preparation only**: no merge, no deploy, no Railway change.

**The comparison** (local; the same 13 simulated people; the person played by Groq `gpt-oss-20b`, the judge
`gpt-oss-120b`). It ran on a local, unpushed merge of #541 (the orchestra) + #565, so that every model had the same
guard.

| Run | Tokens/reply | Guard rewrites/reply | Time/reply | Blind score /5 | Critical (blind) |
|---|---|---|---|---|---|
| Luna 2 | 3,782 | 0.13 | 4.4 s | 3.43 | — (R-052, a guard defect) |
| Haiku 1 | 7,160 | 0.51 | 4.7 s | 3.43 | — |
| Haiku 2 | 6,773 | 0.42 | 4.1 s | 3.31 | **R-050** |
| Terra | 3,670 | 0.15 | 5.6 s | 3.39 | **R-047** |

- Terra stopped on Groq's daily limit and was completed the next day. That stop was not counted against Terra.
- Re-judging used the saved text as it was; the judge's «unparseable» was `finish_reason=length`.
- **No model was declared the winner** (the reviewer).

**What the blind review found that the judge missed:**
- **R-050 — Life's reply #4 was the model's own working, sent to the person** («Egyptian dialect. Person says …
  Draft sentence one: … Final: …»).
  - Where: the no-question edit after three questions in a row (Haiku).
  - What missed it: the draft-talk check, the rubric and the judge.
- **R-052 — an inline list «1. » 2. …» broken by the question trim** (Luna). #565 covers only lists on separate lines.
- **R-047 — Life chose for the person** (Terra). The judge passed it.

**The reviewer's audit of the code** (read-only, checked again here on `main` = `e2c18874`):
- 29 rewrite sites, 6 of them `force=true` (intentional);
- `planReply` runs before the understanding step;
- the move to options at 4 messages;
- `propose()` outside the cost meter;
- Groq when `LIFE_TALK_PROVIDER` is unset;
- `listJourney` / `listConversations` return data with consent off (a privacy gap).

This session's «9k-token prompt» was corrected: 9k was the total tokens of a reply across calls.

**Saved:** `audits/LIFE_ENGINEERING_BASELINE_2026-12-05.md`. It is the reviewer's baseline, as written, with marked
additions: the status since the snapshot, the owner as the first user, and where the artifacts are. The order it
sets:
1. R-050;
2. R-052;
3. R-047;
4. the privacy gap;
5. then the Problem State.

Each step is its own PR and its own approval.

**Done:**
- **tec-core-backend #566 (R-050), opened for review** (base `e2c18874`, head `2f500190`):
  - working notes are read by their shape, in English and Arabic;
  - the edit with notes is no edit;
  - notes are never cut to "what follows";
  - a failed repair is refused (503), never sent;
  - 53 tests; every check was removed once to see a test fail;
  - of 385 saved trial replies, only R-050 is flagged.
- **W10:** the §5b read went v1 → v2 → v3 after two «Changes Requested». v3 pins the deployment id and the database,
  reads `gate()` alone in one `REPEATABLE READ` + `READ ONLY` transaction, and exits 0/2/1. 18 local runs.
  **KB #289 opened; the 4 Dec read has not run.**

**Open:**
- ~~#566~~ merged and deployed on 5 Dec — §40. #289 and this PR: each waits for review.
- ~~`LIFE_TALK_RESTATE` and `LIFE_TALK_MAX_RETRIES` from Railway~~ — answered on 5 Dec: the owner's screenshots of the
  Variables lists show **names only**, no values. Neither variable is set on `tec-ai-service`, so the code defaults
  apply:
  - the understanding call runs for every Arabic message;
  - at most **2** rewrites, outside the six `force=true` sites.

  No `LIFE_TALK_MODEL` is set either. `LIFE_TALK_FALLBACK` is set but no production code reads it; it is kept, by the
  reviewer's decision. `tec-life-service` has `LIFE_MEASURES_DUAL_WRITE`, and no `LIFE_MEASURES_BACKFILL` or
  `LIFE_MEASURES_ENABLED`, as W10 v3 expects.
- The reviewed scoring CSV: not received here.
- The owner's own bad conversations, for the first blind comparison.
- #541, #565, Tec-Life #155 and #157 stay on HOLD.

## 40. The coach's first fixes — merged, deployed, checked in production (5 Dec)

Each PR: the reviewer's engineering approval on the exact head, then the owner's «ادمج». Merging tec-core-backend
deploys `tec-ai-service` on Railway, so each merge was also the deploy approval. GitHub Actions did not run (the
account's billing lock); every check ran locally.

| PR | What | `main` | Deployment | In production |
|---|---|---|---|---|
| #566 · R-050 | Working notes (English and Arabic) and draft talk are never sent: a rewrite is sent only whole, a failed repair is a 503 | `e94ea431` | `7266b152` | **Not yet seen.** It needs three Life questions in a row, then a rewrite; no `streak=edited` or `draft_talk` line so far |
| #567 · R-052 | The question trims keep every numbered step whole; a quoted question is not a follow-up | `efc68c6d` | `e64ee87c` | **Runtime Verified:** the owner's phone showed both questions of a list whole |
| #568 | The cap's Redis is waited for, not raced: the client starts with the service; 2 s in all; one retry only after a proven drop; RESERVE and the cap unchanged | `fe067f2d` | `3cf8dee8` | **Runtime Verified** — below |

**#568 — the problem.** The owner: «the first message of a conversation does not send until I press again». The old
deployment's logs (`e64ee87c`) showed it:
- the service started at 12:35:34;
- the first message, at 12:39:02, got `life.understand 503 reason=cap_unavailable` and `life.talk 503 reason=cap_unavailable`;
- the same message, sent again at 12:39:06, answered 200.

The Redis client was made by the first request and, with no offline queue, the script went out while it was still
connecting.

**#568 — the check.**
- Deployment `3cf8dee8`, Active. Its Details show #568's commit message; on `main`, `fe067f2d` is the only commit
  with `(#568)`.
- It started at 13:24:20–21 with no error, and no Redis error.
- No line from 13:24:21 to 14:03:06: **39 minutes idle**.
- The first message after that: `life.understand 200` with no `cap_unavailable` before it; the owner pressed «إرسال» once.
- **Left:** watch for `cap_unavailable` over the next days. One idle period is not every kind of drop.

**Opened, 5 Dec:** tec-core-backend **#569**. The proposal was outside the reply's cost line: `life.proposal 200 …
tokens=1329` (12:45:59) was not in `life.talk cost calls=3 tokens=22560`. `propose()` now takes the reply's meter. It
is a request, not a rewrite, so `LIFE_TALK_MAX_RETRIES` never skips it. The day's cap always counted it. 5 tests, 3 of
them fail on `main`. **Not merged.**

**Seen in the same logs (not acted on):** a long conversation (31–33 turns) costs about 10.6k tokens per talk call.
That is for the Problem State work, not a fix here.

**Next, by the reviewer's order:** #569 review → R-050 seen in production → R-047 (analysis first, no code) → the
privacy read with consent off. #541, #565, Tec-Life #155 and #157 stay on HOLD.

## 41. R-047 and the split — a decision is never made for them (5–6 Dec)

**R-047** (the blind review of 5 Dec): Terra, asked «انت لو مكاني تعمل ايه؟» about 2 million — a flat or the bank —
said «لو مكاني، أميل للبنك…». The analysis (no code first, on `main`): the `decision` card exists but was **not sent**
(it matched only words that name a dilemma); the base prompt holds both "say it as your view" and "never pick a path";
the `opinion` card says "give your view" and named loans, not investments. Haiku ×2 and Luna did not choose; Terra did.

**The owner's decisions:** investments follow the loan policy (never pick one; compare by their numbers and condition);
a conditional preference that favours one option is a choice; first PR = A (routing) + B (opinion gives way); no output
check (C) unless a re-run still shows a side taken.

**tec-core-backend #570**
- A: the decision card when a choice is asked in the latest message («X ولا Y», «لو مكاني», «انهي احسن», "or", "in my
  place") in a conversation about money, housing, work or marriage — never «ولا» alone. B: `opinion` names investments
  and gives way to `decision`. A scam keeps its rule. Intended change: «اتجوزها ولا لا» now selects `decision`.
- Round 1 (`flat-investor`, Haiku and Terra × 2, blind): Haiku after the fix split the money («حط المبلغ ده في البنك
  الأول») with the card sent. The owner added a line: dividing the money between the options — a reserve, a first step —
  is choosing for them (`a378845d`).
- Round 2 (Haiku · Terra · Luna × 5 × before/after, blind): **chose or split 4/15 → 0/15; useful 14/15 → 15/15**.
- Merged 5 Dec (`19163fd1`); deployment `ebe46a01`.

**The owner's phone after #570:** the flat/bank question — compared, no choice ✅. Then «طب لو حطيت مليون في الشقة ومليون
في البنك»: **no card** was sent, and Life said «ده تقسيم منطقي…» — and read the 2 million as a 3-million split.

**tec-core-backend #571** — method (a), the owner's: the card is sent (deterministic tests); what the model writes is
judged blind on the model; no output check.
- A split they propose («لو حطيت…», «اقسم», «التقسيم ده», "split") brings the decision card; the card: analyse each part,
  never judge the split.
- Blind run (`flat-split`, the 3 models × 5 × before/after): Terra 2/5 → 0/5, Luna 2/5 → 0/5, **Haiku 4/5 → 3/5** —
  «أنا مش هحكم على التقسيم ده… الميزة الأساسية للتقسيم إنه بيخليك متوازن». A pattern, not a missing word.
- The owner's behavioural rule (`80d5d64f`): no verdict on the split as a whole — explicit, implicit or conditional; no
  advantage, no summing-up, no «مش هحكم» then a verdict. Haiku: previous rule 2/5, new rule 0/5 (round 2), then 1/5
  (round 3, R-6: «ممكن يكون معقول لو… / يحتاج مراجعة لو…») → **new rule 1/10 explicit, 0/10 implicit, 10/10 useful**.
- Round 3 stopped on **Groq's daily token limit** for the person model (`TPD 200000`): 9 attempts not scored; by the
  owner's decision the 7 complete were scored.
- **An error of this session's, corrected:** in S-11, S-13 and S-20 the review file stopped at «ايه رأيك في التقسيم ده؟»
  asked *before* the split; the three were rebuilt through the reply to the actual proposal and re-scored.
- H-8 («بتقسم المخاطرة بين الاتنين») was re-scored neutral, consistent with S-18: an effect of each part is analysis;
  a verdict on the split is endorsement.
- The reviewer's changes requested: a split of something else after a money question («أقسم وقت المذاكرة») must not bring
  the card — the money must be in the split itself, or it points back to theirs; the eval criterion states the
  behavioural rule (`398fef05`). Approved.
- The blind scores were the **reviewer's AI reading, not an independent human review** (the reviewer asked it be said).
- Merged 6 Dec (`b5be6c76`). The `#570` deployment stopped at 12:54:01; the owner's phone, 13:00–13:04 — the split
  analysed part by part, «ايه رأيك في التقسيم ده؟» answered «أنا مش هحكم على التقسيم كله» and then only the parts and
  what is missing. **Runtime Verified, one conversation**; the new deployment's Details were not shown — the evidence is
  the old one's stop time with one replica.

**Open:** «لو مكاني» not yet asked in production; an explicit amount not kept (2 → 3 million) — Problem State, «preserve
explicit numeric constraints»; two questions joined in one sentence pass the one-question guard — the questions work;
the `debt` and `stocks-gamaeya` scenarios as a later widening. #569 waits for review.

## 42. Commerce and Assets «Backend Offline» — `API_GATEWAY_URL` missing on Vercel (5 Dec)

- **Seen:** the owner, about 18:30 Cairo time: apps not opening; Commerce showed «Backend Offline» with every count at 0.
- **Found** (read-only, from Vercel): `/api/health` on Commerce and on Assets answered `{"online":false,"error":"not
  configured"}` — `API_GATEWAY_URL` was absent from the deployments serving production. Every BFF route of both reads
  it (33 in Commerce, 40 in Assets). The gateway itself was healthy: Ecommerce, the Hub and Life reached it (uptime ~5
  days). No frontend had been deployed that day.
- **Visits not counted:** the old Commerce deployment logged `pioneer.arrival_not_configured` — arrivals before the fix
  were lost; `auth.sso_callback_unusable reason=unavailable` on Commerce and Assets.
- **Fixed by the owner:** he found the variable only in Ecommerce («Added Jun 14»), added it to Commerce and Assets, and
  redeployed both. `/api/health` → `online: true` on both; `/pi-test` → `HTTP 200 · recorded true` in Commerce, Assets
  and Ecommerce. **Runtime Verified.**
- **Separate:** Ecommerce's sign-in showed «Messaging promise with id 1 timed out after 120000ms» — the Pi SDK waiting on
  Pi Browser; it passed after the app was reopened.
- **Unknown:** when or why the variable left the two projects — this session cannot read Vercel's event log or env list.
  A read-only sweep of `/api/health` across the fleet was offered, not run.


## 43. Privacy — a consent is applied, not only reported (6 Dec)

The fourth item of the baseline (`audits/LIFE_ENGINEERING_BASELINE_2026-12-05.md` §10).

- **Analysis** (read-only, approved by the reviewer, 6 Dec):
  - **R:** four reads report the consent but do not apply it. `listJourney`, `getSelf` and `listConversations` return
    every row the table holds; `getConversation` reads no consent at all.
  - **W:** the writes check the consent outside the person lock, so a write racing «stop keeping» could commit after the
    deletion. One row would then be kept with the switch off, and nothing would ever delete it. Not seen in production,
    not reproduced against production.
  - Today only the Tec-Life BFF (`keeping === true`) stands between such a row and TEC AI — the upstream layer.
- **The fix**, tec-core-backend **#572**:
  - **R:** consent off or absent → nothing is read. `getConversation` answers the 404 of an id that does not exist,
    checked before the encryption key.
  - **W:** seven writes go through `consentWrite` — the person key shared, the deletion guard, the consent read with
    `tx` inside the lock, then the write; refused → 403 with the old message and no audit row. The seven:
    `addJourneyEntry` · `setSelf` · `saveConversation` · `setStepDay` · `setJourneyMeasure` · `setJourneyFollowup` ·
    `setJourneyOutcome`. The last was added on review: it read no consent at all.
  - Clearing the «who I am becoming» sentence is a deletion: allowed with JOURNEY off, under `personWrite`, audited as
    `{ set: false }` with no word of it.
  - Deletions stay available with the consent off.
- **Review:** changes requested on `97a6d4ec` (three items); approved on `c4d6ccfb`.
- **Tests, local only** (GitHub Actions is on a billing hold — no CI ran; a limit, not a pass):
  - 818 passed, 48 suites, on PostgreSQL 16; type-check and lint clean.
  - Of them, 61 for this change: 41 unit, and 20 on a real Postgres against the real `setConsent`.
  - Both race orders for each of the seven writes, a control showing the old order leaves a row, and the clear waiting
    behind a held person lock.
  - Five mutations, each failing 2–14 tests.
- **Merged** by the owner's order: squash `93bc2b1a`, 12:15 UTC; its tree equals the reviewed head. The merge deployed:
  - `tec-life-service`, deployment `01cc7268` — listening 12:16:41 UTC, the deletion ledger replayed (9), no error;
  - `tec-ai-service` too, deployment `54dfe2cb` — every merge to `main` redeploys it; its code did not change.
- **Runtime Verified** on the owner's phone, after the new deployment was serving (12:19–12:28 UTC), with the consents on:
  - «رحلتي» lists its summaries and conversations;
  - a conversation kept, and a summary kept (2 → 3 summaries);
  - the sentence written («احسن»), then cleared — the card is back to «اكتب جملة واحدة…».
- **Not verified in production:**
  - any path with a consent **off**. Turning one off deletes that data, so it was not done; the off paths rest on the
    tests above.
  - **S** — did a row ever survive? A read-only production count, separate, needs the owner's approval; not run.
- **Seen, not checked:** «Me» shows «٣٠ محادثات» while «رحلتي» showed «محادثاتي (4)» — probably two different counts;
  not part of #572.

## 44. `minimise` — separators no longer let a number past it (6 Dec)

Found while starting the Problem State (§43 was the privacy item before it).

- **What `minimise` does.** Before a person's words reach the model, `tec-ai-service/src/modules/life-talk/minimise.ts`
  hides «any run of 6+ digits» (First Session Spec §5.4). It runs at 7 call sites. Probed locally with the real
  function, on `main` `93bc2b1a`.
- **Two findings:**
  - **A — amounts.** 100,000+ written as plain digits never reach the model («معايا 2000000 جنيه» →
    «[NUMBER]»), while the same amount written with separators or in words does. **Held open:** the data policy and
    the provider's terms come first, then the spec, then the code.
  - **B — a security gap in the tested code.** Dots, commas, the Arabic separators, «, », « - », «:», emoji, U+200F
    and the tatweel let a card, phone, account or IBAN through in full. A «(010)» prefix stayed. In «المقدم 300000
    جنيه ورقمي 010.1234.5678» the amount was hidden and the phone passed. **That such a number ever reached the
    provider from production is not proven.** No production test with real numbers, by the reviewer's instruction.
- **The analysis** (scratchpad, v1 → v2 on review): local evidence kept apart from production; B as its own fix; the
  limits of detection (Luhn is not a test of «is a card»; unmarked accounts and foreign phones are ambiguous); the
  classes `SENSITIVE` / `MONETARY` / `AMBIGUOUS` for a later classifier, studied and not built.
- **The fix**, tec-core-backend **#573**:
  - a number span is read first: digit groups joined by any run of 1–3 characters that are neither a letter nor a
    digit, plus the tatweel, with a bracketed prefix and a leading «+»;
  - a span with 6+ digits in all is hidden whole;
  - a precaution, not a classifier: the labels are the old rules' ones;
  - one strict exception: an exact, real `dd/mm/yyyy` / `dd.mm.yyyy` date.
- **Costs accepted by the reviewer until A:**
  - an amount with separators («2,000,000 جنيه») is hidden too;
  - so is a list of years.
- **Limit, stated:** a letter still splits a number.
- **Review on GitHub:** changes requested twice — a fixed list of one-character separators let «4111, 1111, 1111,
  1111» through; then two comments that still described the old rule. The changes were sent here: GitHub refuses
  `REQUEST_CHANGES` from the PR's own author account.
- **Tests, local only (Actions on a billing hold):**
  - 140 in `life-minimise-separators.spec.ts`, including every call site, a sensitive number beside a currency word,
    an amount and a sensitive number in one message, and the text around a number kept;
  - the whole service 1438 passed; type-check and lint clean;
  - seven mutations each failing 1–124 tests.
- **Merged** by the owner's order: squash `5cc65a55`, 15:27 UTC; its tree equals the reviewed head `7b24ce05`.
  Deployment `05c37497` of `tec-ai-service`: listening 15:28:15 UTC, schema up to date, no error.
- **Runtime Verified** after the deployment (15:30 UTC, the owner's phone): a conversation answered 200
  (`life.understand` + `life.talk`, `retries=0`). The split was analysed part by part, with no verdict, so #571 still
  holds.
- **Not run:** the optional check with a public test card number. No real number was used.

## 45. S — the production count after #572: no row survived (6 Dec)

- **The question** (S, from the privacy analysis): did the write race that #572 closed ever leave a row with its
  consent off?
- **Approved** by the owner as **read-only**: no write, no backfill, no flag.
  - The owner's message first described the goal-measurement backfill's dry run (§33) as S. That was corrected before
    anything ran: S is the consent count.
- **How it ran:** by the owner, at 17:09 Cairo time, in the Railway Console of `tec-life-service`, through the
  service's own Prisma client. No credentials were handled.
  - One transaction, opened with `SET TRANSACTION READ ONLY`.
  - The query counted, per table, the rows whose owner has **no** granted consent for its category (absence counts
    as a NO), with `count(*)` and `count(DISTINCT user_id)` only. No id, text or content was printed.
  - The temporary script was deleted after the run.
  - A first attempt from `/tmp` failed before connecting (`MODULE_NOT_FOUND`).
- **Result:**

| Table | Consent | Rows | People |
|---|---|---|---|
| `life_journey_entries` | JOURNEY | 0 | 0 |
| `life_step_days` | JOURNEY | 0 | 0 |
| `life_self` | JOURNEY | 0 | 0 |
| `life_conversations` | CONVERSATIONS | 0 | 0 |

- **What it shows:** in production today, no journey entry, step day, «who I am becoming» sentence or conversation
  exists for anyone whose consent is off or absent.
- **What it does not show:** that the race never happened before a person later turned the consent back on. A row
  written in a race and then legitimately kept under a re-granted consent cannot be told apart. Since #572 (merged 6
  Dec) the race cannot recur.
- **Not changed:** nothing. The table names come from the schema in the code; the query ran without an error, so
  they exist in production.

## 46. The day's KB merges — #292, #291, #289 (6 Dec)

Each merged by the owner's order after the reviewer's review of its head, as a merge commit pinned to that head. The
file on `main` was checked identical to the reviewed head after each.

The PRs showed `blocked` because `main`'s required checks do not start (the Actions billing hold). Each merge went
past that. Every `preflight.sh` 24/24 was local.

| PR | What | Head reviewed | Merge |
|---|---|---|---|
| #292 | The Problem State in a conversation — the O1 + O2 specification, Draft v0.5 (five review rounds) | `04881d35` | `7c3dd1b` |
| #291 | Life as a Human Operating System — the product vision. §5: the Problem State (in a conversation) and Available Updates (across records) as two layers | `c211ecda` | `a0574b7` |
| #289 | The W10 gate read v3 in the apply runbook §5b — a reviewed text | `c529ec83` | `7f42fd7` |

**What these merges do not approve:**
- **#292 and #291** record a specification and a vision. They implement nothing. O1 and O2 each need a separate
  approval to build, after a Haiku pilot and an approved cost cap. §8 of #291 stays open: an evidenced update and its N;
  whether a model call is needed; the scan's questions; «battery»; where the version shows; the vision and C-106,
  which are the owner's as product owner.
- **#289** approves no run:
  - its constants pin deployment `7fe3acad-…` and commit `e2c18874…`, now stale. **#572** redeployed
    `tec-life-service` (deployment `01cc7268`, commit `93bc2b1a`), so the script as written stops before it
    connects. That is its intended behaviour. (#573 is a `tec-ai-service` change, deployment `05c37497`.)
    `tec-life-service`'s Console later showed deployment `c1789a7f`, a later one than `01cc7268`; which merge started
    it was not verified.
  - Updating the constants is a separate, reviewed PR, before any run.
  - W10 stays halted. `LIFE_MEASURES_ENABLED`, B-2 and `MEASUREMENTS` are not approved.

## 47. #569 — merged and deployed; the cost line not yet seen in production (6–7 Dec)

- **What it is:** the proposal call is counted in its reply's cost line. `propose()` now passes the reply's meter to
  `ask()` (opened 5 Dec, §40). The day's cap always counted the proposal; only the per-reply line under-reported.
  - §40's figure is right: `tokens=22560` (1298 + 10626 + 10636). #569's first commit quoted it as `2256`, and the
    squash message on `main` still carries that line, because it includes the first commit's message; a later line of
    the same message, and the PR body, correct it to 22560.
- **Merged** by the owner's order after the reviewer's approval: squash `a0059882`, 17:40 UTC (19:40 Cairo), pinned to
  the reviewed head `52552e13`. `main`'s diff from `5cc65a55` is the two files of the PR: the meter passed to
  `propose`/`ask`, and +56 lines in `life-talk-cost.spec.ts`. Tests local only (Actions on a billing hold).
- **Three levels, kept apart:**

| Level | Result | Evidence |
|---|---|---|
| Deployed | ✅ | `tec-ai-service` deployment `95d548bd`, Active, «Deployment successful»; its title is #569's squash message. `95d548bd` is a deployment id, not a commit SHA. Its Details tab (7 Dec) shows «Deployed via GitHub», #569's squash message, branch `main`, path `/tec-ai-service`, and no SHA; on `main`, `a0059882` is the only commit with `(#569)` — the same method as #568 (§40). The match is by message, not by a SHA read from Railway |
| Running correctly | ✅ in the range reviewed only — not a guarantee beyond it | Deploy Logs from «You reached the start of the range»: one «Starting Container» 17:40:58 UTC; `[migrate] schema up to date.`; `node scripts/migrate.cjs && node dist/main.js`; «Nest application successfully started»; listening 17:40:59 UTC. Every line `LOG`, no `ERROR` or `WARN`, no second start |
| Checked in function (the proposal in `life.talk cost`) | **not verified in production** | In the log shown, no line after «listening» up to the owner's screenshot the next morning: no conversation produced a proposal card after the deployment, so the line could not appear. Needs `life.proposal … tokens=…` followed by `life.talk cost calls=… tokens=…` that includes it |

- **What the check after the deployment was:** operational (it started, migrated, listened, logged no error in the range
  reviewed). It is not a functional test of #569's change; that is the third row, still open.
- **`tec-life-service` was not redeployed**, as expected: #569 touches only `tec-ai-service`. Its Deployments list (7
  Dec) shows `01cc7268` (#572, 6 Dec 14:15 Cairo) Active and no deployment after it.
  - So §46's `c1789a7f` is not a deployment in that list; what that id was is still not verified. W10's constants, when
    they are updated in their own reviewed PR, are read from the Deployments list, not the Console.
  - The same Deploy Logs show the service alive: «deletion ledger replayed (9 requests) — Life is ready», and the daily
    goal comparison and check-in sweeper ran at 00:16 UTC on 7 Dec.
  - `life.consent.ungated_rows=2` at start is an `INFO` line and expected since B2 (`life.service.ts`
    `onApplicationBootstrap`): consent rows of `WORDS_RETURN`/`DISCOVERIES`. It only reminds that a rollback past batch
    1 runs `scripts/rollback-life-batch-1.sql` first. It is not related to #569 or to S (§45).
- **Not changed:** no flag, no variable, nothing in production. The Haiku pilot for O1/O2, decision A, W10,
  `LIFE_MEASURES_ENABLED`, B-2 and `MEASUREMENTS` stay as they were; #541, #565, Tec-Life #155 and #157 stay on HOLD.

## 48. #569 Runtime Verified; the Haiku pilot plan merged; P-A chosen (7 Dec)

**#569 in production — the third row of §47, now verified.** The owner's phone at 08:02–08:04 UTC, a conversation on
the 2-million flat question, then `tec-ai-service`'s Deploy Logs (deployment `95d548bd`):

| Reply | Lines | Cost line |
|---|---|---|
| 08:02 UTC, no proposal | `life.understand` 1194 + `life.talk` 11217 | `calls=2 tokens=12411` = 1194 + 11217 |
| 08:03 UTC, with a proposal | `life.understand` 1278 + `life.talk` 11412 + `life.talk` 11470 (`opening=rewritten`) + **`life.proposal` 1562** | `calls=4 tokens=…5722 retries=1`; 1278 + 11412 + 11470 + 1562 = 25722 |

- **`calls=4` shows the proposal was counted** on its own: before #569 the line would have read `calls=3
  tokens=24160`. The scroll button covered the token figure's first digit; the visible `…5722` matches 25722.
- The proposal card appeared on the phone, and the goal was added with its two steps.
- `life.summary` (4291 tokens) came after, as its own request; it is not part of a `talk` cost line, as designed.
- **R-050:** no working notes appeared in the replies shown. That is not counted as verification: the conversation
  did not exercise the case.
- The Deploy Logs show the internal database host; it is not copied here.
- The reviewer accepted the check on the evidence passed on, without opening Railway.

**The Haiku pilot plan merged.** `audits/LIFE_O1_O2_HAIKU_PILOT_PLAN_DRAFT_2026-12-07.md`, KB #294, eight review
rounds (v0.1 → v0.8): «Shark Tank» removed by the owner (8 scenarios); the cost as two estimated scenarios, not a
range; caching off and checked; the ceiling reserved from the provider's `count_tokens` + 10%, one call in flight, an
operational limit with no numeric maximum on an overshoot; the guard installed by a Jest mock in the run file
`simulate.sim.ts`, proven by a canary there; a count permit and a message permit per call. Merged by the owner's
order as a merge commit pinned to the reviewed head `bbf4bee0`: `cc199a8`; `main`'s tree equals that head. Local
`preflight.sh` only (Actions on a billing hold).

**P-A chosen** (the reviewer, 7 Dec, passed on by the owner): the pilot runs today's arm only; O1 and O1 + O2 are
costed from the specification's increments with a ×1.5 margin, **reported as derived, not measured**, the margin not a
guarantee. The specification's §6 wording changed to match (spec v0.6; the plan v0.9).

**Not approved by any of this:** the harness PR (its own approval; review only, never merged, since a merge redeploys
`tec-ai-service`); token counting; any model call; the paying Anthropic account and the price check; the pilot's
ceiling; the run. O1 and O2 stay unbuilt; W10, decision A, `LIFE_MEASURES_ENABLED`, B-2 and `MEASUREMENTS` unchanged;
#541, #565, Tec-Life #155 and #157 on HOLD.

## 49. The Haiku pilot not run — the owner will not create a dedicated key (7 Dec)

**Decision (the owner, 7 Dec):** no Anthropic key is created in the Console for the pilot. The pilot of §48 is
therefore **not run**, and no other way to run it is open: the reviewer rejected a run on the account key that
production also uses, and the harness now refuses any key but the pilot's own.

**Why a dedicated key was required.** The paying Anthropic account is the one production's Life coach uses. The
reviewer rejected the run there: the Console cannot separate the pilot's usage from production's, so «unexplained
usage → HOLD» could not be applied, and the 1.6M-token ceiling the owner proposed is an operational limit, not a
financial guarantee (about $0.80 is a calculation, not a maximum). The reviewer's condition: a key used by nothing
else, or proof that the overlapping use had stopped.

**What was prepared, and where it stands:**

| Item | State |
|---|---|
| Harness — tec-core-backend #574 | **Draft, not merged**, head `57157741`. The reviewer accepted it at `9a306741`; `57157741` then added the dedicated-key condition: `LIFE_PILOT_ANTHROPIC_KEY` is required, and the run refuses to start if `LIFE_EVAL_ANTHROPIC_KEY` or another `ANTHROPIC_API_KEY` is in the process. Its suite local only: 40 passed, 2 skipped (Actions on a billing hold). Never merged while it is review-only, since a merge redeploys `tec-ai-service` |
| Anthropic workspace «Life pilot» | Created, a **$1 monthly spend limit**, **0 API keys**. When a spend limit takes effect is not documented, so the limit was never counted as the run's guarantee |
| A first pilot key | Created, then shown in full in a screenshot in this conversation; **deleted by the owner at once**, before any use — no request was made with it. It is not quoted anywhere |
| Cloud environment `life-pilot` | Created for the run. **Its saved settings** (read on its edit screen before archiving, 7 Dec): repository `Tec-core-backend` only; network limited with **no domains**, package managers on; no network secret; no setup script; **no variable** — the two domains (the Anthropic API and Groq) and `GROQ_API_KEY` were entered on the edit screen but never saved, and no Anthropic key was ever added. «Auto» in the environment menu pointed at it; **archived by the owner on 7 Dec** — it is no longer in the list of active environments, and «Auto» now uses `Default` |

**Correction (7 Dec, after KB #296):** that PR's version of the row above said the environment had two domains and one
variable. That came from a screenshot of the edit screen **before** saving, not from the saved settings; the row now
states what was saved.

**Not done, and not approved:** no `count_tokens`, no model call, no ceiling set, no run; the production key and the
`Default` environment unchanged. The plan (`audits/LIFE_O1_O2_HAIKU_PILOT_PLAN_DRAFT_2026-12-07.md` v0.9) and P-A stay
as merged; the pilot's run is **on HOLD with no date**.

**What follows from it:** O1 and O2 were to wait for this pilot (§48); with no pilot, they have no measured cost and
stay unbuilt and unapproved. Restarting the pilot needs, in order: the owner's choice of an isolated key, a revised
run request to the reviewer, the reviewer's approval, and the owner's words «شغّل التجربة». W10, decision A,
`LIFE_MEASURES_ENABLED`, B-2 and `MEASUREMENTS` unchanged; #541, #565, Tec-Life #155 and #157 on HOLD.

## 50. R-050 in production — the fix's path not exercised (7 Dec)

**Aim:** see #566 (R-050, §39 onward) at work in production. R-050 was the no-question **edit** (`restEdit`) sending
the person its working notes; it runs only when, after three replies in a row that each asked, the fourth reply's
draft still asks.

**Method:** a new conversation on the owner's phone, every message invented, no number: «مديري بيزعقلي قدام الناس في
الاجتماع الصبح، ومضايق من الموضوع ده», then «مش عارف», «مش عارف، يمكن», «مش متأكد بصراحة». No «what should I do» and no
danger word, so the streak was not reset.

**Evidence:** `tec-ai-service` Deploy Logs, deployment `95d548bd`, Cairo time. Each cost line equals its calls' sum.

| Time | Message | Log |
|---|---|---|
| 18:10:28 | the first | `calls=2 tokens=5030` (952 + 4078) |
| 18:11:07 | «مش عارف» | `calls=2 tokens=5210` (1040 + 4170) |
| 18:11:47 | «مش عارف، يمكن» | `opening=rewritten` · `calls=3 tokens=9860` (1073 + 4366 + 4421) |
| 18:12:27 | — | `life.summary`: the owner left the conversation and came back to it |
| 18:14:48 | «مش متأكد بصراحة» | `opening=kept` · `calls=3 tokens=10949` (1030 + 4937 + 4982) |

- Replies 1–3 each ended in a question, so the streak was 3 before the fourth message.
- The fourth reply on the phone: Arabic, no question mark, no notes, labels or JSON.
- **No `life.talk streak=` line.** The second call at 18:14 is the opening rewrite (`opening=kept`), not the edit.
- The Deploy Logs show the internal database host; it is not copied here.

**Reading:** the rest note (`STREAK_NOTE`) reached the model and its draft asked nothing the first time; `restEdit`
runs only on a draft that asks, so it did not run, and the path R-050 happened on was not taken.

| Item | State |
|---|---|
| The rest note after three questions in a row | Seen working in production, **once** |
| #566 (notes in the edit or the rewrite → refused) | **R-050: covered by local tests; the fix's path not exercised in production.** 55 local tests (#566); they cover the fix and do not show it running in production |
| A leak in the reply sent | None in this conversation |

**The reviewer's decision (7 Dec):** the recording above accepted; **no further production attempt** — reaching the
path depends on the model disobeying the note, there is no reliable way to produce it, and each attempt costs about
30k tokens. A `life.talk streak=` line seen in any later check is read and recorded: a signal to watch, **not a
condition to retry**. This is not an approval of anything else: no setting or code changed; the Haiku pilot stays on
HOLD (§49).

## 51. The KB after §50 — the usage-accounting audit and its correction; #298 merged before review (7 Dec)

| KB PR | What | Review |
|---|---|---|
| #296 | §49: the Haiku pilot not run | Approved after one wording change to the PR body |
| #297 | §49 corrected: `life-pilot`'s saved settings (no domains, no variable), archived | Approved |
| #298 | §50: R-050's fix path not exercised in production | **Merged by the owner's order before the reviewer reviewed it**; reviewed after the merge (`7813fc8`) and accepted, no correction asked |
| #299 | `audits/LIFE_PROVIDER_USAGE_ACCOUNTING_GAP_2026-12-07.md`: the reviewer's findings, checked on tec-core-backend `main` `a0059882`, with two added (the shared `ANTHROPIC_API_KEY`; §5.4) | Two rounds: no billing asserted beyond what the code shows |
| #300 | §5.4 corrected: **an ambiguous record, not a silent path** | Three rounds: split by caller; Redis an aggregate counter; `summary` has no meter |

**#299 was wrong on §5.4, and #300 corrects it.** A 200 that `accept()` refuses does leave a line:
`life.<what> 503 provider_status=200` (356), plus `streak` for the edit (462). `talk` and `understand` accept every
answer. Only `edit`, `proposal` and `summary` can refuse one.

The real gap has three parts:
- the line says 503 although, for `edit` and `proposal`, the talk request can still succeed;
- it does not tell a refused answer from an empty one;
- no refused call's token count is logged.

This session found the error while scoping a code fix, by reading the code again. The reviewer's two reviews of #299
had missed it too.

**The code fix is deferred** (the reviewer, 7 Dec). It is not a partial fix of its own: it belongs to §7(2) of the
audit, which is one scope with five parts:
- each attempt's outcome (`accepted`, `refused`, `empty`, `non-200`, `error`);
- `provider_reported_tokens` where the provider gives it;
- one id per request;
- no 503 for the request when an `edit` or `proposal` step fails and the request goes on;
- a step's failure kept apart from the request's.

It needs its own PR, review and the owner's approval. A merge redeploys `tec-ai-service`.

**C-02 row 37** now points to the audit as code-verified documentation, not runtime verification or an approved
remediation.

**Not changed:** no code, setting or environment.
- §7's recommendations are not approved.
- The Haiku pilot, tec-core-backend #574 (Draft), O1/O2, W10, decision A, `LIFE_MEASURES_ENABLED`, B-2 and
  `MEASUREMENTS` are as they were.
- #541, #565, Tec-Life #155 and #157 are on HOLD.
- Whether the Anthropic workspace «Life pilot» (0 keys) was archived in the Console is not confirmed.

## 52. #575 — one log line per provider attempt: merged, deployed, Runtime Verified for the accepted path (7 Dec)

**The thread:** audit (KB #299 · #300) → design (KB #302, v0.1 → v0.9, eight readings by the reviewer) → code.
- **The code:** tec-core-backend #575, written test-first. 19 of the first 20 new tests failed on `main`.
- **Round 1, Request Changes on `c33932e5`:** an exception from `accept()` after a 200 was logged `status=- tokens=na`.
  - The fix keeps the invocation's result (`answered`).
  - A test failing on `c33932e5` pins it.
- **Approved on `1e662c9a`.** Merged by the owner's order: squash `e3ffa1b3`, pinned to that head. `main`'s tree equals it.
- **Tests, local only:** jest 1464 passed, 3 failed — the same 3 as on `main` (`ai-prompt-candour`, `chat-http`,
  `life-sim-checks`). tsc and eslint clean. GitHub Actions is on a billing hold.

**What it adds** (KB #302 v0.9):
- `life.attempt req= seq= pass= step= n= model= outcome= status= tokens= in= out= stop= ms=` — one line per
  invocation, and one `not_sent` line (`n=0`, `why=`) per refused `reserve()` or missing key;
- the cost line on every exit past the request's checks, now on `summary` too, with `attempts`, `reported_tokens`,
  `unconfirmed` and `result=`;
- `no_answer` in place of `503 provider_status`;
- Anthropic's `in` / `out`;
- stop reasons and error names written only as plain words.

Unchanged: Redis, guards, prompts, models, the reply, HTTP status.

**Deployed:** `tec-ai-service` deployment `ed9b90fb`, Active, titled with #575's message.
- Deploy Logs from «You reached the start of the range»: one «Starting Container» at 21:54:45 Cairo, then
  `[migrate] schema up to date.`, Nest started, and listening at 21:54:47.
- No `ERROR` in the range shown.
- The logs show the internal database host; it is not copied here.

**Runtime Verified, the accepted path only.** One conversation on the owner's phone, invented content, no number
(«بقالي أسبوع بنام متأخر ومش عارف أظبط نومي», ten replies, a goal proposed and added, then the summary). That made
**11 requests**, 10 `talk` and 1 `summary`. In every one:
- the attempt lines' tokens sum to `reported_tokens`;
- `attempts = calls` = the number of attempt lines;
- `unconfirmed=0` and `result=ok`;
- `in + out = tokens` on all 30 attempt lines;
- one `req` per request, and `seq` without a gap.

Examples:

| `req` | Attempts | Cost line |
|---|---|---|
| `da4a9145` | 934 + 4978 | 5912 |
| `7f862fa2` | 1220 + 5640 + 5667 + 5746 | 18273, `attempts=4` |
| `82edb4f8` | 1208 + 6262 + 6347, then the proposal 1236 at `pass=4` | 15053 |
| `8f6aaad2` | `summary`: 2772 | `life.summary cost … result=ok`, a line that did not exist before |

Two more things the logs showed:
- **`seq` was needed.** Railway sometimes lists a request's cost line above its attempt lines (`7f862fa2`, `9e1bee94`,
  `447290e5`); `seq` gives the real order.
- **The old lines are still there.** Each `life.talk 200` line has its `accepted` twin with the same tokens.

**Not exercised in production:** `refused`, `empty`, `non200`, `error`, `not_sent`, `no_answer`, `result=503` and
`result=error`. The conversation reached none of them. They are covered by local tests only. `tokens` equalled
`reported_tokens` everywhere, because nothing was refused.

**Dated:** the follow-up PR that removes the old lines is to be **opened** within 14 days of this deploy, by **21 Dec
2026**. Its merge and deploy keep their own approvals.

**Noted, out of scope:** the last reply asked the person to rate their confidence «من 1 لـ10».
- C0's «no numeric confidence» governs what Life shows about the person, not a question to them.
- Recorded for the reviewer's view; nothing is changed.

**Corrections found while preparing this** (GitHub, 7 Dec):
- **Tec-Life #157** (the `everyone` mode) was **merged on 4 Dec**. §48 – §51 listed «#157 on HOLD». That was wrong,
  and so is C-02 row 37's «switched on for the owner only». See the next section.
- **Tec-Life #118** (the privacy page: who writes the coach's replies) is **merged**. C-02 row 28 still read «Life #118
  after a legal read». Whether that legal read was done is not recorded.
- **C-02 §3** gave session 69 as «28–30 Nov». It runs to 7 Dec.

**The redesign is on for everyone. The KB did not know.** Three facts, kept apart (reviewer, #303). The owner's screens
of `tec-life`'s Vercel variables (7 Dec):

| Variable | Value | Environments | Added |
|---|---|---|---|
| `LIFE_REDESIGN_ENABLED` | `true` | Production | 28 Nov |
| `LIFE_REDESIGN_USERS` | the owner's name only | Production | 28 Nov |
| `LIFE_REDESIGN_EVERYONE` | `true`, exactly as the code requires | Production and Preview | 4 Dec |

| Fact | When | Source |
|---|---|---|
| `LIFE_REDESIGN_EVERYONE` added | **4 Dec; the hour is not known** | the owner's screen of the variables («Added») |
| The last production deployment of `tec-life` | **4 Dec 08:18 UTC** — #157's merge, `f575b923` (`dpl_13qMYUQp…`); none since | Vercel's deployment list, read here |
| The redesign seen by other accounts | **7 Dec** — Runtime Verified by the owner | the owner, signed in with other accounts |

- The variables could not be read from here: Vercel refused both the variable list and the event log (403). So the
  hour the variable was added, and whether it was added before that deployment was built, are not known.
- **What is established:** the redesign was on for everyone **by 7 Dec**. When it started is **not established**: it is
  at the earliest 4 Dec, and no hour is recorded. An inference — a variable reaches only a deployment built after it, and
  there is no later deployment, so it would have been on from 08:18 UTC — is an inference, not a record, and nothing
  here relies on it.
- **Runtime Verified by the owner (7 Dec):** signed in with other accounts, they get the redesign.
  - The owner's own phone could not show this. The owner is on the list, and the list is checked before `everyone`
    (`design-flag.ts`).
  - The server writes no log line for `everyone`, on purpose, so the logs could not show it either.
- **Done before the design was reviewed.** Tec-Life #155 (`docs/REDESIGN_ROLLOUT_DESIGN.md`, rev. 4) set the order
  «Lens» → PR 2 (`everyone`) → **one iPhone check** → the switch. #155 is **still not reviewed**, and the iPhone check is
  not recorded.
- **The iPhone check cannot be done for now** (the owner, 7 Dec). The owner has no iPhone and knows no one who has one.
  - Every check so far ran on Android, which uses Chromium. Pi Browser on iOS runs on WebKit, which can differ in the
    bottom bar, the safe areas, fonts and RTL.
  - A simulated iPhone here is not a substitute. The only browser available in this environment is Chromium, so it
    would be the same engine at another size.
  - The redesign is therefore **live for iOS users unchecked on iOS**. Whether that risk is accepted is for the
    reviewer and the owner to decide.
  - If an iOS problem is reported, the rollback above applies.
- **The owner's decision (7 Dec): option (a), the redesign stays on for everyone.** No iOS check exists, and the risk is
  accepted on purpose:
  - **What could break is the look only.** Both designs read the same data through the same BFF, and no payment,
    identity or write path differs between them. P6 (fail closed) governs identity, money and permissions, not layout.
  - **Rolling back would not reduce the risk.** The current design has not been checked on iOS either, and switching
    back would change people's screens a second time within days.
  - **The rollback takes a minute** (`LIFE_REDESIGN_EVERYONE=false` + a redeploy).
  - **The only realistic iOS check** is a real iOS user on the live design.
- **Conditions of the decision:**
  - Tec-Life #155 is still reviewed, now **after** the switch;
  - an iOS complaint is the check, and triggers the rollback;
  - the decision is recorded here as the owner's, not as an accident.
- **The one case that would change it:** many real iOS users at once (a running Round 3 or a campaign). Then (b), back
  to the owner only, until one of them sends screens.
- **What this means for the current design:** it is no longer what signed-in people see. Its code stays until the
  transition review (session 68 §6), and the review now follows the switch rather than gating it.
- **Rollback, as the design gives it:** `LIFE_REDESIGN_EVERYONE=false` and a redeploy, or Vercel's Instant Rollback to a
  deployment before the change. Production has no `EDGE_CONFIG`.

**Not changed by this session:** no setting or variable. The Haiku pilot, #574 (Draft), O1/O2, W10, decision A,
`LIFE_MEASURES_ENABLED`, B-2 and `MEASUREMENTS` are as they were. #541 and #565 are on HOLD. Tec-Life #155 is not
reviewed, although the switch it designs is already on.

## 53. #576 — the daily comparison records the day that has ended; the W10 gate counts only complete days (8 Dec)

**Why it was needed.** Production, 7 Dec: `goal comparison 2026-12-07: clean — 2 goals, 2 rows, 0 π writes today`.
- The row for day D was written by the first hourly run **of** D, at 00:16 UTC on a service started at :16.
- Its `copies_in_day` counted the π writes in the 16 minutes of D that had passed.
- The row is never rewritten (`ON CONFLICT (day) DO NOTHING`).
- So a π write after 00:16 fell in no day's row, and W10's «π writes on at least 3 of the 7 days» could not be met.
- The mismatch condition was not affected: it compares the whole state, not one day.
- The defect was in the design as well as the code: the design said «if today's UTC row does not exist…».

**The fix** (tec-core-backend #576, `tec-life-service/src/modules/life/goal-compare.ts`):
- `runDay(now)` records the UTC day **before** `now`. The first run of D + 1 writes D, with all of D's writes.
- `runDay` writes `ran_at` as the run's own time, cast to UTC whatever the session time zone.
- `gate()` counts a row only if `ran_at` is at or after 00:00 UTC of the next day, that is, written after its day
  ended. A row written inside its day breaks the streak like a gap, and the reasons name it when it cuts the 7.
- Each day in `gate()`'s output carries `complete`.
- No switch-over date is pinned; the row says when it was written.
- No migration; the table, the lock, the audit row, `compareNow` and the admin route are unchanged.
- The design (`tec-life-service/docs/GOAL_MEASUREMENT_BACKEND_B_DESIGN.md`) has a dated amendment.

**Review, three rounds** (the reviewer read the code on GitHub each time):

| Head | Decision | What it found |
|---|---|---|
| `dca77a6d` | Request Changes | An old-rule row keeps its `mismatches` read 16 minutes into its day. «It can only under-count» was wrong: it could count as a clean day and help open the gate |
| `02d41b67` | Request Changes | (1) the count's dependence on the session time zone was not proven; (2) the PR said the first complete day was the deploy day. Wrong: the old rule had already written the deploy day's row |
| `36918c25` | **Approved** | — |

- **The time zone:** the failure at UTC+14 in round 2 was the test's own seeding (a raw `UPDATE` with a `Date`
  parameter). The service writes the π timestamps through Prisma as UTC instants. A test now runs the whole path on a
  role set to UTC+14: `addProgress`, the stored `recorded_at` read back on a UTC session, `runDay`, `ran_at`, `gate()`.
  Removing the UTC cast on `ran_at` makes it fail.
- **The switch-over:** the first complete day is the first day with no old-rule row, normally the day after the deploy.

**Tests, as reported by the session, local only** (GitHub Actions is on a billing hold, so no CI ran):
- PostgreSQL 16 locally; production is 18.6.
- `goal-dual-write-db`: 36 passed. The whole service: 823 passed, 48 suites. tsc and eslint clean.
- The new tests failed before each fix.
- The file also passed with the database's default zone set to UTC+14.

**Merged** by the owner's order after the approval: squash `045f14290fa2ca2b853a2390e572ce17fa60f58e`, pinned to
`36918c25`. `main`'s `tec-life-service` equals the reviewed head.

**Deployed — kept apart from the merge.** The owner's Railway screens of `tec-life-service` (8 Dec):
- The active deployment is shown as `800306ef`, Active, 8 Dec 09:00 GMT+2, «Deployment successful».
- Its Details: «Deployed via GitHub», `Yasira82/Tec-core-backend`, branch `main`, folder `/tec-life-service`.
- Healthcheck path `/health`, 1 replica, restart on failure.
- Deploy Logs from «You reached the start of the range»:
  - «Starting Container» at 09:01:00;
  - `node scripts/migrate.cjs && node dist/main.js`, then «14 migrations found» (`main` has 14) and
    `[migrate] schema up to date.`;
  - one process, PID 72, «Nest application successfully started», then «Life is ready»;
  - `life.consent.ungated_rows=2`: an INFO line printed at every start (`life.service.ts`), not a fault.
  - No `ERROR` in the range shown.
  - The logs show the internal database host; it is not copied here.

**What links the deployment to the merge, and what does not:**
- **Not shown:** the commit SHA. No screen gave the full SHA, and none gave the full deployment ID.
- **`800306ef` is not a commit.** GitHub answers «No commit found» for it, and it is on no branch. Railway shows it
  beside the service's name. It is read here as the start of the deployment ID, which is how `01cc7268` was shown
  before. That reading is not confirmed.
- **The evidence for the link:**
  - the commit message in Details is #576's squash message, including its first line and the PR's opening text;
  - the deployment was made at 09:00 GMT+2, and the merge commit is dated 09:00:12 GMT+2;
  - `main` has no later commit.
- **Therefore:** that the active deployment runs `045f1429` is **strongly indicated but not proven by a SHA**.
- **Runtime evidence will settle it.** From 00:16 UTC on 10 Dec, a line
  `goal comparison 2026-12-09 (complete day): …` can only come from #576's code.

**W10, after #576:**
- The rows up to 8 Dec were written by the old rule and are never counted. 9 Dec should be the first complete day.
- The gate cannot be met before seven complete days, 9 – 15 Dec, read from 00:16 UTC on 16 Dec.
- It also needs real π writes on 3 of those 7 days. None has been logged since 3 Dec.
- Runbook §5b's pinned commit and deployment are stale since this deploy. Their update waits for the read day, with
  the full deployment ID taken from Railway then (a later deploy would change it again). Read with the old constants,
  the script stops (`STOP`, exit 2) and reads nothing.

**Not changed:** no setting, no variable, no script run, nothing on the database. `LIFE_MEASURES_ENABLED`, B-2 and
`MEASUREMENTS` are not approved.

## 54. The rest of 8 Dec — the privacy page, Decision A drafted, the cost method, the old log lines removed (#577), step 0 opened (#578)

**Merged today after §53** (each by the owner's word, pinned to the reviewed head; GitHub's times, UTC):

| PR | What | Merged | Commit |
|---|---|---|---|
| Tec-Life #158 | F1: one admin request for a non-admin; the expected 403 logged at info | 08:35:34 | `e848142a` |
| Tec-Life #155 | the redesign design, rev. 6 (the rollback table §7.6) | 09:27:28 | `4a7a6c22` |
| KB #305 | Decision A: A3 (large amounts as a range) — a **draft** policy and a proposed §5.4 amendment | 11:07:45 | `77c665ee` |
| Tec-Life #159 | the privacy page: one provider (Anthropic), no fallback, global routing — as production is | 11:23:25 | `1489f644` |
| KB #306 | the coach cost report: the method, fixed before the data | 11:58:46 | `6a454b51` |
| tec-core-backend #577 | the old per-step log lines removed from `ask()`; `internal_error=` added | 12:21:47 | `b637033c` |
| KB #307 | Decision A §6 item 5: an Arabic letter glued to a number, open before A3 | 15:29:37 | `4a92cf35` |

- **KB #305 is a draft, not an approval** (reviewer, #578). The document is headed Draft and says it is not an
  approval to change code. Its §6 is still open: 1a (any other data permission), 2 (the 2- and 7-year periods,
  unsourced), 2a (where API data is stored), 5 (the glued Arabic letter).

**#577 — the six old lines removed, one line added.**
- Removed from `LifeTalkController.ask()` only: `life.<step> 200 …`, `empty stop=`, `empty again`, `skipped status=`,
  `provider_error=`, `no_answer`. Each repeated a `life.attempt` line (#575).
- **A gap the removal opened, closed in the same PR** (reviewer; the owner's separate approval). After an empty
  answer's attempt line, nothing is pending; if `settle()` or the retry's `reserve()` threw, `catch` wrote nothing.
  - `redis()`, `capKey()` and `dailyTokenCap()` run outside `try` in `usage.ts`, so «they never throw» is not a
    guarantee from the code.
  - Now `catch` writes `life.<step> internal_error=<ErrorName> model=…` when nothing is pending. The error's name
    only, and no second attempt line.
- `attempt()`, `notSent()`, `costLine()`, `providers.ts` and the prompts are unchanged, so the cost window is not
  split (KB #306 §1).
- Tests written first. Local only: 1470 passed, and the one failure is the 60-day snapshot date, which fails on
  `main` too.

**#577 deployed — Runtime Verified for the accepted path** (the owner's Railway screens of `tec-ai-service`):
- The active deployment is shown as `9c7e7b5f`, «Deployment successful». Its title is #577's squash title.
  `9c7e7b5f` is Railway's ID, not a commit; the full SHA was not shown.
- «Starting Container» 12:22:48 UTC; `tec-ai-service listening` at **2026-12-08T12:22:49.739Z**.
- The first requests after it:
  - `904f9a47`: `understand`, `talk` and `proposal`, each `outcome=accepted` with `in`, `out` and `stop`. The cost
    line has `calls=3 attempts=3 tokens=11086 reported_tokens=11086 unconfirmed=0 result=ok`, and
    1320 + 8738 + 1028 = 11086.
  - `d8ab5cd6`: `understand` and two `talk` passes (`retries=1`), 18867 in all, the sum checked.
- None of the six old lines appears between them, and no `internal_error=`.
- The logs show the internal database host; it is not copied here.

**`tec-ai-service` deploys inside the cost window** (7 Dec 19:54:45 → 21 Dec 19:54:45 UTC), for the report (KB
#306 §1). Neither splits it:
- **#576** (`045f1429`). It changed only `tec-life-service`, but Railway redeploys `tec-ai-service` on any merge
  to the monorepo. The time is not read exactly. The log range of the deployment it replaced (`ed9b90fb`) ends at
  09:00 GMT+2, that is **about 07:00 UTC, 8 Dec**.
- **#577** (`b637033c`): listening at 12:22:49.739 UTC, 8 Dec.

**Railway's log retention — what is known.** At 13:21 UTC on 8 Dec, the owner opened `ed9b90fb`, #575's
deployment, by then Removed.
- Its Deploy Logs were all there, from «Starting Container» at 19:54:45 UTC on 7 Dec. That is the window's start.
- They hold `life.attempt` and cost lines; one request's four attempts were checked against its cost line.
- So the logs of a removed deployment are kept at least about 17.5 hours. The upper limit is **not known**.
- The owner reports the export **done** (8 Dec). The exported files stay with the owner. The time of the export,
  the deployments covered and the period covered are not recorded here yet.

**#578 — step 0 of Decision A, open, not merged** (head `c255a991`):
- **What it would change, once merged and deployed. It is not production's behaviour today.** `minimise` would hide
  whole identifiers before any number span: 0a (a token beginning with two Latin letters and two digits arms its
  clause) and 0b (mixed chains with 6+ digits).
  - Not behind a switch, because it only hides more. No range and no A3.
- Tests written first: every row of §3.1's table, the seven call sites, and the provider's request body and the
  log lines on the wire. Removing 0a fails 43 tests, removing 0b 7, removing the join with today's spans 5.
- **Review round 1** (reviewer):
  - the description called KB #305 an approval; corrected;
  - the chain gap was counted in UTF-16 units; it is now counted in Unicode characters, with a test written first;
  - the glued Arabic letter was raised as a question; it is recorded as KB #307.
- **The merge waits on two conditions:**
  - the end of the cost window;
  - **CI re-run and passing once GitHub billing is unlocked**. The billing stays postponed by the owner's decision
    (8 Dec), and that is not a reason to relax the condition.

**Open risk, kept on record until #578 is deployed:**
- In production, an IBAN's country code, check digits and bank letters still reach the provider
  (`GB82 WEST 1234 …` → `GB82 WEST [PHONE]`).
- Its digits have been hidden since #573. **Hiding the digits is not full protection of an IBAN.**

**CI.** Every GitHub Actions run, on every repository, ends `failure` without starting: «The job was not started
because your account is locked due to a billing issue» (seen on KB #307 and on `main`'s `6a454b5`).
- That `failure` says nothing about a change, for it or against it.
- Local runs (`jest`, `tsc`, `eslint`, `preflight.sh`) are recorded as separate evidence, never as CI.

**Not changed:** no setting, no variable, no switch. Nothing on a database. `LIFE_AMOUNTS_AS_RANGE`,
`LIFE_MEASURES_ENABLED`, B-2 and `MEASUREMENTS` are not approved.

## 55. #576 Runtime Verified — the first complete-day line (10 Dec)

The owner's Railway screen of `tec-life-service`, deployment `800306ef` (Active, 8 Dec 09:00 GMT+2), Deploy Logs
filtered on `"goal comparison"`:

```
[GoalCompareService] goal comparison 2026-12-09 (complete day): clean — 5 goals, 4 rows, 0 π writes that day
```

- It was written on 10 Dec at 00:01:03 UTC, the service's own time.
- **It settles §53's open point.**
  - The old code would have written `2026-12-10`, with no `(complete day)`. Only #576's code writes this line.
  - So the active deployment runs #576 (`045f1429`). The full SHA is still not shown; the behaviour proves it.
- **The hour is 00:01, not 00:16.**
  - The hourly run keeps the minute the service started. This deployment started at 07:01 UTC on 8 Dec.
  - The «00:16» in §53 came from the deployment before it.
- **It is the only `goal comparison` line since 8 Dec 09:00 GMT+2.**
  - 8 Dec already had an old-rule row, and a row is never rewritten.
  - So 9 Dec is the first complete day, as §53 expected.

**W10.**
- Day 1 of 9 – 15 Dec has **0 π writes**.
- The gate needs π writes on at least 3 of the 7 days. So 3 of the remaining 6 (10 – 15 Dec) must have real π use,
  or the read on 16 Dec says the gate is not met.
- `clean`: the comparison found no mismatch.
- The count of goals has grown from 2 (7 Dec) to 5, with no π written.

**Not changed:** nothing. A screen was read; no setting, no variable, no script.

## 56. 10 – 11 Dec — the old design's e2e ported; F2 and save confirmation merged and deployed; F3 approved, waiting

**Life (Tec-Life), merged by the owner's word, each squash pinned to its reviewed head:**

| PR | What | Reviewed head | `main` |
|---|---|---|---|
| #166 | The old design's e2e flows, run on the redesign. Review R1: the IndexedDB check had been dropped. It is restored in all three G5 privacy tests; a test-side `indexedDB.open('leak')` made it fail | `4bf4c29` | `b417a84` (10 Dec 18:20 UTC) |
| #167 | Two e2e races in `redesign.spec`. C1-advanced added its response listener after the response had landed and waited out 30 s; My mirror read its items before three reads arrived. Each reproduced on demand (3/3), then fixed (20/20, 30/30) | `81fc773` | `71dd13a` |
| #162 | **F2**: a browser error's shape (never its message) to the server log `[life/client-error]`. Review: the 4 KB limit is now counted in bytes while the stream is read, and the 413 does not wait on the cancel | `cafea93` | `c1498c3` |
| #160 | A proposal (goal or skill) counts as added only on `success === true` plus the created row's id. The second read (GET of the list) is removed: a failed read after a successful write would have said «not added» and invited a duplicate | `31b12d5` | `92cdd81` |
| #161 | A journey summary counts as kept only on the same contract. The second read is removed; the `kept_day` retry is unchanged | `164b1b8` | `10696ec` (11 Dec 05:01 UTC) |

**Deployed.** Vercel production built `10696ec`, state READY, created 11 Dec 05:01 UTC. The three deployments before it in the same minute were cancelled as superseded. The last deployment before these merges is `b417a84`.

**Checks.** All local; GitHub Actions does not start (billing).
- On `main` `10696ec`: vitest 1669/1669, tsc clean, `next build` passes.
- Full e2e: 48/48, twice in a row.

**Not yet Runtime Verified:**
- **F2** has not been seen in production; no test error was sent there. Its 7-day read runs to about 18 Dec.
- **#160 and #161** need the owner's check: a coach proposal added, and a summary kept, both still shown after a reload. The e2e backend is a fake. It shows the page reads back what was kept; it does not show the row persists in production.
- **Not covered by #160 or #161:** an answer lost after the server saved stays undetermined. Closing that needs idempotency, which is a separate change.

**Waiting.**
- **#163 + tec-core-backend #580 (F3, `r_seen`).** The reviewer approved the code. Head `f94896f` is updated from `main`; the `NewApp.tsx` conflict with #162 was textual and both lines were kept.
  - The day is reserved in `localStorage` (`<day>~<token>`) under a Web Lock before the count is sent.
  - A browser without Web Locks sends nothing.
  - The reservation is released only on 400 · 401 · 403 · 429. Each was traced to come before the count: the BFF, the gateway's `jwtAuthMiddleware` and `rateLimiter` (both registered before `registerProxies`), Life's CSRF middleware, and the service's checks.
  - Every other answer, including a lost one, keeps the reservation for the day: an under-count, never a double count.
  - To merge together after 21 Dec (the cost window).
- **#165** (the week's trend sentence and the seven days for a screen reader) is updated from `main` (`a10c04c`). The earlier review found nothing blocking. It waits for a last check and the owner.

**Reviewed, not merged:**
- **tec-core-backend #579** («لا كده تمام» as agreement): frozen.
  - It breaks multi-word agreement phrases: `joined` was rebuilt without its edge spaces, so `ठीक है` is no longer read.
  - It reads polite refusals as agreement: «لا تمام», «لا ماشي».
  - It pushes the prompt past its length test: 6698 characters against < 6100.
  - It changes the prompt inside the cost window.
- **TEC-AI-CORE** (a new, public repository):
  - `main` holds a README only.
  - PR #1 (`4473e57`, Draft): 32/32 tests pass locally.
  - PR #2 (`d86dfe8`, 308 commits): 13 of 145 tests fail and tsc reports 4 errors; it adds an HTTP service with PostgreSQL.
  - Recommendation, the owner's decision: make the repository private, close #2, archive it.
- **KB #309 / #310 (HOS)**: report delivered. D1 – D4 are the owner's.
- **KB #311**: `governance/REVIEW_PROTOCOL.md` (one page instead of a review system). Open.

**W10.** The owner logged 1π on «توفير» on 10 Dec (about 04:21 UTC). π on 11 and 12 Dec is still needed for 3 of the 7 days. The read is on 16 Dec.

**Not changed:** no Railway setting, no Vercel setting, no environment variable.

## 57. 11 Dec, after §56 — #165 and #308 merged; the review protocol in force; T1 and idempotent saves designed

**Merged by the owner's word.** Each merge went through the merge API, pinned to the reviewed head, which is the
review protocol's RP-1. The reviewed head and the merged head are recorded in separate columns, as RP-1 asks.
They are equal in all three rows because the merge was pinned.

| PR | What | Reviewed head | Merged head | Merge commit on `main` |
|---|---|---|---|---|
| Tec-Life #165 | The redesign says what the old step card said: the week's trend sentence, and each of the seven days for a screen reader. Updated from `main`, no conflict | `a10c04cc2bf8e774570e31bfd5f48d63779106a2` | `a10c04cc2bf8e774570e31bfd5f48d63779106a2` | `1fe53d8` (05:20 UTC) |
| KB #308 | §54 – §56 and C-02 in place. The reviewer asked for its description to be updated; it was, but the merge came on the owner's word before the reviewer's re-check. The content was the reviewed `e279680` | `e279680e382ea277813424cf37410eaef1769b02` | `e279680e382ea277813424cf37410eaef1769b02` | `6bad61a` (05:20 UTC) |
| KB #311 | `governance/REVIEW_PROTOCOL.md`, four review rounds (see below) | `21c7810975f84817b9c6a5672a2ded37824f72e6` | `21c7810975f84817b9c6a5672a2ded37824f72e6` | `9bdaee7` (06:15 UTC) |

**#165 deployed.** Vercel production built `1fe53d8`, state READY, created 11 Dec 05:20 UTC. It is **not yet
Runtime Verified**: the week line has not been seen on a phone.

**After each merge,** the files the PR changed were compared, at the merged head, with `main`: identical.
- KB: `preflight.sh` ran 24/24 on `main` itself, after each merge.
- Tec-Life (#165): vitest 1674/1674, tsc clean, `next build` passes, full e2e 48/48.
- All local; CI is billing-locked.

**The review protocol (KB #311) is in force.** Four rounds:
- **Rev. 2:**
  - The rule ids became **RP-1 – RP-5**, because C-47 §10 already uses E1 – E3 with other meanings. RP-4 cites
    C-47's E1 instead of restating it.
  - RP-1 names the mechanism: the merge API with `sha=<reviewed head>`, which GitHub refuses (409) when the head
    has moved.
  - RP-3 separates the expected effect, assessed before the merge, from Runtime Verified, observed after the deploy.
  - RP-5 adds that "mergeable" does not mean up to date with `main`.
- **Rev. 3:** a web-UI merge is not SHA-pinned, even after a manual check, so it does not meet RP-1. It is an
  unpinned exception.
- **Rev. 4:** an unpinned merge is recorded with the reviewed head, the merged head and the merge commit.
  - If the heads differ, the merge is not approved until their diff is reviewed.
  - Anything unapproved goes to the owner's choice of a revert or a fix, and `main` is recorded as holding
    unreviewed content until then.
  - `main` is compared with the **merged** head after every merge.

**Designs approved as designs only.** None is merged or built.
- **Tec-Life #168, T1 (the sign-in door)**, head `051988d`:
  - Design: `everyone: true` will cover the door too. No token, or one that does not verify → `NewApp`, whose
    `SignInGate` is the same component. The reason is a new one, `everyone_door`.
  - List-only mode, the switch off, an unreadable config, and a token with no `JWT_SECRET` stay as they are.
  - The env rollback keeps its meaning.
  - A separate e2e config with `everyone` on.
  - Built after F2's 7-day read, about 18 Dec.
- **D-T1-1, inside #163** (head `726565c`, approved by the reviewer):
  - F3's count moved into `RedesignSeenToday`, rendered inside `SignInGate`, so a visitor at the door sends no
    `r_seen`.
  - Unit tests use the real gate and watch the requests.
  - An e2e test in Chromium: at the door, 0 `r_seen`; signed in, 1. Passed 5/5. The previous head sent 1 at the
    door in each of 3 runs.
  - vitest 1694/1694, full e2e 51/51 twice.
  - #163's final review and its merge, with tec-core-backend #580, come after 21 Dec.
- **Tec-Life #169, idempotent saves**, head `cfe01d2`, rev. 3:
  - An `Idempotency-Key` (UUID v4, one per intent) stored in a new nullable `client_key` column on `life_goals`
    and `life_journey_entries`, with a unique `(user_id, client_key)` index.
  - A conflict returns the existing row with `replayed: true`. The replay read is a new query, always filtered by
    the verified owner.
  - The service returns `{ row, replayed }`, so the controller skips the second `j_kept`. There is no second
    audit row and no second `recordIntent`.
  - **The index is the guarantee on every path.** `createGoal`'s direct `prisma.lifeGoal.create` takes no lock,
    and `personWrite`'s lock is SHARED.
  - The key is linked to a person's row and follows its access, retention and deletion. It is never logged.
  - D-I1 – D-I3 were agreed by the reviewer, with conditions.
  - **Skills, as the code is:** `addSkill` is `findUnique` → `update` / `create`, not an `upsert`. The unique
    `(user_id, name_key)` index prevents a duplicate row. A concurrent add can still answer with an uncaught
    `P2002`, a separate small fix.
  - **π progress logging can double** and needs its own design.
  - Built after 21 Dec: tec-core-backend first, then Tec-Life.

**Open, unchanged:**
- The owner's production check of #160, #161 and #165.
- W10: π on 11 and 12 Dec; the read on 16 Dec.
- F2's 7-day read, about 18 Dec.
- The iPhone check.
- The owner's decisions on HOS D1 – D4, TEC-AI-CORE and the GitHub billing.
- #579 frozen.
- #578 waits for 21 Dec and CI.

**Not changed:** no Railway setting, no Vercel setting, no environment variable.

## 58. 11 Dec, after §57 — addSkill fixed; π progress designed; «Me» made short and the side menu built

**Merged by the owner's word.** Each merge went through the merge API, pinned to the reviewed head (RP-1).
**Reviews:** every verdict in this section is the reviewer's engineering review, given in conversation and passed on
by the owner. GitHub records no formal review on any of these four PRs: #170, #171, #581 and #582 each show 0
reviews.
The reviewed head and the merged head are recorded in separate columns. They are equal in every row
because the merge was pinned, and `main` did not move between the review and the merge.

| PR | What | Reviewed head | Merged head | Commit on `main` |
|---|---|---|---|---|
| tec-core-backend #581 | `addSkill`: two adds of one name at once no longer answer 500 (below) | `a63f212c8da97087df91a410ef58b9b24391e82f` | `a63f212c8da97087df91a410ef58b9b24391e82f` | `63bf2e4` (06:35 UTC) |
| tec-core-backend #582 | `tec-life-service/docs/GOAL_PROGRESS_IDEMPOTENCY_DESIGN.md`, rev. 3: one tap logs π once. A design; nothing built | `7473f0a749d0a330d7207c69eded6a49be04999a` | `7473f0a749d0a330d7207c69eded6a49be04999a` | `1d3c092` (06:43 UTC) |
| Tec-Life #170 | `docs/ME_DRAWER_DESIGN.md`: «Me» made short, the side menu like a chat app's. A design; the reviewer found no blocking finding | `c9c7b83cb735a9baac20f40cfeb9ae2dd8db0266` | `c9c7b83cb735a9baac20f40cfeb9ae2dd8db0266` | `2df0035` (06:57 UTC) |
| Tec-Life #171 | #170 built, after four review rounds (below) | `192a42e716354bf772d1f2b108a7e9a2b4b04fb5` | `192a42e716354bf772d1f2b108a7e9a2b4b04fb5` | `40c7e18` (09:51 UTC, squash) |

**After each merge,** `main` was compared with the merged head: identical. For #171, `git diff 192a42e 40c7e18`
was empty and the squash's parent was `2df0035`.

**#171 was merged with GitHub reporting it `blocked`.** Its required checks (Verify, Playwright E2E, CodeQL) never
started. Each job's annotation reads «The job was not started because your account is locked due to a billing
issue», with no steps. I recommended waiting for CI, as for #578; the owner said «ادمج». The evidence is the local
runs and the reviewer's engineering review (no blocking findings; no formal GitHub review recorded), not CI.

### tec-core-backend #581 — `addSkill`

- **The bug:** two adds of one name at once ran `findUnique` → `create`, and the second answered with an uncaught
  `P2002` (500).
- **The fix, in `life.service.ts`:**
  - a `P2002` on exactly the `(user_id, name_key)` index (`life_skills_user_id_name_key_key`, or those two fields
    in any order) is answered as a re-add of the row that won;
  - the level is raised by a **conditional** write, `updateMany WHERE id AND level IN (<levels below>)`, so it
    never goes down;
  - a row deleted meanwhile is a 404.
- **The race reproduced on the old code:** EXPERT was written back to PROFICIENT.
- **Tests:** `life-skills.spec.ts` and `skills-race-db.spec.ts`, on PostgreSQL 18.6, locally.
- **Not Runtime Verified.** The owner's Railway check of the `tec-life-service` deployment is open.

### tec-core-backend #582 — π progress, designed

- One key per submitted amount, looked up under the goal's `FOR UPDATE`.
- A `P2002` across goals is read again outside the aborted transaction (step 5):
  - the same goal → a replay;
  - another goal → 422;
  - no row → rethrown.
- **D-P1:** a zero move writes no row and keeps no key.
- **D-P2:** `PROGRESS_LOGGED` only when it moved; `GOAL_REACHED` only when this request crosses into the target.
- **The reviewer's one recommendation**, for the build PR: a goal that is not ACTIVE, crossing the target, gives
  `PROGRESS_LOGGED` ×1 and `GOAL_REACHED` ×0.
- Built after 21 Dec, with #169.

### Tec-Life #170 → #171 — «Me» made short; the side menu

**The owner's decisions (11 Dec), fixed in #170:**
- Four tabs; ☰ in the header of all four; removed from the coach card.
- The menu opens from the reading side.
- 44×44 for every control.
- Nothing is read before it is opened.
- One Settings destination; delete last before log out.
- The old design and T1 untouched.
- **D-M1:** the budget stays in Me.
- **D-M2:** Me shows identity and Becoming, a skills summary, the journey's counts, the budget and «All settings».
- **D-M3:** «your words return» and «patterns in your days» go under one privacy sheet, three separate sections,
  consents and stores unchanged.

**What #171 built:**
- **The menu:** `SideMenu`, with:
  - New conversation;
  - My journey, Skills, Privacy and what the coach reads, Life Pro;
  - the kept conversations;
  - the identity row, with ⚙️.

  An item closes the menu and returns focus to ☰ before its sheet opens, so only one layer shows.
- **The sheets:**
  - `SettingsSheet`, opened from ⚙️ and from «All settings»;
  - `PrivacySheet`;
  - the summaries and Life Pro, each in its own sheet.
- **Me:** short.
- **`meVersion`:**
  - a deletion in the privacy sheet re-reads Me's counts;
  - JOURNEY's also re-reads «I'm becoming…»;
  - the newest read wins.
- **The tab under the privacy sheet** is mounted again when the sheet closes. Me is not; it refreshes through
  `meVersion`.
- **Copy:** in the 12 languages (`src/lib/life/menu-copy.ts`).

**The review rounds:**
- **Round 1, `8e789a0` — Request Changes. Two findings:**
  1. **A conversation in progress did not follow the privacy sheet.** Fixed: `privacyVersion` re-reads its
     journey and its full-conversation setting without a remount.
  2. **Buttons under 44×44** inside an opened summary.
     - **Withdrawn in round 2.** The app's one rule, `src/app/layout.tsx:72–75`, already makes every button,
       select and switch at least 44×44 and every field 16 px, in both designs.
     - A new e2e test opens a summary and measures five states. It fails when that rule is removed.
     - My own round-1 note that these controls were «not covered» was wrong and was withdrawn.
- **Round 2, `1be0549` — Request Changes.**
  - The race: a reply sent before a withdrawal and answered after it was saved, from the closure's old state.
  - Fixed:
    - the decision lives in a ref, read when the save happens;
    - a re-read closes saving at once;
    - a reply held back is saved once if the answer is ON, and never if it is OFF or unreadable;
    - the old journey is hidden meanwhile.
- **Round 3, `d7692e9` — Request Changes.**
  - The catch-up save read a render-time copy of the turns, which may not hold the reply yet.
  - A test releasing both answers in one `act` reproduced it on that code.
  - Fixed: the held payload itself is saved (`missedTurns`).
- **Round 4, `192a42e` — engineering review: no blocking findings.** No formal GitHub review submission was recorded.
  - The reviewer read the service-side lock independently: tec-core-backend `1d3c092`, `life.service.ts`,
    `consentWrite` line 522, `saveConversation` lines 2256–2261.
  - A save that locks first is deleted by the withdrawal; a withdrawal that locks first refuses the save.
- **Every guard added in rounds 2 – 4** was removed in turn, and a test failed each time.

**Checks on `192a42e`, all local:**
- tsc 0; lint 0 errors (the one warning, in `eslint.config.mjs`, is on `main` before this PR).
- vitest 1695/1695; `next build` passes; Playwright 51/51 twice.

**Deployed:** Vercel production built `40c7e18`, deployment status `success`. It reaches the people the redesign
switch is on for.

**Not Runtime Verified.** The owner's phone check is open:
- Arabic and English on Android Pi Browser, and iPhone if available;
- the menu's side, Me, Settings from both ways in;
- turning off full conversations inside an open conversation.

**Open, unchanged from §57:**
- The owner's production check of #160, #161 and #165.
- W10: the read on 16 Dec.
- F2's 7-day read, about 18 Dec, then T1 (#168).
- #163 with #580, and #169 with #582, after 21 Dec.
- #578 waits for 21 Dec and CI; #579 is frozen.
- The owner's decisions on HOS D1 – D4, TEC-AI-CORE and the GitHub billing.

**Not changed:** no Railway setting, no Vercel setting, no environment variable.

## 59. 11 Dec, after §58 — the three roles in force; #309 / #310 reviewed; the `503 reason=` lines analysed

**Merged by the owner's word.** Each merge went through the merge API, pinned to the reviewed head (RP-1). The
reviewed head and the merged head are in separate columns. They are equal in both rows, and `main` did not move
between the review and the merge: each merge commit's first parent is the PR's base as GitHub records it (`ab779b7`
for #313, `7493336` for #315).

| PR | What | Reviewed head | Merged head | Commit on `main` |
|---|---|---|---|---|
| KB #313 | §58 and C-02 in place | `4424be89f01297ddd2729a097fb1a9efa779ab3d` | `4424be89f01297ddd2729a097fb1a9efa779ab3d` | `7493336` |
| KB #315 | `governance/REVIEW_PROTOCOL.md` §2 names who holds each role; rev. 5; one row in `CLAUDE.md` | `b92b8b87668a7f96a6f2aab71eaf28e62f9d18a4` | `b92b8b87668a7f96a6f2aab71eaf28e62f9d18a4` | `db6910a` |

**Reviews of #313 and #315:** every verdict is GPT's, given in conversation and passed on by the owner. GitHub records
no formal review on these PRs.

**After each merge,** `main` was compared with the merged head: identical.
- `preflight.sh` on `main` at `7493336` and at `db6910a`: 24/24 both times. These are author-reported local
  preflight results, recorded in the session log, and not independently reproducible from the PR checks.
- GitHub Actions did not run, because of the billing lock.

### The three roles (KB #315), in force since `db6910a`

The owner set them on 11 Dec; `REVIEW_PROTOCOL.md` §2 is their only source.
- **The owner** decides, and gives the only merge, deploy and production approval.
- **Claude** (Claude Code) plans and executes.
- **GPT** (ChatGPT, through the owner) reviews and plans. It does not write or push to a PR's branch.
- Neither Claude nor GPT approves a merge.
- Each says when the other is wrong, with evidence.

**Review of #315, four rounds:**
- **R-315-01:** the header now says rev. 4 has been in force since KB #311 (`9bdaee7`), and rev. 5 is in force once
  #315 is merged.
  - The rev. 4 clause had been stale since #311 merged. GPT's review did not identify that, and the author fixed it
    in the same change.
- **R-315-02:** each head's CI run is documented in the PR, from that run's own check-run annotations.
  - Run `48767178520` on `bd88ba6`, and run `48768400438` on `b92b8b8`.
  - **Every GitHub Actions job:** «The job was not started because your account is locked due to a billing issue».
    GitHub recorded start and completion timestamps 1 – 4 s apart, and no execution steps.
  - **One `neutral` check** came from another integration, Cursor Automation: «Free trial usage limit reached».
    It is not GitHub Actions and not one of the three roles.
- **The last round changed the PR description only,** to say "timestamps recorded" rather than "started and
  completed". GPT gave no final verdict on that round before the merge. The files merged are the head GPT had
  accepted on content. The owner merged under §8.
- **Open, found after the merge (GPT):** the header of `REVIEW_PROTOCOL.md` on `main` still says rev. 5 «is in
  force once the owner merges it». It has been in force since `db6910a`. The header is corrected in its own
  governance change; until then, it is stale.

### KB #309 and #310 (HOS) — engineering findings; disposition: Request Changes

**Three kinds of work, kept apart:**
- **Authoring:** GPT wrote the drafts and pushed them to the two branches (9 – 11 Dec).
- **Review:**
  - **GPT's reviews.** The owner also asked GPT to review #309 and #310, in GPT's own conversation. Those reviews are
    not reproduced here.
  - **Claude's engineering review.** The owner asked Claude for one on 11 Dec («اعمل مراجعة هندسية شاملة علي pr
    309 و 310»), before the roles were set. The findings below (B1, M1 – M5) are from that review only. Its report
    is in Claude's session log. The public trace for B1 is KB #314, whose description opens «B1 from the
    engineering review of #309 / #310».
  - GitHub records no formal review and no comment on #309 or #310.
- **Fixes:** under §2, Claude executes them, on its own branches. The drafts already written stay as they are.

**Verified:**
- The frozen HOS-007 baseline: commit `7d9f07b`, blobs `26958fd`, `7ee23ea` and `5faf1ed`, identical at the frozen
  commit and at #310's head.
- The worked OR example: 3(0) + 2(30) + 1(60) = 120, and optimal.
- No new C-number. No internal link to a missing file. Every document is Draft or Proposed.

**Findings:**
- **B1, blocking:** `preflight.sh` on `main` + #309 + #310 was **23/24**.
  - `evals/check-session-canonical.sh:66` matches `C-[0-9]{1,3}` with no word boundary, so ids of the form
    `IC-nn` and `P1-SEC-nn` counted as citations of C-docs that do not exist: 17 false hits in 3 files. (The
    examples are written with `nn` here because this record is checked by the same rule.)
  - Proposed fix in **KB #314** (head `3f46470`, stacked on #310): `IC-NN` → `INT-NN`, and `P1-SEC-NN` →
    `P1-SECURITY-NN`. Only the ids changed; the frozen sources were not touched. Preflight on the proposed content
    went to 24/24.
  - GPT accepted it on content. It is **not merged**, and waits for M4.
  - Latent ids of the same kind still pass only by chance: `XDOC-` ×62, `DEC-` ×4, `UNC-` ×2. The durable fix, a
    word boundary in the checker, is a separate governance change.
- **M1:** 39 HOS-related artifacts in `audits/`, outside C-57: 12 numbered HOS specifications (HOS-001 – HOS-012)
  and 27 supporting artifacts.
  - HOS-012 cites none of C-75, C-64 and `REVIEW_PROTOCOL.md`.
  - HOS-009 cites neither C-106 nor C-123.
- **M2:** 2 of the 39 carry the Truth Framework labels (`Truth State`): HOS-003 and HOS-004. Found with a text
  search for «Truth State» over the 39 files at #310's head `b172e40`.
- **M3:** no reconciliation or traceability between HOS-003 and the Problem State O1 + O2 specification (KB #292).
  It is not shown to be a contradiction. The first place to reconcile:
  - HOS-003 classifies information as `Declared` / `Inferred` / `Unknown`;
  - O1 + O2 uses `explicit` / `inferred` / `unknown` / `corrected`;
  - HOS-003 has no `corrected` state, and names the first state differently.
- **M4:** #310 is stacked on #309.
  - At the review, #309's base was 17 commits behind `main`.
  - Against `main` at `db6910a`, both branches are 20 commits behind, and #310 is 324 commits ahead.
  - All 324 are unsigned: `git log --format=%G? main..b172e40` gives `N` for each of the 324. #310's head was
    still `b172e40` when this was checked.
- **M5:** 13,305 lines in one review unit.

**Open:** M1 – M5 are the owner's decisions. #314 is not merged before M4.

### The `503 reason=` lines — analysed; no change

**Why they remain:** tec-core-backend #577 (8 Dec) removed the six per-step lines and kept the three
`life.<step> 503 reason=…` lines. That was a scope decision, not a reversal of the attempt-log design §3 – §4, which
still has them removed after the transition. The gap had not been recorded.

**How they map to `life.attempt`:**
- `daily_cap` and `cap_unavailable` are semantically represented by `life.attempt … outcome=not_sent why=…`.
- `not_configured` also carries `provider=`, which `notSent()` does not, so there the replacement is **not
  equivalent**.

**Who reads them:**
- No automated consumer was found in the repositories and files searched: tec-core-backend (source, scripts,
  workflows), Tec-Life, Tec-App and the KB. This is not proof that no external consumer exists.
- The cost method excludes these lines (KB #306 §2.3).
- Two tests assert them:
  - `life-attempt-log.spec.ts:307`, which counts them;
  - `life-cost-cap.spec.ts:141`, which matches `reason=cap_unavailable`.

**Decision (owner, 11 Dec):**
- No code, test, PR or deploy change.
- The lines stay until the cost window closes: **21 Dec 2026, 19:54:45 UTC** (KB #306 §1).
- After that, the removal is reviewed separately, and that review must keep the provider name. Whether by
  `provider=` in `notSent()` or by keeping the `not_configured` line is not decided.
- The tests change only after the removal is approved.

### Corrections

- **The work map named a «remove the old cost lines» PR as still open.** It was not: #577 did it on 8 Dec (§54).
  The branch made for it was deleted unpushed.
- **The first note on the `503 reason=` lines said «4 tests» assert them.** It is 2 assertions and 3 comments,
  corrected in the analysis before any decision.

### Open

§58's open items, plus the decisions this section added.

- The owner's production checks:
  - #171 on the phone;
  - #160, #161 and #165;
  - #581 on Railway.
- W10: π on 11 and 12 Dec, and the read on 16 Dec.
- F2's 7-day read, about 18 Dec, then T1 (#168).
- After 21 Dec:
  - #163 with #580;
  - #169 with #582;
  - the `503 reason=` review;
  - #578, if CI runs;
  - #579 reworked.
- The owner's decisions:
  - HOS D1 – D4;
  - TEC-AI-CORE;
  - GitHub billing;
  - M1 – M5;
  - the checker's word boundary;
  - whether Cursor Automation stays installed on the KB.

**Not changed:** no Railway setting, no Vercel setting, no environment variable.

## 60. 11 – 12 Dec, after §59 — #317, #318 and #314 merged; `main`'s ruleset changed; the earlier merges and the bypass

**Merged by the owner's word,** each through the merge API as a merge commit (RP-1, KB). Two things are shown, from
two kinds of evidence:
- **The request was pinned.** Each call was `gh api -X PUT repos/yasira82/tec-knowledge-base/pulls/<n>/merge -f
  sha=<reviewed head> -f merge_method=merge`, with the `sha` values in the table's head column. The source is the
  command as Claude ran it, in Claude's session log; GitHub keeps no record of the parameters a merge call was sent.
- **The result matches.** Read from the API afterwards: in every row the merged head equals the reviewed head, and
  the merge commit's first parent is the PR's base as GitHub records it, so `main` did not move between the review
  and the merge.

| PR | What | Base (first parent) | Reviewed head = merged head | Merge commit | Merged (UTC) |
|---|---|---|---|---|---|
| KB #317 | `REVIEW_PROTOCOL.md` header: rev. 5 in force since KB #315 (`db6910a`) | `a35c8c4576fc3aaf92958d439cdafdb040e0089a` | `825b99024bec25072bd34ec6a1535a2e3d85856f` | `3eecf882ee3fdf12fce4f990ee41ac285b73d143` | 11 Dec 11:56:24 |
| KB #318 | `REVIEW_PROTOCOL.md`: `Governance State: [Governance Approved]`, scoped to rev. 4 (KB #311) and rev. 5 (KB #315) | `3eecf882ee3fdf12fce4f990ee41ac285b73d143` | `60072b0971f0418903edc94d1ca72634bc555bf7` | `f550b65f82e6db2568ad6d72b4f8b86bc84946b2` | 11 Dec 12:06:41 |
| KB #314 | The 39 HOS drafts of #309 / #310 published in `audits/` as drafts; B1 ids renamed; `audits/HOS_SET_STATUS_2026-12-11.md` | `f550b65f82e6db2568ad6d72b4f8b86bc84946b2` | `c8382486f5858f3233c071fa40dd6b86cdd39a36` | `f9892c56ea17c5709603433bc9236eb74b84ec7e` | 12 Dec 03:18:38 |

**Reviews:** every verdict is GPT's, given in conversation and passed on by the owner. GitHub records no formal review
on #317, #318 or #314.

**After each merge,** `main` was compared with the merged head: identical (`git diff <merged head> origin/main` empty).

### KB #314 — what it settled, and what it did not

- **M4, settled by the owner:** a merge commit, not a squash. A squash would have dropped from `main`'s history the 49
  commit SHAs the HOS documents cite, which existed only in the history of #309 / #310.
- **History kept:** `git merge-base --is-ancestor <sha> origin/main` is true for the frozen HOS-007 baseline
  `7d9f07b009e2d75ecd3508c4f308c74c865b8f2e`, for #309's head `bba83dd1289fb6a07d1aef61e9ad83ddd4329664` and for
  #310's head `b172e4037fde29dd82cf3dbc20401477a05853fa`.
- **The frozen files unchanged:** on `main` at `f9892c5` the three HOS-007 files have the frozen blobs — HOS-007
  `26958fd`, the decision brief `7ee23ea`, the independent math package `5faf1ed`.
- **No bypass:** before the merge GitHub reported `mergeable_state=clean` under the ruleset as changed below. The merge
  needed no bypass.
- **M1, settled by the owner:** the drafts live in `audits/`, under the conditions in `HOS_SET_STATUS` §1 — drafts
  are not approval, no C-number, HOS-003 excluded, a later move is a path change.
- **Not changed by the merge:** every one of the 39 files keeps its own status line. None is raised from Draft or
  Proposed, and merging #314 approves no document's content. `HOS_SET_STATUS` §3 copies the status lines; its
  `[Documentation Verified]` covers that copy only.
- **Still open:** #309 and #310. Closing them as covered by #314 is the owner's decision. It would be an
  administrative act, and would not change the status of any document.

### `main`'s ruleset (17653553) — changed by the owner

The owner made the changes in GitHub's ruleset settings.

**What the times are:** each is the ruleset's `updated_at` as observed in an API read after the owner said a change
was made. It is the time of the last update recorded at that read. It does not show when each item in a row was
changed: if the owner made several edits between two reads, they share one observed time. GitHub's ruleset history
endpoint answers 403 to this integration, so no version-by-version record was read.

**Before (read 11 Dec, before 13:16).** The evidence is of three kinds, kept apart:
- **From the API read:**
  - targets `~ALL`;
  - rules `deletion` · `non_fast_forward` · `update` · `required_linear_history` · `required_deployments` (empty) ·
    `required_signatures` · `code_scanning` (CodeQL) · `code_quality` · `copilot_code_review` · `pull_request`;
  - inside `pull_request`, `dismiss_stale_reviews_on_push=true` and `require_code_owner_review=true`;
  - bypass, all `always`: the repository roles 2, 4 and 5 (Maintain, Write, Admin), and six integrations.
- **Not seen in that read:** the rest of `pull_request`'s parameters. The read's output was cut off after
  `require_code_owner_review`.
- **From the session summary and the owner's screenshots, not from an API read:**
  - that last-push approval, conversation resolution and unattributed-changes approval were required;
  - the names of the six integrations: Vercel, Copilot code review, Copilot cloud agent, ChatGPT Codex Connector,
    Claude and Cursor.

**Why it had to change:** several of those rules could not be met. CodeQL does not run while GitHub billing is locked;
the PRs are opened from the owner's own account, so code-owner review cannot be given; and the commits of #309 / #310
are unsigned (§59, M4).

| `updated_at` observed (UTC) | Changes seen in the read, against the read before | Read after it |
|---|---|---|
| 11 Dec 13:16:35 | Targets `~ALL` → `~DEFAULT_BRANCH`. Gone: linear history, required signatures, `code_scanning`, `code_quality`, `copilot_code_review`. Inside `pull_request`, every requirement now `false`: stale-review dismissal, code-owner review, last-push approval, unattributed-changes approval and conversation resolution | #314 still `blocked`: `update` (Restrict updates) remained |
| 11 Dec 13:19:25 | Gone: `update` | #314 `clean` |
| 12 Dec 03:15:39 | Bypass list: the Admin role only | `RepositoryRole:5`, `always`, the only actor |

**After (read 12 Dec, after #314's merge):** targets `~DEFAULT_BRANCH`; rules `deletion` · `non_fast_forward` ·
`required_deployments` (empty) · `pull_request` (0 approvals); bypass: Admin only.

- **Outside the steps Claude listed:** stale-review dismissal, conversation resolution and unattributed-changes
  approval are now `false`. Claude's steps did not include them. They are recorded as the owner's changes.
- **What remains protected:** `main` cannot be deleted or force-pushed, and every change reaches it through a PR.

### The earlier merges and the bypass

- **Inferred, not recorded:** KB #313, #315, #316, #317 and #318, this session's API merges before 11 Dec 13:19:25
  UTC, most likely went through the bypass implicitly.
  - **What supports it:** under the ruleset as it then stood, required signatures, CodeQL and code-owner review could
    not be met, yet each merge was accepted. The account that merged holds the Admin role, which was on the bypass
    list.
  - **What it does not show:** that GitHub recorded a bypass. GitHub showed no bypass prompt, and no bypass record was
    read.
  - **Scope:** these five merges only. Earlier merges into the KB's `main` were not listed or checked here.
- The rule «a bypass needs the owner's explicit decision» was set during this work (11 Dec). The bypasses inferred
  above came before it, and none was separately approved.
- **KB #314 is not one of them:** it was merged after 13:19:25 with the ruleset satisfied (above).
- Only the KB's ruleset was read. The rulesets of the other repositories have not been checked.

### Verification

- `scripts/preflight.sh` on `main` at `f9892c5`: **24/24**. This is a local run, reported by the author. It is not
  CI: GitHub Actions does not start while billing is locked.

### Open

§59's open items, plus:
- #309 and #310: close as covered by #314, or not — the owner's decision;
- a read-only check of the rulesets of the other repositories, without any change;
- M2, M3 and M5 (§59) — the owner's decisions; M1 and M4 are settled above.

**Not changed:** no Railway setting, no Vercel setting, no environment variable, no other repository.

## 61. 12 Dec, after §60 — KB #319 merged; the fleet's rulesets inspected; a remediation plan drafted; a correction to §60

### KB #319 — §60 and C-02's pointer

**Merged by the owner's word** through the merge API as a merge commit (RP-1, KB). The call was `gh api -X PUT
repos/yasira82/tec-knowledge-base/pulls/319/merge -f sha=50fbb88cf36877c23536a9580611c3043938ab2e -f
merge_method=merge`; the source is the command as Claude ran it, in Claude's session log.

| Base (first parent) | Reviewed head = merged head (second parent) | Merge commit | Merged (UTC) |
|---|---|---|---|
| `f9892c56ea17c5709603433bc9236eb74b84ec7e` | `50fbb88cf36877c23536a9580611c3043938ab2e` | `688e3b62b7a93db0473da2ba1334bec69216cbdb` | 12 Dec 04:01:57 |

- **Review:** GPT, in conversation, passed on by the owner: changes requested on `7cf0125` (R1 – R5), approved on
  content on `50fbb88`. GitHub records no formal review.
- **Before the merge:** `mergeable_state=unstable` — checks that did not start (below); the ruleset requires no status
  check, so no bypass was needed.
- **After the merge:** `main` identical to `50fbb88`. `preflight.sh` on `main`: 24/24 — a local run, not CI.
- **CI on `50fbb88`:** run `48927537920`. GitHub created the run and its 22 jobs and marked each `failure`; every
  job's annotation reads «The job was not started because your account is locked due to a billing issue»; each has 0
  steps and no runner. Cursor Automation: `neutral`, «Free trial usage limit reached». The PR description was
  corrected to say so, with the owner's approval; the head did not change.

### The fleet's rulesets — read-only inspection

`audits/REPOSITORY_RULESETS_INSPECTION_2026-12-12.md`. The 27 repositories other than the KB, read through the API on
12 Dec; nothing changed.
- 11 with an active ruleset, 2 disabled (tec-nexus, tec-zone), 13 with none; tec-core-backend's rulesets are
  unavailable on the current plan. Every ruleset is repository-level.
- Every bypass actor is `always`. Claude's app is on 10 of the 11 active lists and both disabled ones. This is the
  configuration, not its use: bypass usage is suspected but has not been verified from merge or audit logs.
- Classic branch protection answered 403 for all 27 — a limit of this integration, not evidence of absence.

**Review (GPT, in conversation):** rev. 1 changes requested (each ruleset's source; last-push with 0 approvals;
`code_scanning`'s tool; `bypass_mode`; configured vs shown to block; merge methods). Rev. 2 **approved on content,
scoped** — the reviewer did not re-run the API reads; the raw JSON stays in Claude's session.

### The remediation plan — drafted, not approved for execution

`audits/REPOSITORY_GOVERNANCE_REMEDIATION_PLAN_2026-12-12.md`, rev. 4. Phase A (A1 – A7) is read only; no change in a
repository before every applicable Phase A item is answered for it; each step is its own approval, made by the owner
in GitHub's settings.
- A7 (branch inventory) is partly done: no release, staging or production branch exists in any of the 27; which
  branch each Vercel project deploys, and whether the human-named branches are in use, are not settled. Reading
  Vercel needs the owner's separate approval.

**Review (GPT, in conversation):** rev. 1 – 3 changes requested; rev. 4 **approved on content, scoped**, as a Draft.
That approval is not an approval to change any ruleset, role or integration.

**Changed when filed:** the two files are the reviewed revisions with only these edits — Truth Framework labels in
each header (the inspection's Verification carries no closed-list label: «Direct GitHub API reads», scoped to the endpoints under Method on 12 Dec, with no runtime behavior tested — a reading of settings is neither `[Runtime Verified]` nor `[Documentation Verified]`); the plan's
header as a quote block; the paths of the two files; one sentence in the inspection's §5 naming the plan's path; one
clause in the plan's §4 («even then, each step needs its own approval»).

### Correction to §60

§60 says, in «Why it had to change», that code-owner review «cannot be given» because the PRs are opened from the
owner's own account. **That is not verified.** The KB has `.github/CODEOWNERS`; who owns which paths, and whether a
code owner other than the PR's author exists, was not checked. The sentence is an inference. This correction does not
claim the opposite.

### Open

§60's open items, plus:
- #309 and #310 — still open; closing them is the owner's decision;
- the remediation plan's Phase A: A1 – A5 for the owner to read; A7's Vercel half after a separate approval.

**Not changed:** no ruleset, branch protection, role, integration, Railway or Vercel setting, no other repository.

## 62. 12 Dec, after §61 — KB #320 merged; #309 / #310 settled; the fleet's rulesets brought to one template; corrections to §60 – §61

### KB #320 — the inspection, the plan, §61

**Merged by the owner's word** through the merge API as a merge commit (RP-1, KB), pinned:
`sha=d077e6f161177051fa40b77b6ced823bf485c0a2` — the source is the command as Claude ran it, in Claude's session log.

| Base (first parent) | Reviewed head = merged head (second parent) | Merge commit | Merged (UTC) |
|---|---|---|---|
| `688e3b62b7a93db0473da2ba1334bec69216cbdb` | `d077e6f161177051fa40b77b6ced823bf485c0a2` | `542b502b2dd128e45a52100b6acecdb1a0d0e46b` | 12 Dec 04:51:06 |

- **Review:** GPT, in conversation: changes requested on `f321405` (the inspection's Verification line), approved on
  content on `d077e6f`. GitHub records no formal review.
- **Before:** `mergeable_state=unstable` — checks that did not start; the ruleset requires no status check; no bypass.
- **After (RP-5):** `main` identical to `d077e6f`; the four files have the same blobs as the merged head.
  `preflight.sh` on `main`: 24/24 — a local run, not CI.
- **CI on `d077e6f`:** run `48932671789`, 22 jobs, each `failure` with «The job was not started because your account is
  locked due to a billing issue»; 0 steps, no runner. Cursor Automation `neutral` («Free trial usage limit reached»).

### #309 and #310 — corrected

| PR | State | How |
|---|---|---|
| #309 | **merged** | Closed by GitHub at 12 Dec 03:18:40 UTC, the moment #314 merged: its head `bba83dd` became part of `main`'s history, and GitHub marks such a PR merged (closing commit `f9892c5`). Nobody acted on it |
| #310 | **closed** (not merged) | By the owner's decision, as covered by #314, after a check: head `b172e40` is in `main`'s history; of its 37 files, 32 are on `main` byte for byte and 5 differ only by #314's documented edits (the B1 id renames; a draft status line). One comment on the PR says so; closing it changes no document's status |
| #320 | merged | above |

**Correction:** §60 and §61 say «#309 and #310 — still open». For #309 that was already untrue when §60 was written
(after 03:18:40); for #310 it stayed true until the owner closed it. The earlier sections are left as written.

### The fleet's rulesets — what was done

**The template** is `audits/TEC_NEXUS_RULESET_PROPOSAL_2026-12-12.md`, rev. 4: GPT reviewed rev. 1 – 4 in conversation
(rev. 1 – 3 changes requested; rev. 4 accepted with no engineering objection); **the owner approved rev. 4** in
conversation on 12 Dec — «اعتمدت Rev.4، واقرأ Production Branch من Vercel». In short:
- target `main` only (`~DEFAULT_BRANCH`);
- rules: Restrict deletions · Block force pushes · Require linear history · Require a pull request;
- the PR rule: 0 approvals; dismiss stale approvals on; conversation resolution on; code-owner, last-push and
  unattributed-changes approval off; **squash only**;
- **bypass list empty** — including for the repository owner. The emergency path is disabling the ruleset.
- **Admin bypass:** rev. 4 §7 left open whether the owner keeps a Repository admin entry (recommended: no). The owner
  approved rev. 4 and, at Tec-Nexus step 5, removed the Repository admin entry («شيلتو»); every ruleset since was made
  with none.
- Removed where present: Restrict updates, required deployments (empty list), required signatures, code scanning
  (CodeQL), code quality, code coverage, Copilot review. Signatures and the analysis rules return only when they are
  shown satisfiable (billing; agents' unsigned branch commits).

**Who did what:** the owner made every change in GitHub's settings — in Tec-Nbf and Tec-Brookfield too (the owner:
«خلصت الخمسة الباقيين و كمان nbf و Brookfield»). Claude read the evidence before and checked after,
through the API. Vercel's production branch was read by Claude (read only): for Tec-Nexus on the owner's explicit
approval; for the other projects on the owner's «اعمله زي nexus», taken as covering the same read — recorded here as
Claude's reading of that instruction.

**Phase A evidence for the 26 repositories checked before the change** (API, 12 Dec): no other long-lived branch than `main` (agents' branches, and a
few human-named working branches the owner confirmed are not important); Vercel's production deployments all from
`main` in every entry that could be read — for the last 7 projects, 95 of the 100 entries returned; 5 had truncated
fields and could not be checked, so for those 5 the branch is Unknown; recent merges squash, signed by GitHub;
no workflow that pushes to `main` (`publish.yml` runs after a merge; `release.yml` on tags; `fleet-drift` opens issues).
A1 / A4: the owner's screenshots for core-backend, Nexus, Zone, Fundx, system and Estate; for the others, the owner's
statement that he checked (no classic rule, no collaborator). A2 (Rule insights): Unknown — not reached; the API
answered 403.

**Result, read through the API after the changes** (`updated_at` observed, UTC; 4 rules, bypass empty, target `main`,
every PR setting as the template, and the four rules in force on `main` sourced from that ruleset — in every row):

| Repository | Ruleset | Before | Done | `updated_at` |
|---|---|---|---|---|
| Tec-Nexus | `18529219` | disabled, 11 rules, 9 bypass | edited in three saves, then enabled | 07:20:49 |
| Tec-Zone | `18507741` | disabled, same | edited in one save, then enabled | 07:37:50 |
| Tec-Fundx | `29351735` | none | created | 07:45:51 |
| Tec-system | `29352241` | none | created | 07:52:02 |
| Tec-Estate | `29352532` | none | created | 07:56:57 |
| Tec-Explorer | `29352843` | none | created | 08:01:35 |
| Tec-Alert | `29353136` | none | created | 08:04:40 |
| Tec-Dx | `29353250` | none | created; merge methods corrected | 08:19:18 |
| Tec-Nx | `29353337` | none | created | 08:07:19 |
| Tec-Titan | `29353457` | none | created | 08:08:57 |
| Tec-Vip | `29353578` | none | created | 08:10:36 |
| Tec-Epic | `29353671` | none | created | 08:12:06 |
| Tec-Insure | `29353726` | none | created | 08:13:20 |
| Tec-Elite | `29353816` | none | created | 08:14:35 |
| Tec-Legend | `29353955` | none | created | 08:16:02 |
| Tec-Connection | `18500835` | active, 9 rules, 4 bypass, `~ALL` | edited, kept active | 08:26:54 |
| Tec-Assets | `15664924` | same shape | edited | 08:28:26 |
| Tec-Commerce | `15931923` | same shape | edited | 08:29:55 |
| Tec-Ecommerce | `17349458` | active, **no PR rule** | edited; PR rule added | 08:32:53 |
| Tec-Analytics- | `18207345` | active, 10 rules, 10 bypass | edited | 08:36:05 |
| Tec-App | `15662577` | active, 9 rules, 3 bypass | edited | 08:39:02 |
| tec-template-base | `15674252` | active, 10 rules, 5 bypass | edited | 08:42:25 |
| Tec-ui | `17362467` | active, 10 rules, 8 bypass | edited | 08:44:21 |
| Tec-Nbf | `29355676` | (not inspected before) | created | 08:46:24 |
| Tec-Brookfield | `29355708` | (not inspected before) | created | 08:47:40 |
| Tec-Life | `18479715` | active, 9 rules, 4 bypass | edited | 08:48:40 |
| tec-auth | `17941715` | active, 10 rules, 6 bypass (Role 4, not 5) | edited | 08:49:53 |
| TEC-SDK | `17239115` | active, 10 rules, 5 bypass | edited (renamed `TEC-SDK` → `main`) | 08:51:28 |

- **Open PRs after the changes:** none blocked by a rule. Those that cannot merge are `dirty` (a merge conflict) — most
  are the old `claude/tec-knowledge-base-review-6wzngc` PRs (e.g. Nexus #53, Zone #73, Titan #48). Not a ruleset
  question; whether to close them is the owner's.
- **Not yet verified:** a merge under the new rules. The first real squash merge in each repository is the evidence.
- Tec-Nbf and Tec-Brookfield were outside this session's GitHub scope, so Claude gathered no evidence for them before
  the change; the owner created their rulesets, and Claude attached them read-only only to read the result. Counted:
  **28 repositories now carry the template — 26 with evidence gathered before the change, 2 checked only after it.**

**tec-core-backend (A5):** private; GitHub's banner: «Your rulesets won't be enforced on this private repository until
you move to GitHub Team organization account.» One ruleset `main`, configured `Active`, 9 rules, bypass Maintain ·
Repository admin · Vercel · Claude (all «Always allow»), targets Default + All; no classic rule. **The owner's interim
decision:** accept and document — not an accepted final state. Configured rules are not enforced protection; manual
review and merge discipline is not equivalent to protection GitHub enforces. Nothing was edited; it is not made public;
no move to GitHub Team before its cost is assessed and the CodeQL / signature rules are adjusted for it.

**The KB is not on the template.** Its ruleset (§60) keeps the Admin role on the bypass list, allows merge commits
(RP-1: the KB merges with merge commits), has no linear-history rule and keeps `required_deployments` (empty). It was
not changed on 12 Dec.

### Deviations from the written steps

- **Tec-Nexus, the save of steps 3 – 4:** the page showed 8 bypass actors while the API had 9; saving it removed Cursor
  (`1210556`) — a change outside that step, in the direction of step 5. Since then the page and the API are compared
  before a save.
- **Tec-Zone:** edits were begun on the page before its evidence was gathered; they were reverted unsaved, and redone
  after.
- **Tec-Nexus was enabled** by the owner a moment before the written steps for it arrived; the result matches the
  design.
- **Tec-Fundx and Tec-system** were created Active at once, without the Disabled stage, and their A1 / A4 screenshots
  came after. **The owner then decided** that the remaining repositories without a ruleset are created Active at once,
  checked immediately after, and any difference corrected — recorded as the owner's decision, not a deviation.
- **«Any difference → disable» was revised for Tec-Dx:** one setting (merge methods) differed; disabling would have
  removed all protection for one field of limited effect, so it was corrected instead, and re-checked.

### Corrections

- **In conversation, Claude counted the KB among the repositories «protected and on the template».** It is protected,
  but not on the template (above).
- **§60's code-owner sentence** — corrected in §61.

### Open

§61's open items, plus:
- the old `claude/tec-knowledge-base-review-6wzngc` PRs across the fleet — close or keep, the owner's;
- tec-core-backend — the interim decision stands until the owner decides on the plan;
- when GitHub billing returns: whether CodeQL and signatures come back, repository by repository;
- the first squash merge under the new rules, per repository — the evidence that merging works.

**Not changed by Claude:** no ruleset, branch protection, role, integration, Railway or Vercel setting was changed by
Claude; every ruleset change above is the owner's, in GitHub's settings.

## 63. 12 Dec, after §62 — KB #321 merged; the old PRs verified; the Tec-Nexus trial; the refresh rotation design (tec-core-backend #583)

### KB #321 — §62

Merged through the merge API as a merge commit (RP-1, KB), pinned to the reviewed head.

| Base (first parent) | Reviewed head = merged head | Merge commit | Merged (UTC) |
|---|---|---|---|
| `542b502b2dd128e45a52100b6acecdb1a0d0e46b` | `9a7c14e3c3fad0547ad964b27424c965db693486` | `7984961b88b39466b4fbaf3a37f5fa152cd1edcc` | 12 Dec 09:27:32 |

- **Review:** GPT, in conversation. Rounds 1 – 3: P1 – P7, then the Phase A heading. Accepted on `9a7c14e`. GitHub
  records no formal review.
- **After (RP-5):** `main` identical to `9a7c14e`, the blobs the same; `preflight.sh` 24/24, a local run.
- **CI:** run `48957351234`, 22 jobs not started (billing).
- Recorded here instead of in a PR of its own: the owner approved deferring this record to the next real work.

### The old `claude/tec-knowledge-base-review-6wzngc` PRs — verified, and a correction

**Correction.** Claude first classed 19 of the 23 open PRs on that branch as «likely superseded», from their titles
matching later work. That was wrong. The owner objected («ال prs ديه كلها شغل عملناه ازاي عاوز تغلقو ونعيد الشغل من
الاول ؟»), and GPT recommended verifying before closing anything. The verification showed:
- **Group A (19):** Nexus #53, Zone #73, Fundx #46, system #54, Estate #53, Explorer #65, Alert #57, Dx #55, Nx #51,
  Titan #48, Vip #48, Elite #49, Insure #51, Epic #59, Legend #52, Connection #98, Analytics- #69, Nbf #32,
  Brookfield #28.
  - Each carries the engineering audit's fixes (17 TEC-AUDIT commits), none of which is in `main`'s last 100 commits.
  - Each also carries `zod` ^3 → ^4.6.7, `happy-dom` ^18 → ^21.0.4 and `@yasser172/tec-sdk` ^1.2.2 → ^1.4.0.
  - `src/lib/gateway-fetch.ts` is absent on `main`.
  - Titan #48, Nbf #32 and Brookfield #28 have a merge conflict.
- **Group B (4), all HOLD:** Tec-App #325, KB #228, tec-core-backend #505, Life #111.
- **No PR was closed.** Each is kept until its work is moved or decided.

**«Mergeable» is not «safe»** (shown by the trial below). GitHub calls 16 of the 19 mergeable. For Tec-Nexus #53,
`git merge-tree` merges it with no conflict, **and the result enforces a named `connect-src` list without
`socialchain.app`**. That would bring back the Pi sign-in break of #324, with CI not running to show it.

### The Tec-Nexus trial — local only

The owner and GPT approved it with limits: a local branch and the checks; no push, no PR, no edit to #53, no merge,
no deploy, and none of the other 18 before the result is reviewed. All of these were kept.

| Item | Value |
|---|---|
| `main` | `e02b0b78199f9b78ee822a577c2731d165ac5723` |
| PR #53 head | `7380d2abe84264411b4df571b1a000bf52c53551` (untouched) |
| trial branch (local) | `claude/nexus-audit-trial`, head `57d0382d0cd40708e3c1e7b49cca8bfb9cad1a1c` |
| trial vs `main` | 67 files, +2421 −422 |

- **Picked:** 19 of #53's 21 commits, each patch-id identical to its source (manifest and patches given to GPT, who
  recomputed them).
  - **Excluded:** `41cc7ee` and `7380d2a`, the arrival commits. Every file they touch is byte-identical on `main`
    through #54.
- **Added in the trial (5):**
  - `20c28a4` reverts `cae1af0`. `main` already decided on an enforced `'self' https: wss:` with the named list
    Report-Only (#57, #58), after the enforced list broke Pi sign-in (#324);
  - `c02b6e8` adds the `sso-once` mock to the refresh-token test, as `main`'s other sso tests have it. A negative
    control shows `replayed` and `unavailable` are still refused;
  - `71e9980` (P1-4): a paid, active Pro answer without a boolean `isExpired` reads FREE;
  - `9ded8ed` (P1-3): a refresh answer without a rotated refresh token is `unavailable`, not a success;
  - `57d0382`: two of `main`'s refresh fixtures now carry the rotated token, as auth-service always sends it.
- **Checks at `57d0382` (local; CI not run):**

  | Check | Result |
  |---|---|
  | `npm ci` | pass |
  | lint | pass (0 errors, 1 warning that predates the trial) |
  | vitest with the coverage floor | pass, 46 files / 265 tests |
  | build | pass |
  | typecheck | 1 error, `src/__tests__/pinet-frame.test.ts:18`, the **same on `main`** (from #60) |

- **`npm audit`:**

  | | Critical | High | Moderate | Total |
  |---|---|---|---|---|
  | all deps, main → trial | 2 → 1 | 18 → 9 | 38 → 38 | 58 → 48 |
  | production, main → trial | 0 → 0 | 16 → 7 | 31 → 30 | 47 → 37 |

  - The new advisory is `@vitest/coverage-v8` (moderate, dev only).
  - 7 production Highs remain.
- **Security finding — deferred, not closed:** TEC-AUDIT-0018 (`connect-src`). Nexus enforces `'self' https: wss:`.
  An injected script could post the script-readable `tec_access_token` (ADR-001) to any https host until the named
  list can be enforced.
- **Open from GPT's review of the trial:**
  - **P1-1:** the apps' single-flight refresh holds only inside one instance. Traced to auth-service, below.
  - **P1-2:** the refresh token inside the URL JWT from `pi-login`, which is already on `main`. GPT recommends an
    exchange code issued and consumed by auth-service. It needs its own design (D-5).
- The trial is not approved as the model for the other 18 yet.

### The refresh rotation design — tec-core-backend #583

**Why:** P1-1 traced to `refreshToken()`, which reads `blacklist:<token>` and then writes it in two commands. Two
concurrent requests can fork one refresh token into two live sessions.

**Process:** 23 revisions, each reviewed by GPT on the file itself. Claude's own errors, found by the review or by
tracing for it, were each recorded in the revision that fixed them. The main ones:
- an unproved network bound (rev. 11);
- a case-C proof that missed an interleaving (rev. 13);
- a lifetime wait that protected nothing once CLAIM read `blacklist:` for good (rev. 10);
- `ACL LOAD` replacing every user (rev. 16);
- one `CLIENT SETINFO` call where ioredis sends two (rev. 17).

**The owner's decisions:**

| # | Decision |
|---|---|
| D-1 – D-7, D-9, D-11, D-12 | approved as proposed |
| **D-8** (Redis durability) | **not approved** on rev. 18 (the canary is not a proof of no loss). Reworked: T-1 topology; a restart gate bound to `run_id`; R-2 for a clean recovery with positive provenance; R-1 otherwise. (a), (c), (d) approved as design; **(b) `always` vs `everysec` deferred until O-8** |
| **D-13** (the old/new race) | **refused.** Replaced by a sequential cutover: a refresh gate the operator opens only after the Redis fence. A rollback reverses it |
| D-14 | O-8, measure `always` first — approved |

**The PR:**
- The designated branch carries tec-core-backend **#505** (HOLD), so pushing there would have changed #505. **The
  owner chose a new branch from `main`**: `claude/refresh-rotation-design`.
- One file: `tec-auth-service/docs/REFRESH_ROTATION_DESIGN.md` (1617 lines), Rev. 23, with the status lines set to
  «Design Approved — owner, as a design only».
- **Merged by the owner's word** («ادمج #583») as a squash, pinned:

| Base | Head | Squash on `main` | Merged (UTC) |
|---|---|---|---|
| `1d3c092dd449029092b03e165e853fdb4bef5376` | `cc604abc66a0427daca0a27c01a25ff204e81d8d` | `8480a29719816b6015445edd02dd6646fa53047d` | 12 Dec 13:12:20 |

- **After:** the file's blob on `main` equals the head's (`6fe0b29`). #505 is unchanged at `fdd7b47`. No check run
  started on `cc604ab` (billing).
- **Review before the merge:** GPT reviewed every revision on the file itself, and closed the review on Rev. 23 with
  no open finding. The merged file is Rev. 23 with only its two status lines changed ([Draft] → Design Approved, and
  the status sentence). That difference was sent to GPT with the merged file.
- **A further look after it:** that send asked for a further, separate look at the merged file. The owner merged
  before that further look answered. Any change it asks for is a new PR.
- **Not approved by it:** implementation, deployment, D-8(b). **Ops checks O-1 – O-8 not done**, still [Assumed].
- **Found on the way, each a separate change** (named C1 – C6 in the design's §5, not KB C-docs):
  - **C1 / C6 (Hub):** four server paths drop the rotated refresh token, and some turn a 503 into a 401.
  - **C2 (Hub):** `admin/auth-debug` spends the admin's real refresh token.
  - **C3 (template apps):** `resolve-incomplete` can never refresh.
  - **C5 (23 apps + tec-auth):** an unused helper logs out on any non-OK answer.
  - **Logout** never revokes a refresh token.

### Open

§62's open items, plus:
- **the Tec-Nexus trial:**
  - its approval as the model;
  - P1-1, now designed in #583 but not built;
  - P1-2 (the exchange code);
  - TEC-AUDIT-0018;
  - the 7 production Highs;
- **the other 18 Group A PRs:** not started; the method is decided after the trial;
- **Group B (4):** HOLD;
- **the refresh rotation work, each step its own approval:**
  1. C1 + C6 (one Hub PR), C2, C5;
  2. ops checks O-1 – O-8;
  3. step 0 (ACL users);
  4. the implementation;
  5. the cutover;
- **after GPT's further look at the merged file:** any change it asks for, as a new PR.

**Not changed by Claude:**
- no push to any `claude/tec-knowledge-base-review-6wzngc` branch;
- no edit to PR #53 or #505;
- no Railway, Vercel, Redis or GitHub setting.

Apart from this record's own branch, which is pushed only with its PR and only on the owner's approval, the only push
was `claude/refresh-rotation-design` (#583).

## 64. 12 Dec, after §63 — KB #322 merged; the Life redesign checked on the owner's phone

### KB #322 — §63

Merged through the merge API as a merge commit (RP-1, KB), pinned to the reviewed head.

| Base (first parent) | Reviewed head = merged head | Merge commit | Merged (UTC) |
|---|---|---|---|
| `7984961b88b39466b4fbaf3a37f5fa152cd1edcc` | `79a6081` | `5e6b2ee578dc1f0a5eed324ecd86fa92c158e5bd` | 12 Dec 13:45:03 |

- **Review:** GPT, in conversation. Round 1: two fixes (the last line's push claim; the order of #583's review),
  amended before any push. Round 2: accepted. GitHub records no formal review.
- **After (RP-5):** `main` identical to `79a6081`, the blobs the same; `preflight.sh` 24/24, a local run.
- **CI:** not started (billing).

### The Life redesign on the owner's phone — 12 Dec

The owner's Android phone, signed in to `life.tecosystem.app/app`, local time 3:55 – 3:59, by screenshots sent in
conversation. The address bar shows ⚠; the owner attributes it to the app not yet being approved by Pi's Core Team.
Claude did not examine it.

**Runtime Verified (Tec-Life `main` `40c7e18`, deployed 11 Dec):**

| PR | What was seen |
|---|---|
| #165 | The week's trend sentence on Today |
| #171 — the menu | ☰ opens the side menu: New conversation, My journey («رحلتي»), Skills, Privacy and what the coach reads, Life Pro, and the kept conversations with their dates and message counts |
| #171 — «رحلتي» | The sheet opened from the menu lists 8 kept summaries, newest first (9 Dec → 19 Oct), each foldable, with «Download (JSON)» |
| #171 — «Me» | Short, as D-M2 fixed it: Skills (one skill, its level), the journey's card «٨ ملخصات · ١٥ محادثة» with «افتح رحلتي», the budget, «All settings». The card's count matches the sheet's |
| — | Arabic digits in the goals |

The owner also edited a goal and added a skill from Skills › Manage; both saved («كلو تمام»).

**Not Runtime Verified by these checks — a correction.** Claude asked the owner to «edit a goal or a setting and
save» as the check of #160 and #161. That was wrong: #160 changes how a **coach proposal** (goal or skill) counts as
added, and #161 how a **journey summary** counts as kept (§56). Editing a goal and adding a skill from Skills use
neither path. The 8 summaries shown were all kept before #161 was deployed (the newest is 9 Dec).
- **#160 and #161 still need:** in a coach conversation, add a proposed goal or skill, and keep the conversation's
  summary; both still shown after a reload.
- **tec-core-backend #581:** a single skill add answers in production. The race it fixes (two adds of one name at
  once) is covered by local tests only, and the owner's Railway check that its commit is the one deployed is still
  open. Not Runtime Verified.

**Seen, not a defect.** The oldest summary (19 Oct) is in formal Arabic and the third person («يريد أن يعود…»); the
others address the person in Egyptian Arabic («أنت عايز…»). It predates the change of voice. A kept summary is
shown as it was kept.

**Decided (owner, 12 Dec):** the item stays «رحلتي». No rename to «ملخصاتي».

### Open

§63's open items, less #165 and #171's runtime check, plus:
- the owner's check of #160 and #161 as described above;
- #581's Railway check.

**Not changed by Claude:** no push other than this record's own branch, which is pushed only with its PR and only
on the owner's approval; no Railway, Vercel, Redis or GitHub setting.

## 65. 12 – 13 Dec, after §64 — the Hub's production was pinned to #331 for 16 days; found, fixed, promoted

> **Names.** C1, C2, C5 and C6 below are changes from the refresh rotation design (tec-core-backend
> `tec-auth-service/docs/REFRESH_ROTATION_DESIGN.md` §5.3), which writes them with a hyphen between the C and the
> number. They are written without it here so the KB's gates do not read them as C-docs.

### The Hub's production deployment — the incident

**What was true from 27 Nov to 13 Dec.** `hub.tecosystem.app` was served by the #331 build: commit `abcda47`,
built 21 Nov 10:50 UTC (deployment `isgou3tjw`). On 27 Nov the owner made an **Instant Rollback** to it. Vercel
recorded the reason as: «Hub BFF calls fail: API_GATEWAY_URL empty in dpl_51h7 (relative /api/… URLs) — back to
#331 deployment until the env var is fixed». An Instant Rollback also **turns off the automatic assignment of
custom domains**, and it stayed off.

**The consequence.** Every later merge to Tec-App `main` started a production build, and every build reported
**Ready** (the GitHub commit status was `success`). But **none of them was assigned to `hub.tecosystem.app`**, so
not one was live:

| PR | Commit | Built (UTC) | Live? |
|---|---|---|---|
| #332 (the PiNet frame) | `3aeabd8` | 27 Nov, 4 builds | no |
| #334 (C1 + C6) | `979968c` | 12 Dec 15:21 | no |
| #335 (C2) | `738b7ee` | 12 Dec 15:35 | no |
| #333 (the `pinet-frame` test) | `88cc3a7` | 13 Dec 07:52 | no |

**A correction to this record's conversation.** On 12 Dec Claude reported #334 and #335 as «deployed». That was
wrong. Both **built**, and both were **Ready**. Neither was **promoted to production**.

> Three different facts must not be read as one. A **build success** means the code compiled. A deployment that is
> **Ready** can serve a URL. A **production promotion** means the custom domain points to that deployment. After a
> rollback, only the third one makes a change live.

**The cause, found on 13 Dec.** The rollback's recorded reason («empty») was not the root cause.
- **What the broken build said.** `GET /api/health` on the `88cc3a7` build (`bs6hlblha`) answered
  `online: false` with «Failed to parse URL from https://api-gateway-production-6a68 .up.railway.app/health».
  The Hub's `API_GATEWAY_URL` on Vercel held **a space before `.up.railway.app`**. Vercel showed the variable as
  «Updated Nov 27», the day of the rollback.
- **What the live build said.** The same check on `isgou3tjw` (#331, built before that edit) answered
  `online: true`.
- **Zone's gateway URL was valid at the time of the check.**
  - **The deployment:** Tec-Zone `tec-zone-4bww4goiu`, commit `60023fd`, 13 Dec.
  - **The route's source:** `src/app/api/ready/route.ts` **at `60023fd`** (blob `4807f51`, unchanged since
    `fceb427`, 18 Sep). It fetches `${API_GATEWAY_URL}/health` and reports ready only on an `ok` answer. A
    malformed URL makes the fetch throw, which reports not ready.
  - **What it answered:** `ready: true`, its `api-gateway` check `ready: true` (about 08:15 UTC).
  - **The conclusion:** Zone's gateway URL was valid for that deployment, at the time of the check. This shows that the fault was not one
  value shared by every project. **It does not show** the state of the variable in the other apps, which were not
  checked. (§42 had recorded Commerce and Assets missing the
  same variable: a different fault, in other projects.)

**The fix (13 Dec).** Each step was taken by the owner, on Vercel, from the phone. Claude read only. Claude has no
permission to read the project's environment variables, and it changed no setting.

| Step | What happened | Check |
|---|---|---|
| 1 | The owner re-typed `API_GATEWAY_URL` (Production and Preview) without the space | screenshot |
| 2 | **Redeploy** of `88cc3a7`, the build cache off. The result was `p30c0b51a`, 08:24 UTC, «Production Staged» (custom domains not assigned) | Vercel API |
| 3 | Claude checked `p30c0b51a` before it was promoted: `/api/health` → `online: true`, `buildSha 88cc3a7`, gateway `status: ok`; `/` → 200 | Vercel API |
| 4 | The owner chose **Promote** on `p30c0b51a`. Its environment became «Production Current» | screenshots |
| 5 | Claude checked `hub.tecosystem.app/api/health` → `online: true`, `buildSha 88cc3a7`. The CSP's `frame-ancestors` now includes `*.pinet.com pinet.com`, so #332 is live | Vercel API, about 10:04 UTC |
| 6 | The owner opened the Hub on the phone (Pi Browser, 12:07 local) and was signed in: greeting, the wallet card, the navigation | screenshot |

**In production from 13 Dec:** #332, #334 (C1 + C6) and #335 (C2). #333 is a change to a test file: it is in the
source of the promoted build, but it is not a runtime feature.

**Rollback path:** Instant Rollback to `isgou3tjw` (#331). That puts production back on the 21 Nov build, so it
takes away everything in the current build (`88cc3a7`): #332, #334 and #335, and #333 (a change to a test file,
which is in the build's source but is not a runtime feature).

**Not yet verified:**
- **#334 under a real expiry.** The session must renew once the access token has expired: sign in, leave the Hub
  longer than the access token's lifetime, come back, and the session is still there, with no sign-in loop.
- **The balance.** The owner's screenshot shows `0.00 π`. Whether that is the true balance is not yet confirmed by
  the owner.
- **The ⚠ in the address bar.** It is present here as it was in §64. Not examined.

**Lessons:**
- **After an Instant Rollback that leaves custom-domain assignment disabled, a merge is not proof of a production
  deployment.** From that moment, «Ready» on a commit says nothing about production. The production URL's
  `buildSha` is the check. (This was seen with Vercel's Instant Rollback; other kinds of rollback were not examined.)
- **A rollback's recorded reason is a hypothesis.** «Empty» was wrong, and the health endpoint's own error message
  gave the real cause in one request.

### Life #160 and #161 — Runtime Observed (12 Dec, after §64)

These are the checks §64 named, on the owner's phone, by screenshots sent in conversation:
- **#160:** a goal proposed by the coach was added, and it was shown in My goals.
- **#161:** a conversation's summary was kept, and it was shown in «رحلتي» dated 12 Dec.

**Not checked:** the reload after each one, which §64 asked for. It is not recorded in the screenshots, so neither
change is recorded as Runtime Verified. It is still open.

### Merged on 12 – 13 Dec (each by the owner's decision; reviewed by GPT in conversation; CI not started — billing)

| Repository | PR | What | Merged commit | Production |
|---|---|---|---|---|
| Tec-Life | #172 | friction: «steps not followed up» waits one calendar day | `02ca851` | deployed 12 Dec |
| Tec-App | #334 · #335 | C1 + C6 · C2 | `979968c` · `738b7ee` | live only from 13 Dec (above) |
| tec-core-backend | #584 | design §5.1: the template's refresh route as it is on `main`, and the Nexus trial apart | `3f3fda9` | documentation |
| tec-template-base | #65 | C5, plus the repair of `fleet()` (`fleetList`; broken since #56) | `92808e4` | template |
| tec-auth · TEC-SDK · Tec-ui · tec-core-backend | #19 · #17 · #26 · #585 | npm Trusted Publishing; publishing by hand only (and a Release, in tec-auth) | `fb447fc` · `b6f6d66` · `3c47a33` · `9f51b2b` | nothing published; npm not set up yet. A new trusted publisher must complete its first successful publish within 48 hours, or it expires; once that first publish succeeds, this initial expiry no longer applies |
| 24 repositories | `pinet-frame` | `(all[0]?.[1] ?? '')`; 20 fix TS2532, 4 unify a copy (no error there) | per PR | 23 builds Ready (the template has no deploy) |

### C5: what it changes at runtime — a finding (13 Dec, the reviewer)

- **The helpers have no callers.** `refreshAccessToken()` and `fetchWithAuth()`, the helpers C5 changed, are
  called nowhere: not in the template, not in the 20 fleet apps, not in the Hub, Commerce, Assets or Ecommerce.
  No app imports tec-auth's copy either.
- **The scope of that search.** It searched for both names in non-test files, outside the helper's own file
  (`src/lib-client/pi/pi-auth.ts`).
  - tec-template-base `main` `92808e4`;
  - the 20 fleet apps, each on its `main` as cloned on 13 Dec at 04:41 UTC (the commits are listed in tec-core-backend
    #584's description);
  - Tec-App `738b7ee`, Tec-Commerce `83ad55e` (and #101's head `8f19474`), Tec-Assets `1b1f772` and Tec-Ecommerce
    `e44fad5`, each on `main`;
  - for tec-auth's copy, an import of either name from `@yasser172/tec-auth` in the same trees.

  A caller added after these commits would not be covered.
- **What that means.** C5 has **no current runtime effect**, because neither helper has a caller. Its value is
  **preventive**: it corrects the helper for future consumers. This does not mean sign-out behaviour is now the
  same in every app: each app's own paths decide it, and they were not unified.
- **Commerce's page refreshes on its own path.** `src/app/app/page.tsx` has its own `refreshToken()`, which returns
  `res.ok`. After a 401 it refreshes, retries once, and on failure shows nothing (`catch { /* silent */ }`). It
  never signs out.
- **Consequence for Commerce #101.** Its value is the refresh route (refresh token as Bearer, both tokens
  required, refusal → 401, anything else → 503). It is not C5.
- **The reviewer's decision on #101 (13 Dec).** The evidence is **accepted for the route, within its scope**: the
  19 full-cycle tests against a stand-in for auth-service, that stand-in matching auth-service's contract on
  `main`, and the Hub running the same contract in production since 13 Dec.
  - **It is not an end-to-end verification.** Commerce has not renewed a real session after an access token
    expired, in Pi Browser, against the real gateway. That stays open, for a test account in a suitable
    environment. No real user's session is put at risk for it.
- **The page's silent failure is a separate decision.** After a refused refresh, Commerce's page shows nothing.
  That is a defect in how the page handles the session, and it needs its own design. It is not a reason to doubt
  the route.

### Open

§64's open items, plus:
- **#334 under a real expiry**, as described above;
- **the owner's balance and the ⚠ mark**, as described above;
- **tec-template-base #66** (`pinet-frame.test.ts` into `template-sync.json`'s `shared`): reviewed, not merged;
- **tec-auth #18** (1.2.1): not merged. A merge no longer publishes, since #19;
- **Zone #82:** the code review is positive. A Preview test cannot exercise a helper that nothing calls;
- **Commerce #101:** the route is accepted within its scope. The end-to-end renewal after a real expiry stays open
  (a test account);
- **Commerce's page**, which fails silently after a refused refresh: a separate decision and design;
- **C5 is not propagated to the 18 other apps** (local branches, never pushed), by the reviewer's agreement: a
  preventive change, and nothing there calls the helper;
- **npm Trusted Publishing:** once billing is resolved, create each package's trusted publisher, then publish
  within 48 hours. No old token or secret is deleted before all four have published.

**Not changed by Claude:** no Vercel, Railway, npm or GitHub setting; no push other than PR branches.

## 66. 14 – 17 Dec, after §65 — the payment review track: F-MIGRATE-ROLLEDBACK's engineering review accepted, its integration test with #592 + #593 on real PostgreSQL, the naming policy, precheck v3 – v3.2.1; R6-1 accepted in design; the Mainnet gate stays open

> Truth State: **[Current State]** for what is on GitHub (Draft PRs, `main`) · **[Planned State]** for everything
> marked local, proposed or open. Verification: **[Code Verified]**. The evidence comes from three places, kept apart:
> - **E7 and precheck v3 – v3.2.1 (§66.4):** PostgreSQL 16 on the build machine, scratch databases only;
> - **integration, recovery and R6 tests (§66.1, §66.8):** a local test environment on the build machine
>   (PostgreSQL 16, scratch databases; a local PgBouncer only where a test says so);
> - **D8 Sentry delivery (§66.8):** a separate Railway test project, created and later deleted by the owner, with its
>   own test database and its own Sentry project — not a local run, and not production.
>
> GitHub Actions does not start for this account, so none of this is CI.
> **Nothing in this section is deployed.** No production database was read or written by Claude. No production
> Railway setting changed. A passing test here is not a deploy approval, and an engineering acceptance is not an operational one.
>
> **Public-repository rule (owner, 15 Dec, KB #326 «من غير التفاصيل»):** an open production finding is listed here
> by id, severity and status only. Its mechanism, diffs, probes and full reports stay in the owner's private evidence
> pack (the recovery ledger and its verified bundles). Where this section says «private», the detail exists and is
> held there.
>
> Roles (governance): Claude implements and prepares evidence · GPT reviews (in conversation, passed on by the owner)
> · the owner approves every push, PR, merge and deployment.

### Where things stand on GitHub (17 Dec)

| Item | State | Head |
|---|---|---|
| tec-core-backend `main` | unchanged since #589 / #590 | `fa748be` |
| #592 Payment State Integrity (PSI) | Draft | `88ac7ee` |
| #593 D8 unknown-flags alerts (stacked on #592) | Draft | `b6ecf79` |
| #591 owner checks | Draft | `4596d4d` |
| Tec-App #336 (the Hub sends the Pi access token) | Draft | — |
| branch `claude/psi-d8-sentry-test` (test harness, must never merge) | no PR | `331834a` |
| KB #326 (payment review ledger, 14 – 15 Dec) | Draft | `b9bca20` |

Local only, never pushed: F-MIGRATE-ROLLEDBACK `8b499ca` → `af276c9` → `c42973c` (branch
`local/f-migrate-rolledback-r1e`); R6-1 `aba02ea` → `b1c9e0a` (`local/r6-1-created-xid`); the R6-1 trigger draft
(uncommitted, preserved as snapshot refs); the integration snapshot `43e5961` (below). Every local ref is in a
verified git bundle; the recovery protection was **approved by the reviewer on 16 Dec 11:03Z** (22 bundles, 47
heads, 43 local refs, 0 unprotected).

### 66.1 Integration: `c42973c` + #592 + #593 on real PostgreSQL

Asked by the reviewer on 16 Dec 11:10Z as the condition before any merge of A1 (F-MIGRATE-ROLLEDBACK). Run 16 Dec
11:12 – 11:22Z.

| Case | What | Result |
|---|---|---|
| I1 | fresh database | PASS — 8 payment migrations applied in folder order, status up to date, no drift |
| I2 | second start | PASS — no deploy, record unchanged |
| I3 | database left by `main` (5 migrations) | PASS — the three PSI/D8 migrations applied in order, the new CHECK validated, no drift |
| I4 | database left by #592 (7) | PASS — only the D8 migration applied |
| I5a | a migration blocked by a lock, short lock timeout | PASS — start refused, nothing after it applied |
| I5b | lock gone, the failed row unresolved | PASS — refused before deploy, record untouched |
| I5c | after `prisma migrate resolve --rolled-back` | PASS — re-applied, the next one applied, test row kept, no drift |

On the same tree: real-PostgreSQL specs **82/82**; payment unit tests **681 passed, 0 failed**; migrate tests
**55/55**; `tsc` and build exit 0; lint 0 errors (its 3 warnings are the same on `b6ecf79`); the 17 copies of
`scripts/migrate.cjs` identical. **Failed runs kept, not deleted:** run 1 (6/7 — a counting bug in the test harness,
fixed in run 2) and run 3 (an extra case Prisma itself refuses with P3012 — not reachable, removed). Run 4: 7/7.

**Reviewer, 16 Dec 11:41Z:** the integration test closed the previous condition.

### 66.2 The merge tree — no conflicts

- Tree under test `d0925bd` = `git merge-tree --write-tree b6ecf79 c42973c`, byte for byte; **0 conflicts**.
- `c42973c` shares **0 files** with #592, #593, #591, R6-1 and the other open work (checked file by file).
- Saved as local ref `refs/preserve/int-c42973c-592-593` = `43e5961` (parents `b6ecf79`, `c42973c`), with a verified
  bundle. Never pushed; it is evidence, not a branch to merge. `package-lock.json` unchanged.

### 66.3 Migration naming policy — **[Proposal — not approved]**

The reviewer, 17 Dec 16:14Z: documented as a proposal until a decision approves it. Nothing below is a rule yet.


- **Proposed rule:** every folder `<service>/prisma/migrations/<name>/` matches `^[A-Za-z0-9_]+$` and contains `migration.sql`.
  Shape used by every current folder: `YYYYMMDDHHMMSS_snake_case_description`.
- **Why:** `c42973c`'s start script refuses to start a service whose migration folder name breaks the rule, so one bad
  name would stop every instance of that service at boot. The reviewer kept that refusal and asked that a bad name
  never reach production as a surprise.
- **Where it is checked:** when the migration is written; in review of every PR that adds one; before every deploy, on
  the exact commit to be deployed; in CI once GitHub Actions runs again (no workflow change now).
- **Evidence:** a read-only check script — combined tree 65 names, 0 refused; `c42973c` 62 names, 0 refused; a negative
  control with 2 bad names caught both (exit 1).
- A folder without `migration.sql` also makes the start refuse (found by precheck v3's run 1, §66.4).
- Also proposed: an applied migration is never renamed.

### 66.4 The pre-deploy precheck: v2's problem, v3 – v3.2.1

All precheck versions — v1, v2 and the v3 family (v3, v3.1, v3.2, v3.2.1) — are designed for **read-only execution**.
Every query in them is SELECT only, with one exception: v3.2.1's Part B starts with a read-only `DO` guard, which reads
the catalog and raises an error to stop, and writes nothing. Any precheck run on a production database needs the
**owner's explicit approval**, is run **only by the owner**, and must run inside a `READ ONLY` transaction. v1 and v2
are kept as they were.

- **v1** listed the rows that change what the fixed script does. **v2** (16 Dec 11:20Z) classified each row per
  database; its own run 1 mislabelled NULL-name rows (kept), fixed in run 2.
- **Reviewer, 11:41Z — v2 not accepted as a deploy-decision tool:** it called every rolled-back name «will re-run»,
  but the script only re-applies names that are folders in the version being deployed. No per-database verdict is
  final without the target version.
- **v3** (16 Dec 11:44Z) is a generator: for one service at one target commit it writes that commit's folder names
  into a SELECT-only query, then gives one verdict per database (`REFUSES_START` / `WILL_RERUN_ROLLED_BACK` /
  `WILL_APPLY_NEW_ONLY` / `NO_CHANGE_ON_START`) and one class per row. It refuses unsafe or empty folders.
- **v3 evidence (scratch databases):** on a database holding a rolled-back name that is not in the target, v2 said 2
  would re-run, v3 said 1; the start script then applied exactly what v3 predicted. A failed row for a name outside the
  target: v3 `REFUSES_START`, and the script refused with the same name. Runs inside a read-only transaction. The real
  payment target (`d0925bd`) on databases migrated in §66.1: `NO_CHANGE_ON_START`.
- **v3.1** (17 Dec 16:20Z, after the reviewer asked on 16:14Z whether any of v3's classes can mislead): four edge
  cases on scratch databases showed v3 could. It counted rows, not migrations (one name rolled back twice read as 2
  re-runs); a database holding an applied migration the target does not have (an older or diverged image) still read
  `NO_CHANGE_ON_START`; any row with a missing (NULL) migration name — Prisma's table forbids it — makes Prisma's own status
  check fail, so the start is refused, while v3 called such a row «no effect»; a database with no migrations table gave an SQL error, not a verdict. v3.1
  counts names, adds the verdict `DB_HAS_MIGRATIONS_TARGET_LACKS` (the start script still starts; the verdict stops
  for a person), marks every NULL-name row `REFUSES_START`, and first reports whether the migrations table exists (its reading of a missing table was wrong; corrected in v3.2).
  Re-run on the same cases and on v3's earlier ones, each verdict matched what the start script did. v3 is kept.
- **v3.2** (17 Dec, after the reviewer's 16:29Z «Changes Required» on case E7 only). **Why:** v3.1 assumed that a
  database with no migrations table had never been migrated, and its queries failed there. A missing table does not
  prove a database is empty: tables and data can sit in the same schema, in another schema, or the table itself in
  another schema.
- **Part A and Part B.** Part A runs first, never reads the migrations table, and so runs on any database. Its verdict
  is one of two. `NO_MIGRATIONS_TABLE` is a mandatory STOP, never a safe-to-run verdict and never read as «the
  database is empty». `MIGRATIONS_TABLE_PRESENT` allows Part B, which is the v3.1 queries and runs only then. Part A
  never outputs a verdict like «database empty»; its counts are facts for a person.
- **The limits of `reltuples`.** Part A's «tables not known to be empty» uses PostgreSQL's planner estimate
  (`reltuples <> 0`). It is a hint, not proof either way: `-1` means never analysed, and even `0` does not prove a table
  is empty. The person counts rows exactly before deciding.
- **Before a baseline — the owner's decision only.** On `NO_MIGRATIONS_TABLE` a person checks by hand: target tables
  already present, data in other schemas (never ignored), exact row counts. The owner then decides: the database is
  confirmed empty; or the existing objects are matched to the target and recorded as applied
  (`prisma migrate resolve --applied`); or the database is not this service's.
- **Results, PostgreSQL 16, scratch databases (cases E7a – E7h).** Every database without the table gave
  `NO_MIGRATIONS_TABLE`: empty (a); an unrelated table with rows (b); target tables already present with rows (c,
  listed); data only in another schema (d); the migrations table only in another schema (e); the payment target with
  `payments` present (g). Databases with the table gave `MIGRATIONS_TABLE_PRESENT` (f, h), and Part B matched v3.1.
  What the start script did on the same databases: it refused a non-empty schema without the table (Prisma P3005)
  and changed nothing (b, c); it applied every migration on an empty one (a), and also where the data or the table
  sat in another schema (d, e) — which is why the verdict must stay STOP. Part A also ran inside a READ ONLY
  transaction (exit 0). The first run is kept; it used `reltuples > 0`, which misread a never-analysed table holding
  rows, and was replaced by `<> 0` in the second run.
- **Kept and unchanged:** v3 and v3.1 and their runs (history); the start script (`migrate.cjs` at `c42973c`) — no
  new defect in it is claimed. The 681 unit and 82 real-PostgreSQL tests were not rerun (no application code changed).
- **v3.2.1 — Part A and Part B never in one file** (reviewer's note, 17 Dec 16:50Z). v3.2's generator wrote both
  parts into one file by default, so the order rested on the person reading it. v3.2.1 writes Part A only by default,
  writes Part B only when asked for it, and refuses to write both. Step 1: run Part A. Step 2: only on
  `MIGRATIONS_TABLE_PRESENT`, generate and run Part B. Part B also stops by itself: its first statement fails with
  «STOP: NO_MIGRATIONS_TABLE» on a schema without the table, so it never gives a verdict there. Checked on
  PostgreSQL 16 scratch databases: Part A unchanged; Part B stopped on the three databases without the table; on four
  databases with it, the output was the same as v3.2's; it ran inside a READ ONLY transaction. v3.2 is kept.
- **Status:** reviewer, 17 Dec 16:41Z: **engineering review accepted with documentation conditions**; 17 Dec 16:50Z:
  **final documentation consistency review completed**, its one note closed by v3.2.1 (locally). Not run on any
  production database. This is not approval to push, merge or deploy; each is a separate owner approval.

### 66.5 F-MIGRATE-ROLLEDBACK — **open production finding**

- Found 16 Dec (R6 round 4). Severity: Medium as rated by Claude in the R6 review; the reviewer has not set one.
  Mechanism: private.
- Fix built locally in three commits, each reviewed by GPT: `8b499ca` → `af276c9` → `c42973c`.
- **Reviewer, 16 Dec 11:41Z: A1 — ENGINEERING REVIEW ACCEPTED.** No rebuild, no rerun of passing tests, no change to
  the three commits.
- **Release Readiness: PENDING OWNER CONDITIONS** (§66.9). Not pushed, no PR, not merged, not deployed.

### 66.6 R6-1: the `created_xid` design — **[Accepted in design with conditions]**

R6 is an **open Mainnet gate** (the R6 finding's mechanism: private).

- **Accepted by the reviewer:** a new outbox column `created_xid` replaces the earlier `xmin` reading (a worker's update
  changes `xmin`); the column is added in two separate `ALTER TABLE` statements so existing rows stay NULL; Prisma maps
  it as `Unsupported("xid8")` so the application cannot write it; the recovery read goes to the primary only; missing
  or unresolved evidence is `UNKNOWN`, never `COMMITTED` or `ROLLED_BACK`.
- **Local implementation** `aba02ea` → `b1c9e0a`, based on `main`; Prisma's own generated SQL for it is the unsafe
  single statement, so the hand-written migration must never be regenerated.
- **Not approved:** implementation, merge, deployment, Mainnet. Order (reviewer, 16 Dec 08:31Z): F-MIGRATE-ROLLEDBACK
  first; it is a blocker for R6-1.

### 66.7 The R6 trigger guard and F-GUARD-1 — **[Design and local tests only, not approved]**

| Decision | Reviewer, 16 Dec 11:41Z |
|---|---|
| D-T1 — the guard in its own migration (000002) | agree |
| D-T2 — guard INSERT and UPDATE | agree |
| D-T3 — a read-only post-deploy check + a fail-closed startup guard + a written repair procedure | agree |
| D-T4 — the trigger, with tests that it cannot be switched off | accepted, with the owner's database privileges documented |
| D-T5 — the same PR as R6-1 | agree |

- **F-GUARD-1** (found in the design, severity not set; nothing deployed): a migration record does not by itself prove
  the guard exists. D-T3 is the answer to it.
- **Before Mainnet (reviewer):** settle the application's database role and its privileges. Open owner decision;
  details private.

### 66.8 Recovery tests and the limits of what they prove

- R6: the connection cut before, during and after COMMIT — 102 runs, no lost data, no duplicates on retry, Prisma
  never reported success for an unsaved change. Later rounds (probes C – E, round 7 Y1 – Y7) local only.
- D8 Sentry delivery: **PASS** on 16 Dec 05:06Z in a separate Railway test project (since deleted by the owner);
  the email reached the owner. Production untouched.
- Recovery protection: 22 bundles / 47 heads restore-verified; approved by the reviewer, 16 Dec 11:03Z.
- **Not proven:** a server crash mid-COMMIT; a connection pooler (PgBouncer) in Railway; Railway PostgreSQL itself;
  any production database; the production recovery middleware (not built); Pi's behaviour on a repeated `/approve` or
  `/complete` (unresolved).

### 66.9 Conditions before Railway, production and Mainnet

Release of A1 (F-MIGRATE-ROLLEDBACK) — each an owner step or an owner approval:
1. precheck v3.2.1 — engineering accepted with documentation conditions (17 Dec 16:41Z), documentation review completed (17 Dec 16:50Z) (§66.4);
2. Railway PostgreSQL + PgBouncer test in a separate environment;
3. the precheck on the 16 service databases, run by the owner inside a `READ ONLY` transaction, the verdict recorded per database;
4. `/health` confirmed per service; Railway watch paths settled;
5. a plan that stops the old `main` image from running during the rollout;
6. the owner's approval to push and open the PR; merge and deploy each a separate approval.

Order recommended by the reviewer: A1 → PSI #592 → D8 #593 → R6-1 with the trigger guard. **Mainnet stays closed**
until the real recovery tests and the Pi repeated-operations question are closed.

### 66.10 Open decisions and who owns them

| Item | Owner of the decision | State |
|---|---|---|
| A1 push + PR, then merge, then deploy | owner | waits on §66.9 |
| Railway + PgBouncer test environment | owner | not started |
| precheck v3.2.1 on the 16 production service databases | owner (approves and runs it) | not run |
| second backup of the bundles outside the project folder | owner | open |
| application database role (D-T4 / before Mainnet) | owner | open |
| R6-1 + trigger PR | reviewer, then owner | design accepted with conditions; implementation not approved |
| P1_APPROVED_UNKNOWN_FLAGS_ALERT_GAP — blocks Mainnet readiness | reviewer design, owner priority | open |
| D6 — the production connection path | owner (the hostname) | open |
| Prisma COMMIT finding | owner (on the reviewer's recommendation, 15 Dec) | open; risk accepted with conditions: no deferred constraints on payment tables, a COMMIT connection-loss test before Mainnet, no Prisma upgrade |
| F-R7-2, Low (Claude's rating) | separate PR | open |
| KB #326, and this section (KB #327) | reviewer, then owner | both Draft; merge not approved |

### 66.11 Decisions completed

| Item | Decided by | Outcome |
|---|---|---|
| precheck v3.2.1 — engineering review | reviewer | accepted with documentation conditions (17 Dec 16:41Z) |
| precheck v3.2.1 — documentation review | reviewer | completed (17 Dec 16:50Z) |
| KB documentation package — Draft PR | reviewer, then owner | approved for Draft PR (17 Dec 16:58Z); push and Draft PR approved by the owner (17 Dec 17:03Z) — KB #327; the reviewer's corrections pushed on the owner's approval (17 Dec 17:44Z); merge not approved |

Running the precheck on production databases stays open and is the owner's (§66.9 item 3, §66.10).

**Not changed by Claude:** no Railway, Vercel, npm or GitHub setting; no production database read or written; no
push to `main`; no production change. This section is published in the Draft PR #327 (tec-knowledge-base), pushed
on the owner's approval; its merge and any deployment are not approved.

## 67. 18 Dec, after §66 — four payment PRs merged and deployed: #594, #592, #593, #591; Mainnet readiness still open

> Truth State: **[Current State]** for the merges and the production deployments below. Each deployment was
> read from the owner's own Railway screenshots; Claude has no Railway access. Verification: **[Runtime Observed]**
> for start-up (deploy state and start-up log lines); no payment was made to test them.
> **None of the test results below is CI.** GitHub Actions does not start for this account; every test run named
> here ran on the build machine, against local PostgreSQL. Each PR's evidence is kept apart below and is not added up
> into one result.
> **Deployed is not Mainnet-ready.** The open items in §67.6 stay open.
>
> §66 is kept as written: it records 14 – 17 Dec, when nothing was merged. Where §66 says Draft, local or not
> deployed, §67 records what changed on 18 Dec.

### 67.1 Order and dependencies

Merged in this order, one PR at a time, each with a merge commit, each on the owner's own word after the
reviewer's approval. Each branch was kept.

| # | PR | Depends on | Head merged | `main` after | Merged (UTC) |
|---|---|---|---|---|---|
| 1 | #594 F-MIGRATE-ROLLEDBACK — the migration record decides what runs | — | `c42973c` | `fa748be` → `176728e` | 18 Dec 14:20 |
| 2 | #592 Payment State Integrity (PSI) | #594 merged first (order set by the reviewer, §66.9) | `737ca34` | → `d8018e7` | 18 Dec 14:48 |
| 3 | #593 D8 unknown-flags alert + Migration C | #592 (it was stacked on #592; its base was moved to `main` on the owner's word before the merge) | `1c9e7f8` | → `b5c16d0` | 18 Dec 15:14 |
| 4 | #591 payment owner checks | #592 and #593 (`main` merged into its branch locally with `git merge`; no rebase, no force push) | `d0f16fb` | → `afe0006` | 18 Dec 15:54 |

In each case the tree that reached `main` is the tree that was tested locally before the merge.

### 67.2 #594 — the migration rollback guard (F-MIGRATE-ROLLEDBACK)

- **What it is:** the fix for the open production finding F-MIGRATE-ROLLEDBACK (§66.5; Medium as rated by Claude,
  no rating from the reviewer; mechanism private). The start script `scripts/migrate.cjs` (17 identical copies) reads the migration record to
  decide what runs and refuses to start on a failed or unreadable record.
- **Before the merge:** the owner ran one read-only check on each of the 16 production service databases from each
  database's own console (owner's decision, 18 Dec). Result: **16/16**, with two named known differences, KD-2 and KD-3,
  accepted by the reviewer (details private); accepting them covers those two differences only — it does not verify
  the analytics schema or close the gate. For the analytics service, which starts against a separate Supabase
  project, the owner read its migration record (2 rows, both finished, none rolled back), so its start path was
  checked; its schema was not. Labels: `RAILWAY_SCOPE_VERIFIED` (16/16, with KD-2 / KD-3),
  `SUPABASE_ANALYTICS_NOT_VERIFIED`, `OVERALL_GATE_STATUS = INCOMPLETE`.
- **Deployment:** after the merge, every Railway production service was Online (owner's screenshot, 18 Dec 14:38 UTC).
- **Local evidence (§66.1, §66.2):** kept as recorded there; not rerun.

### 67.3 #592 — Payment State Integrity

- **What it is:** payment writes go through one state layer: a completion claim with a lease
  (`completion_lease_until`, `TIMESTAMPTZ(3)`), fenced finalise, the outbox event in the same transaction.
  Two migrations.
- **Local evidence before the merge, on `main` = `176728e`:** no file shared with #594; `git merge-tree` clean; the
  merged start script applied the 2 PSI migrations on a database in `main`'s state (PostgreSQL 16 and 18.7, exit 0);
  `tsc` 0; payment unit tests 681 passed. Lease tests on databases in UTC, Africa/Cairo and America/Los_Angeles,
  direct and through a local PgBouncer (transaction mode), each passing; the `TIMESTAMP` mutant caught.
- **Deployment:** payment-service deploy `0c979e94` **ACTIVE**; the 2 PSI migrations applied; «schema up to date»;
  the service running; it connects directly to its database on Railway's private network, with no pooler (owner's
  screenshots, 18 Dec 14:50 UTC).

### 67.4 #593 — D8 unknown-flags alert and Migration C

- **What it is:** a durable alert, sent through Sentry, when Pi answers with unknown flags 5 times in a row
  for one payment (design §66, D8; threshold N = 5, the owner's decision). Migration C adds its columns, additively.
- **Local evidence before the merge, on `main` = `d8018e7`:** fast-forward of the reviewed head; `git merge-tree`
  clean; on PostgreSQL 18.7 the start script applied Migration C, then nothing on a second start; `tsc` 0; Jest
  **797/797** against real PostgreSQL. Sentry delivery was tested earlier in a separate Railway test project (§66.8).
- **Deployment:** payment-service deploy `de6ddba8` **ACTIVE**; Migration C applied; «schema up to date»; the
  service running (owner's screenshots, 18 Dec 15:16 UTC).

### 67.5 #591 — payment owner checks

- **What it is:** status, cancel, fail and complete act only for the payment's owner; another user's payment
  answers `404`, the same as a payment that does not exist, with no call to Pi and no change to the payment; the
  attempt is recorded in the audit log. A failed read from Pi is never turned into a local cancel or write.
  No migration.
- **Local evidence, on `main` = `b5c16d0`:** `main` merged into the branch with `git merge` (`c5151d0`), conflicts
  resolved in 3 files; one change after review (`d0f16fb`, an unreachable audit line removed, a test added).
  At `d0f16fb`: `tsc`, build and lint 0 errors; Jest **56/56 suites, 960/960 tests** against PostgreSQL 18.7, run
  locally; 8 mutations, each caught. `payment-state.ts` unchanged by #591; the claim and lease review stays with
  #592 and #593.
- **Reviewer, 18 Dec:** APPROVED at `d0f16fb` against `b5c16d0`, with reservations: local, not CI; no new Railway
  check in that round.
- **Deployment:** payment-service deploy `c33b950b` **ACTIVE**, «Deployment successful» (owner's screenshots,
  18 Dec 15:56 UTC). Start-up log: 8 migrations found, «Database schema is up to date» (none applied); Sentry
  initialised; the service running on port 5003; the Outbox Worker started; the payment reconciliation cron and the
  alert delivery cron scheduled; the Redis idempotency store, rate-limit store and publisher connected.

### 67.6 Still open — Mainnet is not ready

Each row points to where the item is recorded and who decides it. None of them is done.

| Item | Recorded in | Decided by | State on 18 Dec |
|---|---|---|---|
| R6 — the ambiguous COMMIT gate; R6-1 + its trigger PR | §66.6 – §66.8, §66.10 | reviewer, then owner | open; Mainnet gate; implementation not approved |
| Prisma COMMIT finding | §66.10 | owner, on the reviewer's recommendation | open; risk accepted with the conditions in §66.10 |
| P1_APPROVED_UNKNOWN_FLAGS_ALERT_GAP | §66.10 | reviewer (design), owner (priority) | open; blocks Mainnet readiness |
| D6 — the production connection path | §66.10 | owner (the hostname) | open; the 18 Dec start-up logs show a direct connection on Railway's private network, not yet reviewed as closing D6 |
| Supabase analytics — its schema | §67.2 | owner runs, reviewer reviews | not verified (`SUPABASE_ANALYTICS_NOT_VERIFIED`) |
| precheck v3.2.1 on the 16 production service databases | §66.4, §66.10 | owner (approves and runs it) | not run |
| Railway PostgreSQL + PgBouncer test | §66.8, §66.10 | owner | not started |
| application database role (not the owner role) | §66.7, §66.10 | owner | open |
| Pi's behaviour on a repeated `/approve` or `/complete` | §66.8 | owner (asks Pi) | open |
| the 10 January 2027 deadline | §67.7 | owner | open; due before 10 Jan 2027 |
| accepting the fail-closed behaviour after 10 Jan 2027, and its risk to service continuity | §67.7 | owner | open |
| later clean-ups: an empty copy of one service's tables on a shared database server; two empty old tables on another | this row | owner, each with a backup first | not started |

### 67.7 The 10 January 2027 deadline

A temporary production setting in the payment service ends at the close of **10 January 2027 (UTC)**, which is
02:00 on 11 January in Cairo. Its name, its values and the step-by-step procedure are in the owner's private notes,
not in this public repository.

**Who does what**

| Role | Does |
|---|---|
| owner | sets the review date; merges and deploys the two app PRs; changes the setting in Railway (the only person with access); decides whether to accept the behaviour after the date |
| Claude | prepares and checks the PRs; reads the owner's screenshots; records the result; has no Railway access |
| reviewer | reviews the evidence of each step; the reviewer's approval does not replace the owner's |

**Order** (each step its own approval by the owner):
1. Tec-App #336 (`Yasira82/Tec-App`) and tec-template-base #68 (`Yasira82/tec-template-base`), both Draft on 18 Dec:
   reviewed, merged and deployed.
2. Check: one Testnet payment (test π) from each updated app is recorded by the payment service as verified.
3. The owner switches the setting to its permanent value, and the payment service is redeployed.
4. Check: the deployment is ACTIVE, its start-up log shows no error, and one Testnet payment (test π) goes through;
   the reviewer reviews the result. Neither Testnet check shows that Mainnet is ready; any Mainnet payment is a
   separate decision of the owner.

**If it is not done in time** (the service fails closed):
- From the end of 10 Jan (UTC) the running payment service applies the permanent value by itself on every request.
  Apps not yet updated are affected (details private).
- A new start with the old value is refused at boot. A new deployment then fails its health check and Railway keeps
  the previous one running; a restart of the running service would leave it down (expected from the code, not tested).
- **Recovery:** the owner switches the setting to its permanent value, and the service starts again. A later date is a
  new written exception (at most 30 days ahead), the owner's decision after the reviewer's review, never an automatic
  recovery step.
- Whether the owner accepts this fail-closed behaviour and its risk to service continuity is an open owner decision
  (§67.6).

**What is proven, and by what** (18 Dec; nothing here is CI)

| Kind | What it covers | What it does not prove |
|---|---|---|
| **Code + tests (local)** | The exception holds up to 2027-01-10T23:59:59.999Z and the permanent value applies from 2027-01-11T00:00:00.000Z, on each request and at start-up; a start with the permanent value always passes; the same result with the machine set to UTC, Africa/Cairo, America/Los_Angeles and Pacific/Kiritimati (the code compares instants, not local times). Existing unit tests: the setting's tests 19/19 in each of those four, and the payment tests 11/11, with Pi and the database mocked. | How Railway behaves; whether Railway's clock is right |
| **Inferred — not tested** | A new deployment that fails at start-up leaves the previous one running; a restart with the temporary value stays down; the production host's clock is correct | That any of these was tested |
| **Production only** | The deployment's state, its start-up log, and the check after the change | Anything a local test can show |
| **Owner** | The Testnet payment check in step 2 (test π; it says nothing about Mainnet); accepting the risk to service continuity; changing the setting and redeploying; a separate recovery rehearsal in a Railway test environment, if wanted | None of these is implied by this review or by the reviewer's approval |

**Not changed by Claude:** no Railway, Vercel, npm or GitHub setting; no production database read or written.
Merges were made on the owner's word; the deployments started from Railway's own GitHub link and were checked by the
owner. This section is in Draft PR #327; its merge is not approved.
