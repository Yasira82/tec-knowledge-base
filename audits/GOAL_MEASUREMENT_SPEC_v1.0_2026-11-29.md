# TEC Life — Goal Measurement Specification v1.1 (Draft, 2026-11-30)

> Truth State: **[Planned State]** — nothing in this file is built.
> **v1.1 (2026-11-30):** corrected against the code after the engineering review
> (`audits/GOAL_MEASUREMENT_SPEC_REVIEW_2026-11-30.md`, KB #256) and the owner's decisions D1–D6 (§16b). Every
> v1.1 change is listed in §18. The file keeps its v1.0 name so every link to it stays valid. **Still a Draft;
> still approves no code.**
>
> Governance State: **[Draft]** — the owner approved writing this specification (2026-11-29) and the direction
> in §1, then reviewed it twice the same day: the first review's additions are in §4–§6, §11, §3.1, the answers
> to the seven questions in §16; the second review (on `d212928`, read in full) added the PostgreSQL atomicity
> test (§13), `display_readiness` defined (§17), and eight technical points (§3.1, §3.2, §4, §5, §6, §7, §11, §13);
> the third review (on `63c62e4`) closed four points — a pinned ISO 4217 source (§3.2), the reading-correction
> tests (§13), a step total below zero (§5), browser storage vs screen memory (§11) — plus an independent test of
> the report's decimal extraction (§6/§13) and no computation on the approximate fields (§7); the fourth review
> (on `548e87c`) asked where the ISO file is (§3.2 — it does not exist yet: it is part of the implementation)
> and for an exact expected result for every extraction vector (§13); the fifth review (on `135333a`) fixed the
> text format of those results, so the string comparison is reproducible (§13). The owner then chose §17's
> option 1 (`display_readiness`) and approved this document as a Draft at that version. **Approving this document is not approving its implementation**:
> every schema, migration, privacy and code step (§14) is its own PR with its own approval. No code, schema or
> API change is approved by this file; it is not a C-doc and has no number.
> Verification: **[Code Verified]** for every statement about what exists today (§2) — read on 2026-11-29 in
> tec-core-backend `main` (`e64ab24e`) and Tec-Life `main` (`1c843c8`), and **re-read on 2026-11-30** at
> tec-core-backend `main` `447138e` (`tec-life-service` schema, `life.service.ts`, `step-days.ts`,
> `checkin.sweeper.ts`) and Tec-Life `main`. Nothing in §3 onward is verified: it is the proposal.
> Context: `audits/LIFE_INTELLIGENCE_IMPLEMENTATION_PLAN_2026-11-28.md` (the order C0 → A1 → A2 → B1 → C1 …) ·
> `audits/TECO_DECISION_CORE_ASSESSMENT_2026-10-04.md` · C-47 §10 (E1–E3, the five evidence statuses) ·
> C-106 §5 (privacy) · `memory/sessions/session-69.md`.

## 1. Why, and what the owner decided (2026-11-29)

**Why.** Life is meant to be used for a whole life, not only for Pi. Today a goal can be anything (a title,
steps, an area, a date), but the only goal that can be **measured** — a number, a percentage, a pace — is one
with a target in π. «Lose 10 kg», «read 20 books», «save 5,000 EGP», «walk 3 times a week» can be written but
not measured.

**Direction approved by the owner** (in principle; the details below are a proposal):

1. **How a goal is measured is separate from what the goal is about.** `measurement_type` is independent of
   the goal's life area (`LifeArea`: HEALTH · WORK · FAMILY · FAITH · MONEY · LEARNING).
2. **A unit, a currency and π are three different things**, stored separately; an impossible combination is
   refused (no currency on a QUANTITY goal).
3. **Exact numbers.** Values move off `Float`, with a migration plan — no silent rounding, the API stays
   compatible, small/large/fractional values tested, currencies with different minor units handled.
4. **Pace needs a definition:** a start, the latest value and its date, the target, and a direction
   (some goals go up, some go down). Optional, and not shown when the data are too thin.
5. **No mixing:** kilograms, books and pounds are never added; no currency is converted; no misleading total
   across goals. Each goal has its own measure. Counting goals («3 of 5 done») is fine.

**Scope of the approval:** this document, its decisions and its open questions only. Not in B1 or C1, and it
does not hold them up. Separate approval for: merging this PR, every code or schema PR, the privacy rule (§11).

**Reuse (owner, 2026-11-29).** The owner asked that the measurement model be reusable by TEC's decision core
later (TECO — `[Future Vision]`, `audits/TECO_DECISION_CORE_ASSESSMENT_2026-10-04.md` §3.3, where «its
domain-agnostic core is where TEC's evidence rules get a reusable implementation»). Agreed: §12 makes the
contract self-contained and aligned with C-47 §10. **Goals and their measurements stay owned by
`tec-life-service`** (C-47: one owning service per entity); sharing is decided by an ADR when a real second
consumer exists. Phase 0 admits no new service.

## 2. What exists today (Code Verified, 2026-11-29)

| Fact | Where |
|---|---|
| `LifeGoal.target_amount Float?` — «optional π target»; `progress Float @default(0)` | `tec-life-service/prisma/schema.prisma` |
| `LifeGoalProgress` — append-only log: `delta Float`, `kind 'step' \| 'correction'`, `created_at`; the goal's `progress` is the sum of its log, written in the same transaction under `SELECT … FOR UPDATE` (fix after the 21 Nov audit: 8 concurrent taps kept 40π of 80) | schema · `life.service.ts` `logProgress` |
| **A goal reaching its target does NOT complete on its own** (corrected in v1.1 — F1): `addProgress` answers `reached`, and the status stays the person's to change («Reaching it is a fact, not a verdict»); `GOAL_COMPLETED` is recorded only when the person closes the goal | `life.service.ts` `addProgress` · `updateGoal` |
| **A π step is clamped** (F2): the new total is held within `[0, target_amount]`, and the log records what actually moved — a 5π step at 97 of 100 logs **3π** | `life.service.ts` `addProgress` |
| **A total can be set by hand** (F3): `updateGoal` accepts `progress`, and `moveProgress` logs the difference as a `step` (up) or a `correction` (down) — a third writer of the log | `life.service.ts` `updateGoal` · `moveProgress` |
| **Two more `Float` columns in Life** (F4): `life_journey_entries.baseline_value` · `followup_value` — a conversation's before/after measure (`measure_kind`, `measure_label`, `measure_period`), not a goal's | `schema.prisma` `LifeJourneyEntry` |
| A step day is the person's own day, accepted **only within ±1 day** of the server's UTC date (`parseStepDay`: «Only today can be answered»); `kept_day` follows the same rule | `step-days.ts` |
| Every Life write runs under the **per-person lock**, and a person whose deletion is open is refused (503) — backend batch 1 | `person-lock.ts` · `DeletionGuard` |
| The trajectory sums π across **all** goals; `projectable` only when ≥ 2 entries on ≥ 2 active days and a positive rate | `life.service.ts` (`projectable = entries.length >= 2 && activeDays >= 2 && piPerDay > 0`) |
| The budget cap is already exact: `LifeBudget.cap_pi Decimal(20,8)` | schema |
| TEC AI's consent door: with `GOALS` granted, each goal's `title, target_amount, progress, target_date` is served; `TRAJECTORY` serves the π pace | `life.service.ts` (outbound context) |
| Consent categories: GOALS · SKILLS · PREFERENCES · ACTIVITY · TRAJECTORY · INTENT · BUDGET · CHECKIN · JOURNEY · CONVERSATIONS; no row = denied | `LifeDataCategory` |
| Erasure deletes every Life table, and a test fails if a model is left out | `erasure-coverage.spec.ts` · `erasure-db.spec.ts` |
| Frontend: one amount parser for π (any script's digits, «٫», a comma refused, ≤ 8 decimals, ≤ 1,000,000,000) | Tec-Life `src/lib/life/amount.ts` |
| Frontend: the Observation Contract (C0) — `source_records`, `method`, `evidence_count` in independent days; its readiness field is now `display_readiness` (§17, done — Tec-Life #142) | Tec-Life `src/lib/life/observation.ts` |

**Every reader of goal values today** (F5 — the test matrix for §4's «one table» rule and for §11):

| Where | Readers |
|---|---|
| `tec-life-service` | `goalInsights` · `getTrajectory` · `getPersonalContext` (TEC AI's door, consumed by `tec-ai-service` `life-context.ts`) · `lastProgress` (C1-advanced, reads `life_goal_progress`) · `checkin.sweeper.ts` (reads `life_goal_progress`) · the erasure counts |
| Tec-Life | `friction.ts` (C1 and «progress stopped») · `today.ts` · `awareness.ts` · `focus.ts` · `goals-edit.ts` · `amount.ts` · `Overview.tsx` · `Goals.tsx` · `Home.tsx` · `GoalsView.tsx` · `TodayView.tsx` · the goal BFF routes (`goals`, `goals/[id]`) |

## 3. The model

A goal has **at most one measure**. A goal with no measure is a plan: steps and done/not done, as today.

| Field (on the goal) | Type | Meaning |
|---|---|---|
| `measurement_type` | enum `NONE` · `QUANTITY` · `MONEY` · `PI` | How progress is measured. Default `NONE` |
| `unit_code` | enum (closed list, §3.1) or null | QUANTITY only |
| `custom_unit` | text ≤ 24, or null | QUANTITY only, when the unit is not in the list; shown as typed, never translated |
| `currency_code` | ISO 4217 code (closed list, §3.2) or null | MONEY only |
| `target_value` | `Decimal(20,8)` or null | Required for QUANTITY · MONEY · PI |
| `start_value` | `Decimal(20,8)` or null | Required when the goal is measured by **readings** (§4); null for steps |
| `progress_mode` | enum `STEPS` · `READINGS` | How values arrive (§4). PI and MONEY: STEPS. QUANTITY: chosen by the person |

**Constraints, enforced in the database (CHECK), not only in the screen:**

| `measurement_type` | `unit_code` / `custom_unit` | `currency_code` | `target_value` | `start_value` |
|---|---|---|---|---|
| NONE | both null | null | null | null |
| QUANTITY | exactly one set | null | > 0 when STEPS; ≥ 0 and ≠ `start_value` when READINGS | required iff READINGS |
| MONEY | both null | set | > 0 | null |
| PI | both null | null | > 0 | null |

**Direction is derived, never stored:** STEPS always go up toward the target; READINGS go **down** when
`target_value < start_value` (90 → 80 kg) and **up** otherwise (60 → 75 kg). A separate `direction` field could
disagree with the two values; derived, it cannot. `target_value = start_value` is refused. A READINGS target may be **0** (20 cigarettes a day → 0).

**v1 limits, said plainly** (v1.1): MONEY is measured by **steps only** — a balance read as it stands («I have
3,200 EGP now») is not supported in v1. Negative values are out of v1 (§16.6).

**Changing a measured goal (owner, D6 — 30 Nov).** Once the goal has **its first entry**:

| Field | Rule |
|---|---|
| `measurement_type` · `unit_code` / `custom_unit` · `currency_code` · `progress_mode` · `start_value` | **Fixed** — a change is refused (422), because it would change the meaning of every entry already written |
| `target_value` | May change; every change writes Life's audit log (old and new value). **READINGS:** the new target keeps the **direction** (both below the start, or both above it) and is ≠ `start_value`. **STEPS:** > 0 |
| A target set below the current total | Allowed: the goal shows «reached»; **no entry is changed or removed** |
| A total set by hand (§2, F3) | **PI goals only**, as today; refused (422) for every other type |

Before the first entry, every field may still change, within §3's table.

### 3.1 Units (closed list, v1 proposal)

Each unit has a translated name in the 12 languages and a fixed number of decimals for input. **The decimals are an
input policy, not a scientific fact about the unit** (owner review): they say how finely Life accepts a value, not
how precisely anything can be measured. Changing one is a code change, and never rewrites stored values.

| Group | Units (decimals) |
|---|---|
| Weight | `KG` (1) · `G` (0) · `LB` (1) |
| Distance | `KM` (2) · `M` (0) · `STEP` (0) |
| Time | `HOUR` (2) · `MINUTE` (0) · `DAY` (0) |
| Count | `TIME` («مرة», 0) · `BOOK` (0) · `PAGE` (0) · `LESSON` (0) · `CUP` (0) |

Anything else is a `custom_unit` («ركعة», «زيارة», «سطر»), with 0 to 2 decimals (owner, §16.4). **A custom unit
is descriptive text bound to its goal, not a standard unit** (owner review): it is never compared or aggregated
with any other goal's unit — not even another custom unit with the same spelling — and it never turns into a
list unit on its own. The list grows by a code change, never by user input.

### 3.2 Currencies

ISO 4217 codes from a closed list. **v1 (owner, §16.3): EGP · USD · EUR · GBP · SAR · AED · KWD**; others are added
when there is a real need. **Input precision follows the currency's minor unit** (EGP · USD · EUR · GBP · SAR · AED
2 · KWD 3); storage is the same `Decimal(20,8)` for all.

**The source of the minor units is pinned** (owner review): a copy of **ISO 4217 List One** as published by the
standard's maintenance agency (SIX), committed as a data file with its **published date** recorded beside it.

**Where, and when** (fourth review): **this file does not exist yet — anywhere.** Like every other part of this
document it is `[Planned State]`. It is committed **with the implementation**, in `tec-core-backend`
(`tec-life-service`, next to the validation that uses it), in the first backend PR (§14 step 2), together with the
download URL and the published date it was taken from — not in this KB, which holds no code or data the services
read. That PR is not accepted without the file, its source URL and date, and the test below passing. An automated test checks every currency in the code's list — code and minor unit — against
that file. `Intl.NumberFormat` is **not** the reference: it is the runtime's own data, not a documented, versioned
copy of the standard, and a test that compares two lists from the same software proves nothing. Updating the file
is a deliberate PR that names the new published date. π is **not** a currency here: it is `PI`, its own type,
≤ 8 decimals, and the only one that may later be linked to TEC payment data.

## 4. The measurement log

Today `LifeGoalProgress` holds π deltas. Measured goals need two kinds of entry:

| `kind` | Meaning | Example | The goal's current value |
|---|---|---|---|
| `step` | An amount added | «read 1 book», «saved 200 EGP», «2π» | **sum** of steps (as today) |
| `reading` | The value now | «I weigh 84 kg today» | the **latest reading by `observed_on`** (ties: latest `recorded_at`) |
| `correction` | A fix to a step total (as today) | — | added to the sum; never counted as effort |
| `reading` with `supersedes_id` | A fix to an earlier **reading** (a typo: 840 for 84) | «that reading was wrong: 84» | the superseded reading is **left in the log, unchanged**, and no longer counts; the new reading takes its `observed_on` |

| Field | Type | Rule |
|---|---|---|
| `id`, `goal_id`, `user_id` | uuid | `user_id` from the verified session, never the body (P6) |
| `kind` | `step` · `reading` · `correction` | READINGS goals take `reading` only; STEPS goals `step` and `correction` |
| `value` | `Decimal(20,8)` | `step` > 0 · `reading` ≥ 0 · `correction` ≠ 0 |
| `observed_on` | date (the person's day), **or NULL for a migrated row only** | the day the value is about; default today. **Format and real-date check: `parseStepDay`'s** (`YYYY-MM-DD`, a date that exists). **Range (owner, D5):** from the goal's creation day **through the server's UTC date + 1, inclusive**. The upper bound allows a person whose local calendar is one day ahead of UTC (the same upper bound as a step day). Dates before the goal's creation (a reading before it contradicts the start) or after this upper bound are refused. `parseStepDay`'s «today only» limit is **not** reused. **NULL (owner, D4):** means «the day is unknown», and is allowed **only** on a row with `legacy_progress_id` — a PostgreSQL CHECK: `observed_on IS NOT NULL OR legacy_progress_id IS NOT NULL`. No separate «day source» field: a NULL cannot disagree with itself |
| `recorded_at` | timestamp | when it was written (server) |
| `source` | `manual` (v1 only) | C-47 §10: every record says where it came from; a later TEC-service source is §12 |
| `supersedes_id` | uuid or null | READINGS only: the reading this one corrects — of the same goal, not itself superseded, not itself a correction of a later one; unique (a reading is superseded at most once) |

**The current value is a projection of the log, never an independent column** — the 21 Nov rule: written in
the same transaction as the entry, under the row lock, or computed on read. A stored `current_value` that could
drift from its log is not allowed (P1). The log is append-only; only erasure removes it. **No entry is ever
edited** (owner review): a wrong step is fixed by a `correction`, a wrong reading by a new reading that
`supersedes` it — the history of what was written, and when, stays whole.

**Decided (owner, §16.1): a new table `life_goal_measurements`**, not a wider `LifeGoalProgress` — today's π log
has meanings of its own, and keeping the two apart keeps old behaviour from leaking into new.

**The transition (owner review)** — it must answer four questions, and the answers are part of the rollout:

| Question | Rule |
|---|---|
| How are the old π rows moved? | Copied once per user, in one transaction, each new row carrying `legacy_progress_id` = the old row's id (unique), so a copy can never run twice for the same row (§6.3) |
| How is double counting prevented during dual-write? | One write path writes **both** rows in the same transaction (old `LifeGoalProgress`, new `life_goal_measurements` with `legacy_progress_id`); the unique key refuses a second copy; no job or replay writes the new table on its own while dual-write is on. **Every writer of the old log is covered** (v1.1): `addProgress` **and** `updateGoal`'s hand-set total (`moveProgress`) |
| Under which lock? | **The per-person lock and `DeletionGuard`, as every Life write** (backend batch 1): the dual-write, a new measurement, and the per-user backfill all take the person key and `assertServing`; a backfill never touches a person whose deletion is open, and the deletion ledger replays `life_goal_measurements` |
| What is the source of truth meanwhile? | **The old table**, until the switch (§6.5). Every read — the screen, TEC AI, the trajectory, the coach — reads one table, never a mix; the new table is checked against it, not read from |
| How is it verified before the old table stops? | Per goal and per user: same number of rows, same sum to the 8th decimal, same latest entry; a nightly comparison for the whole dual-write release with **zero** mismatches; any mismatch stops the switch and is reported (§6.4) |

## 5. Progress, completion and pace

**Progress (percentage)** — only when it can be computed from known values (E1: no default that reads as a finding):

- STEPS: `current / target`.
- READINGS: `(start − current) / (start − target)` for a downward goal, `(current − start) / (target − start)` upward.
- No reading yet → no percentage, and the screen says «no reading yet» — never 0%.

**Outside 0–100 (owner review) — the percentage shown is always within 0–100, and the words say the rest:**

| The value | Shown |
|---|---|
| Between start and target | the percentage, e.g. «50%» |
| STEPS past the target (120 of 100 books) | «100%» and «reached — 20 books past your target» |
| READINGS past the target (78 kg, target 80, start 90) | «100%» and «past your target value by 2 kg» |
| READINGS on the far side of the start (92 kg, start 90, target 80) | **no percentage**; «2 kg further from your target than where you started» — never a negative percent |
| READINGS exactly at the start | «0%» — a reading exists and is at the start |
| STEPS total exactly 0 (only after corrections) | «0%» |
| **STEPS total below zero** | **No percentage**; «the recorded total is below zero — check the corrections». The UI does not decide this case on its own |

**Clamp or refuse, per type (owner, D1 — 30 Nov):**

| Type | Below zero | Past the target |
|---|---|---|
| **PI** | clamped to 0 — **exactly as today** | clamped to the target — **exactly as today**; the log records what moved |
| **MONEY · QUANTITY (STEPS)** | **refused** at write time, under the row lock, as the wallet's balance is (C-47 invariant 1, applied by the same logic) | **allowed** — «120 of 100 books» is true, and shown per the table above |

The «below zero» row above exists only for legacy data the §6 report flags as `negative` — it is listed there,
never shown as a percentage.

> **Known limitation, recorded (v1.1):** clamping π at the target can drop part of what the person entered — a 5π
> step at 97 of 100 is logged as 3π. This is today's behaviour, kept unchanged in v1.1; changing it is **out of
> scope** and needs its own decision.

**Completion (owner, D2 — 30 Nov; corrected in v1.1, F1).** **No type completes a goal on its own** — PI,
MONEY, QUANTITY by steps or by readings. Reaching the target is recorded and said («reached», as π does today;
for readings «you reached your target value on {date}»); closing the goal stays the person's decision (§16.5
for readings, now the rule for every type).

**Pace — per goal, in its own unit, optional, on the goal's page first** (the mirror later — owner, §16.7):

| Rule | Detail |
|---|---|
| Enough data | ≥ 2 entries on ≥ 2 different `observed_on` days (today's `projectable` rule, per goal). **Only entries with a known day count** — a migrated row with `observed_on = NULL` (D4) adds to the total, never to a pace or an active day |
| STEPS | rate = sum of steps in the window ÷ days in the window, «≈ 1.5 books a month» |
| READINGS | rate = (latest − earliest reading in the window) ÷ days between them, with the sign |
| Toward the target | the screen says whether the rate moves toward the target or away from it |
| **No ETA in v1** (owner review) | two readings on two days start a pace, but do not make a date reliable. v1 shows a **descriptive rate only** («≈ 0.5 kg a week, downward»), never «you will reach it on …». An ETA needs its own evaluation of how good the projection is, and its own approval |
| Window | the last 30 days by default (the mirror's periods: 7 · 30 · 90) |
| Not enough data | no pace and no ETA; the reason is said (as `Pace` does today) |

The existing trajectory read (π across goals) **sums PI goals only**; MONEY and QUANTITY goals never enter it. The
same holds for `goalInsights`, `lastProgress` and the Overview's «π tracked»: they read PI goals only, which is the
set with `target_amount > 0` as long as §7 keeps `target_amount = null` for every other type (a test pins it).

**«No step for N days» readers (v1.1, G3).** C1-advanced «progress stopped» (14 days) and the weekly check-in
(7 days) read the last step's date. In v1 they apply to **STEPS goals only** — «no reading for 14 days» is a
different statement and is not made. During dual-write they read the old table, like every reader (§4).

## 6. Exact numbers — migrating off `Float`

The columns affected: `life_goals.target_amount`, `life_goals.progress`, `life_goal_progress.delta`.

**The journey's before/after measure (owner, D3 — 30 Nov):** `life_journey_entries.baseline_value` and
`followup_value` are **`Float` too**. They enter the **read-only report** (step 1) so their state is known, and
**nothing else**: they are not part of the new measurement model, not backfilled, not migrated here. Moving them
needs its own decision and approval.

**Expand–contract, one PR per step, each with its own approval** (tec-core-backend's rule: a schema change is a
migration in the PR; `migrate.cjs` refuses a destructive step unless `MIGRATE_ALLOW_DESTRUCTIVE=<name>`; the
service must keep its `/health` healthcheck):

1. **Read-only report first** (a script, no write). `round(x, 8) = x` is **not** the only test (owner review). For
   **every** row the report keeps: the original value **exactly as the database returns it**, the proposed
   `Decimal(20,8)` value, the difference, and a status. **How the original is kept without losing precision**
   (owner review): the column is `double precision` (Prisma `Float`). The report reads its **8 raw bytes**
   (`float8send(x)`, as hex) and its shortest round-trip text (`x::text`); from the bytes it computes the double's
   **exact decimal value** (a binary double has a finite exact decimal expansion), and the difference = exact value
   − proposed value, as an exact decimal. It never goes through a cast to `numeric` or a JavaScript number, whose
   rounding would hide the very change being measured (the cast's digits depend on the Postgres version — checked
   on the deployed version before the report runs). The report runs **read-only**: one transaction per user,
   `SET TRANSACTION READ ONLY`, as this month's production checks were run (v1.1). **The extraction itself is tested on its own** (owner review,
   §13) before the report is trusted. Statuses: `exact` · `rounded`
   · `invalid` (NaN/±Infinity) · `negative` · `over_limit` · `log_mismatch` (a goal whose `progress` ≠ the sum of
   its log). **No rounding is accepted until the owner has reviewed the report and approved it**; a value that
   would change is listed, never rounded silently. The report is kept with the migration's record.
2. **Add** the new columns and table (nullable, additive — no data touched).
3. **Backfill**, only after the report's approval, in one transaction per user: `measurement_type = PI` where `target_amount > 0`, else `NONE`;
   `target_value = round(target_amount, 8)`; log rows copied as `step`/`correction` with **`observed_on = NULL`**
   (owner, D4): the person's day was never stored, so it is **unknown — never guessed** from `created_at` (the
   rule C2 settled for `kept_day`). The row counts in the total, never in a pace. Under the person lock (§4).
   Every value changed by rounding is written to Life's audit log with its old and new value.
4. **Verify:** per goal, `current` from the new log = the old `progress` rounded to 8 decimals; counts equal.
   Any mismatch stops the rollout.
5. **Dual-write** for one release (old and new), **switch reads** to the new columns, keep the API's old fields
   (§7).
6. **Contract** (drop the Float columns) only after a release with no mismatch — a destructive migration, its
   own approval, `MIGRATE_ALLOW_DESTRUCTIVE` for that deploy only.

## 7. API and backward compatibility

- **Existing fields stay** on a goal: `target_amount` and `progress` (numbers, as today) — filled **for PI goals
  only**; `null` for every other type. The current design and TEC AI therefore see a MONEY or QUANTITY goal as a
  goal without a π target: no wrong number reaches them.
- **How the old numbers stay compatible once storage is `Decimal`** (owner review): the old fields keep their type —
  a JSON number — converted from the exact decimal at the edge. That is **no worse than today** (today they *are*
  doubles), but a number may not hold all 8 decimals of a large value, so the old fields are documented as
  **compatibility fields, approximate, deprecated**: every reader that needs the exact value reads `measure`
  (strings). A test pins old-field = `Number(measure.target)` for PI goals. Removing the old fields is its own,
  later step, after every reader (the current design, TEC AI's door, the Hub) reads `measure` — never in v1.
- **The approximate fields are never computed with** (owner review): progress, completion, pace, the trajectory,
  the report and every check compute from the exact decimals (`measure`, or the database's `Decimal`), never from
  `target_amount` / `progress`. A test fails if a computation reads them. **Scope (v1.1, G5):** the rule binds
  `tec-life-service` **and** the frontend. The frontend readers in §2 compute from these fields for PI goals today;
  they move to `measure` in the frontend step (§14.5), and the frontend's test lands with that step, not before.
- **New field** `measure`: `{ type, unit_code, custom_unit, currency_code, target, start, current, mode }` with
  every value a **decimal string** (C-71 §3: an amount leaving a service is a string), and `current` null when
  nothing is logged yet.
- **Logging:** a new `POST /identity/life/goals/:id/measurements { kind, value, observed_on? }` (value a string).
  The existing `POST …/progress { delta }` keeps working for PI goals and is refused (422) for any other type.
- **Validation** server-side, and again in the Life BFF and the frontend parser: the type's decimals, the range
  (> 0 and ≤ 1,000,000,000, as today — **≥ 0 for a READINGS target and a reading**), the combination table (§3),
  the fixed fields (§3, D6), the day range (§4, D5).
- No payment contract is touched (ADR-009 unchanged); no tec-sdk change (Life's BFF calls the gateway directly).

## 8. Display (the redesign only)

- **Create/edit a goal:** «How will you measure it?» → None · A number (unit) · Money (currency) · π. For «a
  number»: «Does it go up by steps, or do you read it (like weight)?» and, for readings, «Where are you now?».
- **Log:** a step field («+ 1 book»), or a reading field («today: __ kg»), with an optional day — the person's own past days, within §4's range (D5); the screen offers no day after the person's today.
- **Numbers:** the screen's digits (`localDigits`), the one amount parser extended per type's decimals; unit
  names translated; a custom unit shown as typed, inside `<bdi>`; a currency shown by its code or local symbol
  per locale, never converted.
- **The current design** is not changed: it shows a non-PI goal as a goal without a π target (its title, steps,
  done). It is to be removed after the transition review; no measured feature is built there.

## 9. Rules for aggregates (owner, 2026-11-29)

1. Values of different units, currencies or π are **never added**, averaged or compared.
2. **No currency conversion**, anywhere — there is no rate TEC can stand behind.
3. Allowed across goals: counts («3 of 5 goals done», «2 goals measured by weight»), never a summed value.
4. «π tracked» in today's Overview counts PI goals only.
5. A goal's figures appear only on that goal (and its own pace); nothing else rolls them up.

## 10. Evidence rules (C-47 §10) applied

- **E1:** no reading → no percentage, no pace, no «0»; the wording is «no reading yet» / «not enough to show a pace».
- Every log entry says **when** (`observed_on`) and **where from** (`source`), and contains no derived figure —
  the pace and percentage are computed on read, never stored in an entry.
- For the mirror (C1/C2 later): each entry is a dated source record for the Observation Contract (C0) — the
  same records can feed «what goes with your step days» without a new data source.

## 11. Privacy (needs the owner's explicit decision)

Measurements can be **sensitive** (body weight, health). Today, granting `GOALS` to TEC AI serves each goal's
`target_amount` and `progress`. If measurements rode on the same consent, a person who once allowed «my goals»
would start sending their weight to TEC AI without being asked again.

**Proposal:**

| Rule | Detail |
|---|---|
| A new category `MEASUREMENTS` | Default **denied** (absence is a no — no rows are written); an enum migration (like `INTENT` and `BUDGET` before it). **Shipped not grantable first** (v1.1, G2 — the batch-1 rule for `WORDS_RETURN` / `DISCOVERIES`): Backend A adds the value with `PUT /consent` refusing `true` for it, so no row exists while an older build may read the table; Backend B lifts it, with every reader in place |
| What `GOALS` serves | Unchanged in meaning: title, π target and π progress, date. For a non-PI goal: its title, type and unit only — **no values** |
| What `MEASUREMENTS` adds | Each measured goal's target, start, current and pace, in its unit — only when granted |
| **Every reader, not only TEC AI** (owner review) | The rule is enforced where the values are **read**, in `tec-life-service`, for every path: TEC AI's door, Life's own coach, any conversation context or summary, the check-in, an export, and any future integration. Implementation starts with a list of every reader of goal data, each with a test |
| Revoking | Takes effect on the **next read of every reader** — not only on what is sent to an AI. Nothing keeps a copy of the values outside the log (no cache beyond the request) |
| **What was already read before revoking** (owner review) | **Storage vs memory** (owner review): **forbidden** is keeping values **beyond the request** — server or CDN caches, Next `revalidate`, HTTP caching (responses carry `Cache-Control: no-store`), and **persistent browser storage** (`localStorage`, `sessionStorage`, IndexedDB, the Cache API, a service worker). **Allowed** is the screen holding the values **in memory while it shows them** — that is how a screen works; on a revoke, the screen reads again and drops them. A test reads, revokes, reads again in the same session and expects no values; another asserts that no storage API is written with a value. **Context already sent:** a value already sent into a conversation (a TEC AI conversation kept on the server — C-02 row 22, tec-app #314 · tec-core-backend #411 — or Life's coach) cannot be reliably cut out of free text. So: the revoke stops every **future** read at once; the screen says plainly that conversations held before keep what was said in them, and offers to delete them (Life's existing deletion; the Hub's for its conversations). Whether the Hub keeps conversations today is checked during implementation, not assumed |
| Erasure | `life_goal_measurements` is added to erasure and to `erasure-coverage.spec.ts`; the deletion ledger covers it |
| Audit | A consent change and a purge write Life's audit log, as today (who, what — never the values) |

## 12. Reusable contract (TECO, later)

The measure and its entries are defined as a **self-contained value contract**, with no Life-only field inside
it: `{ type, unit_code | custom_unit | currency_code, target, start, mode }` and entries
`{ kind, value, observed_on, recorded_at, source }`, values as decimal strings. It uses C-47 §10's words: an
entry is an observation (when, where from), never a score. If TECO or another TEC app needs it, it is
extracted by an **ADR** that names the owning service; until then it lives in `tec-life-service` and nowhere else.

## 13. Tests the implementation must have (acceptance)

**Model and validation**
- Every row of §3's combination table: allowed ones accepted, others refused **by the database** (CHECK), not only by the API.
- `target = start` refused for READINGS; `step ≤ 0` refused.
- **The day of an entry (D5, corrected in v1.1 — owner review of #257)**, each its own test, for steps and readings:
  1. a day **before the goal's creation day** → refused;
  2. any real day **from the creation day up to the server's UTC date + 1**, both ends included → **accepted**
     (the upper bound tolerates a person a day ahead of UTC; it is not «any future day»);
  3. a day **after the server's UTC date + 1** → refused;
  4. a date that does not exist (`2026-02-30`) or another format → refused.
- Decimals per type, for the **closed v1 list**: PI 8 · EGP 2 · KWD 3 · KG 1 · BOOK 0 — one more decimal is
  refused, never rounded.
- The **precision engine itself** (a separate, generic test, not a test of the list): a 0-decimal currency (JPY) and
  a 3-decimal one (KWD) behave by their minor unit — so adding a currency later needs no new code path.
- Every currency in the list matches its code and minor unit in the pinned ISO 4217 List One file (§3.2); the
  test fails if the file is missing, or has no source URL and published date beside it.
- Large and small: 0.00000001π, 1,000,000,000 (accepted), 1,000,000,001 (refused); `"1e-8"` never produced or accepted as text.

**Log and projection**
- 8 concurrent steps → the sum of all 8 (the 21 Nov case), for MONEY and QUANTITY as for π.
- Readings out of order (`observed_on` earlier than the latest) → the current value is the latest by date.
- **Reading corrections** (owner review), each its own test:
  1. the superseded reading is **still in the log**, byte for byte;
  2. a reading **cannot be superseded twice** (the unique key refuses the second);
  3. a reading of **another goal** cannot be superseded (refused, nothing written);
  4. writing the new reading **changes no earlier row** — a snapshot of every row of the goal before and after
     differs only by the one new row;
  5. the superseded reading is **always** left out of the current value — when newer readings exist, when older
     ones exist, when the correcting reading is itself the latest, and when it is not.
- No endpoint edits or deletes an entry (only erasure).

**v1.1 additions**
- **The day (D4):** the range itself is tested under «Model and validation» above (D5). A row with
  `observed_on = NULL` and no `legacy_progress_id` → **refused by the database** (CHECK), not only by the API; a
  migrated row with `observed_on = NULL` counts in the total and in no pace.
- **Fixed fields (D6):** after the first entry, changing type, unit, custom unit, currency, mode or start → 422,
  nothing written; before it → accepted. A READINGS target that flips the direction or equals the start → refused;
  a STEPS target ≤ 0 → refused; a target change writes the audit log; a target below the current total → «reached»,
  every entry unchanged (snapshot before/after).
- **Clamp or refuse (D1):** π: a step past the target logs only what moved, a lowering below 0 stops at 0 (today's
  tests stay green); MONEY/QUANTITY: a step past the target is kept in full, a correction below 0 → refused.
- **Completion (D2):** reaching the target changes no goal's status, for every type.
- **Hand-set total:** PI accepted and dual-written; any other type → 422.
- **The lock (G1):** a backfill of a person whose deletion is recorded mid-run writes nothing for that person.
- **«No step for N days» (G3):** C1-advanced and the check-in never fire for a READINGS goal.
- **CHECKs are tested on the database** (v1.1): Prisma's schema cannot express a CHECK, and the CI that compares
  the migrations with the schema does not see one — the DB test is the only guard, and it exists from Backend A.

**Progress shown outside 0–100**
- A correction that would take a step total below 0 is refused; a legacy negative total (seeded) shows no
  percentage and the «below zero» sentence.
- 120 of 100 books → «100%» + «20 past»; 78 kg (90 → 80) → «100%» + «past by 2»; 92 kg → no percentage;
  90 kg (at the start) → «0%»; no reading → no percentage. Never a negative or > 100 percentage.
- Erasure removes every entry; the deletion ledger replays it.

**Progress, completion, pace**
- Downward reading goal 90 → 80: 85 → 50%; 92 → «moving away»; no reading → no percentage.
- No goal completes on its own, for any type (D2): reaching the target is said («reached»), the status unchanged.
- Pace: 1 entry → none; 2 entries on 1 day → none; moving away → said as «away from the target».
- **No ETA anywhere in v1**: no date is computed or shown for any goal type.
- The π trajectory ignores MONEY/QUANTITY goals.

**Migration**
- The report lists a value that rounding to 8 decimals would change; the backfill logs old/new.
- After backfill: per goal, new current = old progress (rounded); counts equal; a mismatch stops it.
- Old API fields unchanged for PI goals; `null` for others; the old `…/progress` refuses a non-PI goal (422).
- The report keeps the original text value, the proposed value, the difference and a status for every row.
- The copy runs twice → no second row (`legacy_progress_id` unique).
- **Atomicity — a mandatory integration test on a real PostgreSQL** (owner review; same principle as
  `erasure-db.spec.ts`; **not a mock, not SQLite**), run against the real schema and migrations:
  1. both writes succeed → exactly one row in `LifeGoalProgress` and one in `life_goal_measurements`, linked;
  2. **a failure injected after the first write and before the second** (both orders) → full rollback: **no row in
     either table**, and the goal's total unchanged;
  3. the same write retried after the failure → one row in each, never two;
  4. 8 concurrent writes on one goal → 8 rows in each table, the sums equal.
  The dual-write step (§6.5) does not ship without this test passing.
- During the transition every reader reads the old table only; the nightly comparison reports any mismatch.

**Privacy**
- `GOALS` granted, `MEASUREMENTS` not: TEC AI gets the title and unit of a weight goal, **no values**.
- `MEASUREMENTS` granted: values served; revoked: gone on the next read.
- The same two tests for **every** reader on the list (TEC AI, Life's coach, conversation context, summary,
  check-in, export) — a reader with no test is a failed build.
- Read → revoke → read again in the same session: no values on the second read, from any reader.
- Every response carrying values has `Cache-Control: no-store`; with spies on `localStorage`, `sessionStorage`,
  IndexedDB and the Cache API, showing a measured goal writes **no value** to any of them. Holding the values in
  the screen's memory while shown is allowed and not tested against.

**Old API fields**
- No computation reads `target_amount` / `progress` (a test fails if one does).
- For a PI goal, `target_amount` = `Number(measure.target)` and `progress` = `Number(measure.current ?? 0)`; for
  every other type both are `null`.

**The report**
- **The decimal extraction, tested on its own** (owner review), against vectors computed independently (Python's
  `decimal.Decimal(float)`, committed as a fixture). Every vector has its exact expected output (fourth review —
  checked with Python on 2026-11-29).

  **The text format, fixed** (fifth review — the comparison is by string, so the format is part of the result):

  | Column | Format |
  |---|---|
  | Raw bytes | the IEEE 754 double, **big-endian**, 16 uppercase hex digits. **The only place a sign of zero is kept** (`-0.0` is `8000000000000000`) |
  | Exact decimal value | **plain notation** (never an exponent), every digit of the double's exact value, no trailing zeros after the point, no point when there is no fraction; a zero is `0`, **never `-0`** |
  | Proposed | **always 8 decimals**: `0.10000000`, `1000000000.00000000`, `0.00000000`; a zero is `0.00000000`, **never `-0.00000000`** |
  | Difference | exact value − proposed, in the same plain notation as the exact value (`0` when equal) |
  | Status | one of `exact` · `rounded` · `invalid` · `negative` · `over_limit` · `log_mismatch` |

  **How the difference is computed — without losing digits:** by exact arithmetic — integers on the scaled
  value, or a decimal context of **at least 1,200 significant digits** (a double's exact value has at most 1,074
  fractional digits). **A default decimal context is wrong here**: Python's is 28 digits, and with it the
  differences for `0.1` and the smallest subnormal come out wrong (checked, 2026-11-29). The fixture records
  how it was generated.

  | Input | Raw bytes | Exact decimal value | Proposed | Difference | Status |
  |---|---|---|---|---|---|
  | `0.1` | `3FB999999999999A` | `0.1000000000000000055511151231257827021181583404541015625` | `0.10000000` | `0.0000000000000000055511151231257827021181583404541015625` | `rounded` — although it prints as 0.1 |
  | `0.5` | `3FE0000000000000` | `0.5` | `0.50000000` | `0` | `exact` |
  | `1000000000` | `41CDCD6500000000` | `1000000000` | `1000000000.00000000` | `0` | `exact` (the limit itself) |
  | `-0.0` | `8000000000000000` | `0` | `0.00000000` | `0` | `exact` — **not** `negative`: its value is zero; only the bytes show it was −0 |
  | smallest subnormal (`5e-324`) | `0000000000000001` | `0.` followed by **1,074** fractional digits (323 zeros, then `4940656458…`, ending `…3447265625`) — **the full string is in the fixture**, never abbreviated | `0.00000000` | the same string as the exact value | `rounded` — a non-zero value that becomes 0; listed for the owner, never dropped |
  | `NaN` | `7FF8000000000000` | — | — | — | `invalid` |
  | `+Infinity` | `7FF0000000000000` | — | — | — | `invalid` |
  | `−Infinity` | `FFF0000000000000` | — | — | — | `invalid` |

  The fixture holds every string **in full** (no `…`); the test compares the exact value and the difference **as
  strings, digit for digit**. The report is not run until it passes.
- A seeded double that is not exactly representable (0.1 + 0.2) → its raw bytes, its exact decimal, the proposed
  value and a non-zero difference, status `rounded`; a value that is exact → difference 0, status `exact`.

**Custom units**
- Two goals with the same custom unit text («كوباية») are never added or compared.

**Display**
- 12 languages, RTL/LTR, Arabic digits; a custom unit shown as typed; a currency never converted;
  no total across goals anywhere.

## 14. Order of work (each step its own PR and approval)

1. This document (review only) → the owner's answers to §16.
2. **Backend A** — additive schema + table + validation + new endpoint, behind no screen; `MEASUREMENTS` added **not
   grantable** (§11); the read-only report (§6.1, the journey's two columns included — D3).
3. **Backfill + verify** (§6.3–6.4) — after the owner reads the report.
4. **Backend B** — dual-write, reads switched, `MEASUREMENTS` made grantable with every reader in place, erasure.
5. **Frontend** — the redesign's create/log/progress/pace for the new types.
6. **Contract** — drop the Float columns, after a clean release.

B1, C1 and the rest of the approved order continue in parallel and do not wait for this.

## 15. Risks

| Risk | Mitigation |
|---|---|
| Silent rounding of existing π values | The report first; every changed value logged; mismatch stops the rollout |
| Weight or health values reaching TEC AI under an old consent | A separate, default-denied category |
| A projection that drifts from its log | No stored `current_value`; projection in the same transaction |
| A unit list that never fits | A custom unit, shown as typed |
| A «total» that adds kilograms to pounds | §9 — counts only; tested |
| The old design showing a wrong number for a new goal | It sees `target_amount: null` for non-PI goals |

## 16. The seven questions — the owner's answers (2026-11-29)

Recorded as the owner gave them in the review; they take effect with this document's approval, and each is
implemented only in its own approved step (§14).

1. **A new table `life_goal_measurements`**, with the old π rows migrated and no double write or count (§4).
2. **`MEASUREMENTS`: approved in principle** — separate, default denied, covering **every** reader, not only TEC AI (§11).
3. **Currencies v1: EGP · USD · EUR · GBP · SAR · AED · KWD**; more when there is a real need (§3.2).
4. **Custom units: 0 to 2 decimals**; may widen later on a real case; never turned into a standard unit (§3.1).
5. **No auto-completion** for readings: «you reached your target value», and completing stays the person's decision (§5).
   *Widened on 2026-11-30 by **D2** (§16b): no auto-completion for **any** type, not readings only. This line is
   kept as it was decided; D2 replaces its narrower scope.*
6. Negative values: **out of v1** (owner). Not supported in v1, and said so: a temperature below zero, a negative
   balance, a debt as a negative amount.
7. **Pace in the mirror: yes, later** — not in the first implementation. It starts on the goal's page, and reaches
   the mirror after the data and the projections are checked (§5).

## 16b. Decisions D1–D6 — the owner (2026-11-30)

Taken after the engineering review (`audits/GOAL_MEASUREMENT_SPEC_REVIEW_2026-11-30.md`), with four refinements
the owner accepted over the review's first recommendations (D3, D4, D5, D6). Like §16, each is implemented only
in its own approved step (§14).

| # | Decision | Where |
|---|---|---|
| D1 | PI keeps today's clamping (0 and the target); MONEY/QUANTITY steps may pass the target; a total below zero is refused for them | §5 |
| D2 | No type completes a goal on its own | §5 |
| D3 | The journey's `baseline_value` / `followup_value` enter the read-only report only; not migrated here | §6 |
| D4 | A migrated row's unknown day is `observed_on = NULL`, allowed only with `legacy_progress_id` (CHECK); no «day source» field | §4 · §6 |
| D5 | `parseStepDay`'s format and real-date check, **not** its «today only» limit; range = the goal's creation day → the server's UTC date + 1 | §4 |
| D6 | Type, unit, currency, mode and start fixed after the first entry; the target may change (audited; READINGS keep the direction and ≠ start; STEPS > 0); a target below the total → «reached», nothing rewritten; a hand-set total for PI only | §3 |

## 17. A finding outside this spec (recorded — **done**: option 1, `display_readiness`, Tec-Life #142)

C-47 §10 says a TEC record that states how much it knows uses the five statuses **and no synonyms**
(`verified` · `partial` · `stale` · `insufficient` · `unknown`). The Observation Contract merged on 28 Nov
(Tec-Life #135, C0) uses `insufficient` and **`preliminary`** — the latter is not one of the five.

**The owner's direction (review, 2026-11-29):** no sixth status in the Kernel, and no renaming for its own sake —
first check what `preliminary` actually means in C0.

**What C0 means by it (Code Verified, Tec-Life `src/lib/life/observation.ts` at `1c843c8`):**

| C0 | Defined as |
|---|---|
| `preliminary` for a Pattern | every group the method defines has **≥ 5 independent days** — enough to be **shown**, labelled «ملاحظة أولية», «never a stable pattern» |
| `preliminary` for Friction, Memory | always — «they describe the person's own records as they are» |
| `insufficient` | fewer days than that — never shown |

| C-47 §10 | Defined as |
|---|---|
| `partial` | «Observed, degraded» — counts toward a verdict, lowers coverage |
| `insufficient` | «Observation attempted, unreliable» — does not count |

**Reading:** C0's `insufficient` matches the Kernel's. C0's `preliminary` does **not** match `partial`: nothing in
it is degraded — it says the observation has reached the minimum to be shown with care. It answers a different
question (*may this be shown, and how firmly?*) from the Kernel's (*what is the quality of the evidence?*).
Mapping it to `partial` would therefore change its meaning, as the owner suspected.

**Decided (owner, 2026-11-29): option 1 — `display_readiness`.** The options are kept below as the record. The
decision changes no code: renaming C0's field is its own PR, with its own approval.

**Options that were considered:**
1. **Separate the two questions** — **recommended by the owner's review**: rename C0's field to what it is,
   `display_readiness`, and leave the evidence question to the Kernel's five statuses. The Kernel stays at five;
   C0 no longer borrows its field name. **Approving this document does not change C0**: the rename is its own PR,
   with its own approval, and updates C0's tests and every reference to `evidence_status`.
2. Record in C-47 §10 that an observation's *readiness to be shown* is outside the five statuses — a clarification,
   not a sixth status.
3. Map to `partial` — not recommended, for the reason above.

**If option 1 is chosen — `display_readiness`, defined (owner review):**

| Value | Meaning |
|---|---|
| `not_enough` | The display conditions the method defines are not met. **The observation is not shown.** |
| `preliminary` | The conditions for a first display are met. The observation is shown **with a clear caution** («ملاحظة أولية»), and **never described as a stable pattern**. |

Its limits, fixed:
- It decides **only whether, and how cautiously, an observation may be shown.**
- It is **not** the quality of the evidence and does **not** replace or stand beside the Kernel's five statuses.
- It **never enters scoring, ranking, a verdict, or any automated decision** (C-47 §10 E2/E3 read the evidence
  status, never this).
- Its conditions are per method (C0's `METHODS`), fixed in code, never passed in.

**The evidence status of the source records is not assumed** (owner review). A record having a date and a source
does not make its content `verified`. Each source record's status follows C-47 §10's definitions for its source:
what was never recorded is `unknown`; a value the person declared about themselves is a declaration, and which of
the five statuses a self-declared record carries is **decided with the Evidence Engine vocabulary**
(`audits/EVIDENCE_ENGINE_TARGET_SPEC_v1.0_2026-10-04.md`), not granted automatically here. Until it is decided,
no Life observation uses a source record's status to rank or judge anything.

## 18. What changed in v1.1 (2026-11-30)

Source: the engineering review (KB #256) and §16b. **Documentation only** — no code, schema, migration or
dual-write is approved by this version.

| Ref | Change |
|---|---|
| F1 | §2 · §5: π does not complete a goal on its own (the spec said it did) |
| F2 | §2 · §5: π is clamped at 0 and at the target; D1 sets the rule per type; the limitation recorded |
| F3 | §2 · §3 · §4: the hand-set total is a writer of the log; dual-write covers it; PI only |
| F4 | §2 · §6: the journey's two `Float` columns named; D3 |
| F5 | §2: every reader of goal values listed |
| G1 | §4 · §6 · §13: the per-person lock and `DeletionGuard` for every new write and the backfill |
| G2 | §11 · §14: `MEASUREMENTS` shipped not grantable first |
| G3 | §5 · §13: «no step for N days» readers limited to STEPS goals |
| G4 | §2 · §17: `display_readiness` is done |
| G5 | §7: the «no computation on the approximate fields» rule binds the frontend too, from §14.5 |
| Review §5 | §3: MONEY is steps-only, a READINGS target may be 0; §6: the report read-only; §5: PI-only readers pinned; §13: CHECKs tested on the database |
| D1–D6 | §16b, and in the sections it names |
| #257 review (2) | §4: D5's range in one wording — the creation day through the server's UTC date + 1, inclusive; §8: «≤ today» replaced by §4's range |
| #257 review | §13: D5's day tests made exact (UTC date + 1 accepted, after it refused) — «a reading in the future refused» removed; §16.5: marked as widened by D2 |
