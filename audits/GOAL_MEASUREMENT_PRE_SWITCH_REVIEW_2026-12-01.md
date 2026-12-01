# Goal measurement — final pre-switch review for `LIFE_MEASURES_DUAL_WRITE` (1 Dec 2026)

> **Truth state:** [Current State] for §1–§2, [Planned State] for §3–§5 · **Governance:** [Draft] ·
> **Verification:** [Runtime Verified] for §1–§2, by the owner (screenshots); [Code Verified] for §3, on `main`
> of tec-core-backend at `4d791c5c`.

**What this is, and is not.** It is the **readiness** review the owner's reviewer asked for: GO or NO-GO on whether
production is in a state where opening the switch *could* be decided. **It is not the decision to open it.** Opening
`LIFE_MEASURES_DUAL_WRITE` is a separate approval, after this review. Nothing here changes production.

**Where the evidence comes from.** Every production result below was produced by the **owner**, from their own Railway
account, and sent into session 69 as screenshots. Neither Claude nor the reviewer has Railway access. Claude wrote the
commands and read the screenshots.

## 1. Evidence (session 69 §17)

| # | Condition | Result | Source |
|---|---|---|---|
| E1 | One replica | **1 Replica** (the Deployments header); the console ran on replica `a18da636…` | Deployments tab; console |
| E2 | The deployed code is #562 | `RAILWAY_GIT_COMMIT_SHA = 4d791c5c…`; «Merge pull request #562»; `doubleBits` ×4 in `dist/modules/life/goal-compare.js` | console; Deployments tab |
| E3 | The deployment is healthy | **ACTIVE**, «Deployment successful»; `GET /health` → **200** | Deployments tab; console |
| E4 | One start, no restart | `Nest application successfully started` and `tec-life-service listening` once, at 08:28, by PID 72 | Deploy Logs `7d321b5f` |
| E5 | No error | `@level:error` → **«No logs found for this filter»**; the text search `error` → none | Deploy Logs, filter applied |
| E6 | The schema is current | `14 migrations found` → `[migrate] schema up to date.` | Deploy Logs, search `migrat` |
| E7 | The deletion guard is serving | `deletion ledger replayed` after the start | Deploy Logs |
| E8 | The switches are closed | `LIFE_MEASURES_DUAL_WRITE`, `LIFE_MEASURES_BACKFILL` and `LIFE_MEASURES_ENABLED` are all unset; the Variables tab lists 11 variables, none of them `LIFE_MEASURES_*` | console; Variables tab |
| E9 | Nothing has run | `compare_rows 0`, `measurements 0`, `goals_migrated 0`, `backfill_audits 0`, `compare_audits 0`, `goals 8` | console, a `READ ONLY` transaction |
| E10 | No pending change in Railway | A staged **CPU limit of 7 vCPU** (never applied) was found and **discarded** by the owner, with no deploy | the «Apply 1 change» dialog |

**Known, not an error:** `life.consent.ungated_rows=2`, a `LOG` line from backend batch 1. It has nothing to do with
measurements.

## 2. The resource baseline (Metrics, last week)

| Metric | Usual | Peaks |
|---|---|---|
| CPU | about 0 vCPU (below 0.05 by eye) all week | none visible |
| Memory | about 100 MB | 200–450 MB, each on a deploy marker |
| Public network | 0 | up to about 1 MB, each on a deploy marker |

**An inference, not shown by the graph:** the peaks fall on the deploy markers. A plausible reason is that `Sum` adds
the old and the new container while a deploy overlaps them. Memory returns to about 100 MB after each one.

**There is no CPU limit**, the state the owner kept by discarding E10. Watching CPU and memory against this baseline
is part of §4.

## 3. What opening the switch changes — read from the code on `main` (`4d791c5c`)

Opening the switch is a variable change. **Railway redeploys the service to apply it.**

| Area | With the switch open |
|---|---|
| A π step / a hand-set total | Both logs, in one transaction, under the person key and the goal lock. **On a goal still NULL** (not migrated), the answer is **503**, and nothing is written (W3) |
| Setting or changing a π target | **On a NULL goal: 503** (W3); on PI and NONE goals, the target paths with their audit row |
| A new goal | Born `PI` or `NONE` (W6) |
| Title, status, description, area alone | Unchanged |
| The daily comparison | Its hourly check starts; the first run is about 60 s after the start |

**The consequence the owner must know before deciding.** Every one of the **8** production goals is NULL today (E9),
because the reconciliation has not run. So, **from the moment the switch opens until the reconciliation's apply:**
- **π taps and π target changes on all 8 goals answer 503.** Two of them have π targets and a log (#557 §7). Both
  screens show the 503 as an error (the redesign: «save failed»; the current design: «Service Unavailable»).
- **The first comparison writes today's row with `mismatches = 8`**, one for each NULL goal, and a
  `life.goal.compare.mismatch` audit row. That is the comparison working as designed, not a fault. The W10 gate
  window only starts the day after the reconciliation's apply.

**Therefore the switch and the reconciliation belong close together in time.** Two orders are possible; each is the
owner's decision:
- **(a)** Open the switch, then run the reconciliation right away. The 503 window is the time between the two.
- **(b)** Before the switch, open `LIFE_MEASURES_BACKFILL` alone and run a **dry run** only. It writes nothing, and it
  shows what the reconciliation will do (8 goals, 2 rows on 30 Nov). Then the switch, then the apply. The 503 window
  is the same, but the apply is reviewed ahead of time.

## 4. After opening — what to check (read-only), if it is approved

1. Deployments: the new deployment is **ACTIVE**, and the Deploy Logs show one start and `@level:error` → none.
2. Console: `echo "[${LIFE_MEASURES_DUAL_WRITE}]"` → `[true]`; `/health` → 200.
3. After about 1 minute, the comparison's row for today exists with `mismatches = 8` (§3). That proves the
   comparison runs.
4. Metrics: CPU and memory stay near the §2 baseline.
5. Then, without waiting, the reconciliation's own approval, as §3 sets out.

## 5. Rollback

- **What to do:** delete `LIFE_MEASURES_DUAL_WRITE` (or set it to anything but `true`). Railway redeploys, and π writes
  behave as before B-1 (F-B1's person lock stays; it is unconditional). The hourly comparison does not start.
- **What it costs:** nothing to undo. Rows the dual-write wrote are consistent pairs and stay. Taps written after the
  rollback land in the old log only, and the next reconciliation copies them (F4's test proves that path). The
  `life_goal_compare_days` rows stay as a record (counts only).
- **What it is not:** an undo of the reconciliation. That is the backfill's own `{"undo": true, "confirm": true}`,
  before Backend B, and its own approval.

## 6. Proposed readiness verdict

| Criterion | Met |
|---|---|
| One replica (E1) | yes |
| The right code deployed and healthy (E2, E3) | yes |
| A clean start: one start, no ERROR, the schema current (E4–E6) | yes |
| The deletion guard serving (E7) | yes |
| Switches closed, nothing run (E8, E9) | yes |
| No unapplied change pending (E10) | yes, after the discard |
| A resource baseline recorded (§2) | yes |
| The consequence of opening, the post-switch check and the rollback written (§3–§5) | yes |

**Proposed: GO for readiness.** The environment is in a state where opening the switch can be decided.

**Not proposed here:**
- opening the switch;
- the order (a) or (b);
- the reconciliation.

Each is its own approval, by the owner, after the reviewer's decision on this document.
