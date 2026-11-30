# Goal Measurement Spec v1.0 — engineering review, phase 1 (2026-11-30)

> Truth State: **[Current State]** for every statement about the code; the recommendations are proposals.
> Governance State: **[Draft]** — a review for the owner. It changes nothing: not the spec, not the code. Each
> correction to the spec, and every implementation step, is its own PR with its own approval (spec §14).
> Verification: **[Code Verified]** — read on 2026-11-30 at tec-core-backend `main` 447138e (`tec-life-service`
> schema and `life.service.ts`, `checkin.sweeper.ts`, `step-days.ts`, `distribution.ts`) and Tec-Life `main`.
> Subject: `audits/GOAL_MEASUREMENT_SPEC_v1.0_2026-11-29.md` (Draft, approved as a Draft on 29 Nov).

## 1. Verdict

**The direction and the architecture are sound and stay:**
- one measure per goal;
- type, unit, currency and π kept apart;
- no sums, no conversion across goals;
- `Decimal(20,8)`;
- an append-only log whose current value is a projection;
- corrections and superseding readings, never edits;
- the report before any rounding;
- expand–contract, dual-write with the old table as the truth;
- a separate, default-denied `MEASUREMENTS` consent.

**But the spec was verified on 29 Nov, and its picture of today's code is wrong in three places that change the
design**, and it predates three things built since (backend batch 1, C1-advanced, C2). Before any database change,
**six points must be decided** (§3, marked **D**), and the spec corrected where it states the code wrongly (§2).
Nothing here asks to reopen a decision the owner made in §16.

## 2. Where the spec is wrong about the code today (must be corrected in the spec)

| # | The spec says | The code says (447138e) | Why it matters |
|---|---|---|---|
| F1 | §2, §5: «A goal reaching its target **completes on its own** (`progress === target_amount`)»; «PI and MONEY complete on reaching the target, **as π does today**» | `addProgress` returns `reached`, and **never changes the status**: «Reaching it is a fact, not a verdict; the goal stays the owner's to close» (`life.service.ts` ~553). `GOAL_COMPLETED` is recorded only when the person closes the goal (`updateGoal`) | §5's completion rule for PI and MONEY rests on behaviour that does not exist. Today **no type auto-completes** — which is also what §16.5 decided for readings |
| F2 | §5: a step total below zero is **refused** at write time | `addProgress` **clamps**: `next < 0 → 0`, and `next > target → target`; the log stores what actually moved (a request for 5π at 97/100 logs 3π) | Two different contracts. Clamping at the target also means «120 of 100» (§5's table) **cannot happen for π today** |
| F3 | §4, §6: the log has `step` and `correction`; a correction is «a fix to a step total» | `updateGoal` accepts **`progress` set by hand** (`dto.progress`) and logs the difference as a `step` (if up) or a `correction` (if down) through `moveProgress` | A third writer of the log that the spec does not name. The dual-write (§4) must cover it, and the new API must say whether a hand-set total exists for non-PI goals |
| F4 | §6: the columns to migrate off `Float` are `target_amount`, `progress`, `delta` | Two more `Float` columns in Life: `life_journey_entries.baseline_value` and `followup_value` — the conversation's before/after measure (`LifeMeasureKind`, `measure_label`, `measure_period`) | A second «measure» concept already exists in Life, with its own label and period. The spec neither includes nor excludes it |
| F5 | §11: the readers to cover are «TEC AI's door, Life's coach, conversation context, summary, check-in, export» (to be listed during implementation) | The readers of goal values **in `tec-life-service` today**: `goalInsights`, `getTrajectory`, `getPersonalContext` (TEC AI's door, consumed by `tec-ai-service` `life-context.ts`), `lastProgress` (C1-advanced, reads `life_goal_progress`), `checkin.sweeper.ts` (reads `life_goal_progress`), and the erasure counts. **In Tec-Life**: `friction.ts` (C1 and «progress stopped»), `today.ts`, `awareness.ts`, `focus.ts`, `Overview.tsx`, `Goals.tsx`, `Home.tsx`, `GoalsView.tsx`, `TodayView.tsx`, `goals-edit.ts`, `amount.ts`, and the two goal BFF routes | The list exists now and is longer than the spec's. It is the test matrix for §11 and for «every reader reads one table» (§4) |

## 3. Decisions needed before the first schema PR (D)

**D1 — Clamp or refuse, per type (from F2).**

Today π clamps at 0 and at the target. The spec refuses below zero and shows «past the target». Three options:
- (a) keep π exactly as today, and let MONEY/QUANTITY steps go past the target (no clamp) and refuse below zero;
- (b) one rule for all types;
- (c) clamp everywhere.

**Recommendation: (a).** It changes nothing for existing π goals, and «20 books past your target» is a true
statement for books. The cost is that one log has two write rules, so a test per type must pin each one.

**D2 — Completion (from F1).**

Correct §5 to the code: **no type completes on its own**. A STEPS goal that reaches its target says «reached»
(as π does today), and closing it stays the person's decision. Also state what §5 leaves unsaid: **QUANTITY
with STEPS** («read 20 books») follows the same rule.

**D3 — The journey's before/after measure (from F4).**

**Recommendation: out of this spec, said explicitly.** It belongs to a conversation, not a goal; it has no target
and no log. Its two `Float` columns get their own report and migration later, with their own approval. Record it
in §6 as «known, excluded» so it is not forgotten.

**D4 — The day of a migrated π row (§6.3 vs C2's rule).**

The spec copies old rows with `observed_on` = the UTC date of `created_at`, «recorded as an approximation». C2
(approved 30 Nov) settled the same question the other way: a day that was never stored is **unknown, never
guessed** (older summaries carry `kept_day = null`, and the comparison leaves out the days they could touch).
A guessed day then feeds pace (§5: «≥ 2 entries on ≥ 2 `observed_on` days»).

**Recommendation:** `observed_on` nullable for migrated rows only, plus `day_source`
(`person` · `unknown`). Pace and any day-based reading use `person` days only; a legacy row still counts in the
sum (the total is not day-based).

**D5 — `observed_on` against today (§4: «≤ today»).**

Whose today? The step days of backend batch 1 already answered this: the person's own calendar day, accepted by
the server **within ±1 day** of its UTC date (`step-days.ts` `parseStepDay`; `kept_day` uses the same rule).

**Recommendation:** reuse `parseStepDay`'s rule, not a new one.

**D6 — Changing a measured goal after entries exist.**

The spec says nothing about `PATCH` on `measurement_type`, `unit_code` / `custom_unit`, `currency_code`,
`progress_mode`, `start_value` or `target_value` once the log has entries. Changing the unit of a goal with 30
readings in kg would silently relabel them.

**Recommendation:**
- type, unit, currency, mode and start are **immutable once the first entry exists**;
- the target may change (it does today for π), and the change writes the audit log;
- the hand-set total (F3) stays for PI only and is refused (422) for every other type.

## 4. Gaps from work built after the spec (must be added to the spec)

| # | Built since | What the spec must add |
|---|---|---|
| G1 | **Backend batch 1** — the per-person lock and `DeletionGuard` (a person whose deletion is open is refused, 503; the report key is taken SHARED by every deletion) | Every new write (measurement, dual-write) **and the per-user backfill** run under the person lock and `assertServing`, exactly as other Life writes do; a backfill never touches a person whose deletion is open; the deletion ledger replays `life_goal_measurements`. The atomicity test (§13) adds: a deletion recorded during a backfill of the same person |
| G2 | **The consent enum lesson** (batch 1: `WORDS_RETURN` / `DISCOVERIES` added as **not grantable** first, so no row with a new value exists while an older build may read the table; lifted in a later PR) | `MEASUREMENTS` ships the same way: enum + `NOT_YET_GRANTABLE` in Backend A, granting lifted only in Backend B with the readers in place |
| G3 | **C1-advanced «progress stopped»** (Tec-Life #150) and the check-in sweeper both read `life_goal_progress` directly (last step's date) | During dual-write they read the old table (the spec's rule); after the switch they move with everything else. **Their meaning for new types must be decided:** «no step for 14 days» fits STEPS goals; for READINGS it would mean «no reading for 14 days», which is a different statement. Recommendation: v1 limits both to STEPS goals, and says so |
| G4 | **C0 → `display_readiness`** (#142) and **C2** | The spec's §17 is now done (option 1 merged). Its text should say so and stop describing it as pending |
| G5 | The rule «no computation reads the approximate fields» (§7) | Scope it: it binds `tec-life-service` **and** the frontend. Today `friction.ts`, `today.ts`, `awareness.ts`, `focus.ts`, `Overview.tsx` compute from `target_amount`/`progress`. They keep doing so for PI goals until the frontend step (§14.5) moves them to `measure`; the test that forbids it lands with that step, not before |

## 5. Smaller points

1. **MONEY is STEPS only (§3).** A person tracking a savings **balance** («I have 3,200 EGP now») would want a
   reading. This is a v1 limit and should be stated as one (like negatives, §16.6), not left implied.
2. **`target_value` for READINGS can be 0** (smoking 20 → 0 a day). The §3 table allows it (≠ start), but
   `> 0 and ≤ 1,000,000,000` (§7 validation) would refuse it. The range rule must say «≥ 0 for READINGS targets».
3. **CHECK constraints in Prisma.** Prisma's schema cannot express them; they go in the migration's raw SQL, and
   `migrate.cjs`'s CI («the migrations build exactly the schema») does not see CHECKs. The DB test in §13 is
   therefore the only guard, and it must exist from Backend A.
4. **The report's extraction (§6.1)** reads `float8send` per row. With Life's current size this is cheap; the
   spec should still bound it (one transaction per user, read-only, `SET TRANSACTION READ ONLY`, as the
   production queries this month were run).
5. **The trajectory (§5)** sums PI goals only; it should also say that `lastProgress`, `goalInsights` and the
   Overview's «π tracked» count PI goals only (they read `target_amount > 0` today, which is the same set as long
   as non-PI goals keep `target_amount = null` — §7 guarantees it; a test should pin it).

## 6. What is sound and needs no change

- The model table and its CHECK combinations (§3); direction derived, never stored.
- Readings, `supersedes_id` and its five tests (§4, §13).
- The transition's four questions and their answers (§4), the old table as the only truth until the switch.
- The report's byte-exact extraction, its vectors and text format (§6.1, §13).
- §7's compatibility fields and `measure` as decimal strings (C-71 §3).
- §9's aggregate rules; §11's storage-vs-memory rule; §12's reusable contract kept inside `tec-life-service`.

## 7. Proposed next step

1. The owner decides **D1–D6** (one sitting; each has a recommendation).
2. One KB PR corrects the spec (F1–F5, G1–G5, §5's points). This is a documentation change only: v1.1, still a Draft.
3. Only then does **phase 2** (the data model) start, on the corrected spec.

Nothing in Backend A can be written correctly before D1, D4, D5 and D6 are decided, because each one changes a
column or a constraint.

## 8. Decided (owner, 2026-11-30)

D1 and D2 as recommended. D3–D6 were refined in discussion, and the refinements were accepted:
- **D3:** the journey's two columns enter the read-only report only.
- **D4:** `observed_on = NULL` alone means «unknown», allowed only with `legacy_progress_id` (CHECK). There is no `day_source` field.
- **D5:** `parseStepDay`'s format and real-date check are reused, but **not** its «today only» limit. This review's first recommendation would have refused every past reading. The range is the goal's creation day → the server's UTC date + 1.
- **D6:** a READINGS target keeps its direction; a target below the total shows «reached» with nothing rewritten.

Recorded in the spec as **v1.1** (§16b, changelog §18), still a Draft.
