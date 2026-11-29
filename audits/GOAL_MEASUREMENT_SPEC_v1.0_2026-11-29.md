# TEC Life — Goal Measurement Specification v1.0 (Draft, 2026-11-29)

> Truth State: **[Planned State]** — nothing in this file is built.
> Governance State: **[Draft]** — the owner approved writing this specification (2026-11-29) and the direction
> in §1; the model, the migration, the privacy rule and every open question in §16 still need the owner's
> decision. **No code, schema or API change is approved by this file**; it is not a C-doc and has no number.
> Verification: **[Code Verified]** for every statement about what exists today (§2) — read on 2026-11-29 in
> tec-core-backend `main` (`e64ab24e`: `tec-life-service` schema, `life.service.ts`, tests) and Tec-Life `main`
> (`1c843c8`). Nothing in §3 onward is verified: it is the proposal.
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
| A goal reaching its target completes on its own (`progress === target_amount`) | `life.service.ts` |
| The trajectory sums π across **all** goals; `projectable` only when ≥ 2 entries on ≥ 2 active days and a positive rate | `life.service.ts` (`projectable = entries.length >= 2 && activeDays >= 2 && piPerDay > 0`) |
| The budget cap is already exact: `LifeBudget.cap_pi Decimal(20,8)` | schema |
| TEC AI's consent door: with `GOALS` granted, each goal's `title, target_amount, progress, target_date` is served; `TRAJECTORY` serves the π pace | `life.service.ts` (outbound context) |
| Consent categories: GOALS · SKILLS · PREFERENCES · ACTIVITY · TRAJECTORY · INTENT · BUDGET · CHECKIN · JOURNEY · CONVERSATIONS; no row = denied | `LifeDataCategory` |
| Erasure deletes every Life table, and a test fails if a model is left out | `erasure-coverage.spec.ts` · `erasure-db.spec.ts` |
| Frontend: one amount parser for π (any script's digits, «٫», a comma refused, ≤ 8 decimals, ≤ 1,000,000,000) | Tec-Life `src/lib/life/amount.ts` |
| Frontend: the Observation Contract (C0) — `source_records`, `method`, `evidence_count` in independent days, `evidence_status: 'insufficient' \| 'preliminary'` | Tec-Life `src/lib/life/observation.ts` |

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
| QUANTITY | exactly one set | null | > 0 when STEPS; ≠ `start_value` when READINGS | required iff READINGS |
| MONEY | both null | set | > 0 | null |
| PI | both null | null | > 0 | null |

**Direction is derived, never stored:** STEPS always go up toward the target; READINGS go **down** when
`target_value < start_value` (90 → 80 kg) and **up** otherwise (60 → 75 kg). A separate `direction` field could
disagree with the two values; derived, it cannot. `target_value = start_value` is refused.

### 3.1 Units (closed list, v1 proposal)

Each unit has a translated name in the 12 languages and a fixed number of decimals for input:

| Group | Units (decimals) |
|---|---|
| Weight | `KG` (1) · `G` (0) · `LB` (1) |
| Distance | `KM` (2) · `M` (0) · `STEP` (0) |
| Time | `HOUR` (2) · `MINUTE` (0) · `DAY` (0) |
| Count | `TIME` («مرة», 0) · `BOOK` (0) · `PAGE` (0) · `LESSON` (0) · `CUP` (0) |

Anything else is a `custom_unit` («ركعة», «زيارة», «سطر») with 0 or up to 2 decimals (open question §16.4).
The list grows by a code change, never by user input.

### 3.2 Currencies

ISO 4217 codes from a closed list (v1: EGP · USD · EUR · SAR · AED · KWD · GBP · TRY · INR · IDR · VND · KRW · CNY ·
JPY — open question §16.3). **Input precision follows the currency's minor unit** (EGP/USD 2 · JPY/KRW/VND 0 ·
KWD 3); storage is the same `Decimal(20,8)` for all. π is **not** a currency here: it is `PI`, its own type,
≤ 8 decimals, and the only one that may later be linked to TEC payment data.

## 4. The measurement log

Today `LifeGoalProgress` holds π deltas. Measured goals need two kinds of entry:

| `kind` | Meaning | Example | The goal's current value |
|---|---|---|---|
| `step` | An amount added | «read 1 book», «saved 200 EGP», «2π» | **sum** of steps (as today) |
| `reading` | The value now | «I weigh 84 kg today» | the **latest reading by `observed_on`** (ties: latest `recorded_at`) |
| `correction` | A fix to a step total (as today) | — | added to the sum; never counted as effort |

| Field | Type | Rule |
|---|---|---|
| `id`, `goal_id`, `user_id` | uuid | `user_id` from the verified session, never the body (P6) |
| `kind` | `step` · `reading` · `correction` | READINGS goals take `reading` only; STEPS goals `step` and `correction` |
| `value` | `Decimal(20,8)` | `step` > 0 · `reading` ≥ 0 · `correction` ≠ 0 |
| `observed_on` | date (the person's day) | the day the value is about; ≤ today; default today |
| `recorded_at` | timestamp | when it was written (server) |
| `source` | `manual` (v1 only) | C-47 §10: every record says where it came from; a later TEC-service source is §12 |

**The current value is a projection of the log, never an independent column** — the 21 Nov rule: written in
the same transaction as the entry, under the row lock, or computed on read. A stored `current_value` that could
drift from its log is not allowed (P1). The log is append-only; only erasure removes it.

**Recommendation (open question §16.1):** a new table `life_goal_measurements`, with the π rows of
`LifeGoalProgress` copied into it during the migration (§6), rather than widening `LifeGoalProgress` in place.

## 5. Progress, completion and pace

**Progress (percentage)** — only when it can be computed from known values (E1: no default that reads as a finding):

- STEPS: `current / target`, shown 0–100 (a value past the target says «reached»).
- READINGS: `(start − current) / (start − target)` for a downward goal, `(current − start) / (target − start)`
  upward; below 0 is shown as «moving away from the target», never as a negative percent.
- No reading yet → no percentage, and the screen says «no reading yet» — never 0%.

**Completion.** PI and MONEY steps complete the goal on reaching the target, as π does today. **READINGS never
complete the goal on their own** (one reading of 80 kg is not a kept weight); the screen says «you reached your
target on {date}» and the person marks it done. (Open question §16.5.)

**Pace — per goal, in its own unit, optional:**

| Rule | Detail |
|---|---|
| Enough data | ≥ 2 entries on ≥ 2 different `observed_on` days (today's `projectable` rule, per goal) |
| STEPS | rate = sum of steps in the window ÷ days in the window, «≈ 1.5 books a month» |
| READINGS | rate = (latest − earliest reading in the window) ÷ days between them, with the sign |
| Toward the target | an ETA only when the rate moves **toward** the target; otherwise the screen says it is not moving toward it, and gives no date |
| Window | the last 30 days by default (the mirror's periods: 7 · 30 · 90) |
| Not enough data | no pace and no ETA; the reason is said (as `Pace` does today) |

The existing trajectory read (π across goals) **sums PI goals only**; MONEY and QUANTITY goals never enter it.

## 6. Exact numbers — migrating off `Float`

The columns affected: `life_goals.target_amount`, `life_goals.progress`, `life_goal_progress.delta`.

**Expand–contract, one PR per step, each with its own approval** (tec-core-backend's rule: a schema change is a
migration in the PR; `migrate.cjs` refuses a destructive step unless `MIGRATE_ALLOW_DESTRUCTIVE=<name>`; the
service must keep its `/health` healthcheck):

1. **Read-only report first** (a script, no write): rows, and for each Float value whether
   `round(x, 8) = x`; NaN/±Infinity; negative; above 1,000,000,000; goals whose `progress` ≠ the sum of their log.
   The owner sees the report before step 2. **A value that rounding would change is listed, not rounded silently.**
2. **Add** the new columns and table (nullable, additive — no data touched).
3. **Backfill** in one transaction per user: `measurement_type = PI` where `target_amount > 0`, else `NONE`;
   `target_value = round(target_amount, 8)`; log rows copied as `step`/`correction` with `observed_on` =
   the row's `created_at` date (UTC) — recorded as an approximation, since the person's day was never stored.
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
- **New field** `measure`: `{ type, unit_code, custom_unit, currency_code, target, start, current, mode }` with
  every value a **decimal string** (C-71 §3: an amount leaving a service is a string), and `current` null when
  nothing is logged yet.
- **Logging:** a new `POST /identity/life/goals/:id/measurements { kind, value, observed_on? }` (value a string).
  The existing `POST …/progress { delta }` keeps working for PI goals and is refused (422) for any other type.
- **Validation** server-side, and again in the Life BFF and the frontend parser: the type's decimals, the range
  (> 0 and ≤ 1,000,000,000, as today), the combination table (§3).
- No payment contract is touched (ADR-009 unchanged); no tec-sdk change (Life's BFF calls the gateway directly).

## 8. Display (the redesign only)

- **Create/edit a goal:** «How will you measure it?» → None · A number (unit) · Money (currency) · π. For «a
  number»: «Does it go up by steps, or do you read it (like weight)?» and, for readings, «Where are you now?».
- **Log:** a step field («+ 1 book»), or a reading field («today: __ kg»), with an optional day (≤ today).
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
| A new category `MEASUREMENTS` | Default **denied** (absence is a no — no rows are written); an enum migration (like `INTENT` and `BUDGET` before it) |
| What `GOALS` serves | Unchanged in meaning: title, π target and π progress, date. For a non-PI goal: its title, type and unit only — **no values** |
| What `MEASUREMENTS` adds | Each measured goal's target, start, current and pace, in its unit — only when granted |
| Life's own coach | Every reader of goal data inside Life is listed and checked during implementation; none reads measurement values without the same rule |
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
- `target = start` refused for READINGS; `step ≤ 0` refused; a reading in the future refused.
- Decimals per type: PI 8 · EGP 2 · JPY 0 · KWD 3 · KG 1 · BOOK 0 — one more decimal is refused, never rounded.
- Large and small: 0.00000001π, 1,000,000,000 (accepted), 1,000,000,001 (refused); `"1e-8"` never produced or accepted as text.

**Log and projection**
- 8 concurrent steps → the sum of all 8 (the 21 Nov case), for MONEY and QUANTITY as for π.
- Readings out of order (`observed_on` earlier than the latest) → the current value is the latest by date.
- Erasure removes every entry; the deletion ledger replays it.

**Progress, completion, pace**
- Downward reading goal 90 → 80: 85 → 50%; 92 → «moving away»; no reading → no percentage.
- PI and MONEY complete on reaching the target; a READINGS goal never completes on its own.
- Pace: 1 entry → none; 2 entries on 1 day → none; moving away → no ETA.
- The π trajectory ignores MONEY/QUANTITY goals.

**Migration**
- The report lists a value that rounding to 8 decimals would change; the backfill logs old/new.
- After backfill: per goal, new current = old progress (rounded); counts equal; a mismatch stops it.
- Old API fields unchanged for PI goals; `null` for others; the old `…/progress` refuses a non-PI goal (422).

**Privacy**
- `GOALS` granted, `MEASUREMENTS` not: TEC AI gets the title and unit of a weight goal, **no values**.
- `MEASUREMENTS` granted: values served; revoked: gone on the next read.

**Display**
- 12 languages, RTL/LTR, Arabic digits; a custom unit shown as typed; a currency never converted;
  no total across goals anywhere.

## 14. Order of work (each step its own PR and approval)

1. This document (review only) → the owner's answers to §16.
2. **Backend A** — additive schema + table + validation + new endpoint, behind no screen; the read-only report (§6.1).
3. **Backfill + verify** (§6.3–6.4) — after the owner reads the report.
4. **Backend B** — dual-write, reads switched, `MEASUREMENTS` consent (enum migration), erasure.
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

## 16. Open questions for the owner

1. A new `life_goal_measurements` table (recommended) or widen `LifeGoalProgress`?
2. The `MEASUREMENTS` consent category (§11) — approve as proposed?
3. Which currencies in v1 (§3.2)?
4. Custom units: decimals allowed (0 only, or up to 2)?
5. READINGS goals: never auto-complete (proposed), or complete on the first reading at the target?
6. Negative values (e.g. a temperature, a debt): out of v1 (proposed)?
7. Should a measured goal be able to show a pace in the mirror (C1 later), or only on the goal?

## 17. A finding outside this spec (recorded, not fixed)

C-47 §10 says a TEC record that states how much it knows uses the five statuses **and no synonyms**
(`verified` · `partial` · `stale` · `insufficient` · `unknown`). The Observation Contract merged on 28 Nov
(Tec-Life #135, C0) uses `insufficient` and **`preliminary`** — the latter is not one of the five. Options for
the owner: map «ملاحظة أولية» to `partial` in the contract (the label on screen unchanged), or record an
explicit exception in C-47 §10. No change is made until the owner decides.
