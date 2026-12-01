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

## 3b. Conditions for order (b) — the owner's reviewer, 1 Dec

Order (b) is approved **in principle only**, on four conditions. It is **NO-GO for production** until they are met
and the owner has chosen how the apply is invoked (B4).

**B1 — the dry run writes nothing.**
- **The code** (tec-core-backend `main`):
  - The dry run is the apply's own transaction. It throws `DryRun` at its end, so everything it wrote rolls back
    (`life.service.ts`, `if (!keep) throw new DryRun(out)`).
  - The audit rows `life.goal.backfill` and `…backfill.run` are written only when `keep` is true.
- **`LIFE_MEASURES_BACKFILL` opens two routes only:** the backfill itself, and the compare route. The compare route is
  a GET, and its comparison runs in `SET TRANSACTION READ ONLY`. No person-facing path depends on it.
- **The existing test** (`goal-backfill-db.spec.ts`, «a dry run … keeps nothing») checks goals, the old log and the
  measurements, byte for byte, plus zero audit rows for every user.
- **Every table — tec-core-backend #563, merged 1 Dec (`583f1d88`), test only.** `wholeDb()` snapshots every base
  table of the schema: its row count and an md5 of all its rows.
  - **The tables are checked by name.** They come from `information_schema`, and must equal `schemaTables()`,
    which reads each model's table from `schema.prisma` (19 today).
  - **The fingerprint is deterministic:**
    - one `REPEATABLE READ` transaction for every table;
    - `TimeZone`, `DateStyle`, `IntervalStyle` and `extra_float_digits` set with `SET LOCAL`;
    - each row's full text, ordered by that text `COLLATE "C"`.

    Both checks were added after the owner's reviewer read the PR.
  - **Identical after:** a clean dry run; a refused apply (`DELETION_OPEN`, `NOT_CLEAN`); a dry run on unclean data;
    an undo's dry run.
  - **The control:** a real apply changes exactly `life_goals`, `life_goal_measurements` and `life_audit_logs`.
  - **Breakages it catches:**
    - a dry run that keeps its writes;
    - a dry run that writes either audit row;
    - a table left out of the snapshot.
  - **Local runs:** 202/202, 3/3. GitHub Actions does not start for this account.
  - **B1: closed** on the test side, with #563 reviewed and merged. On production, the §1 read-only query must still
    show no change after the dry run itself.
- **Side effect stated:** the dry run takes the same locks as an apply (the person keys SHARED, the goals FOR UPDATE)
  for its duration — milliseconds for 8 goals. A π tap that arrives meanwhile waits; it does not fail.
- **On production, after the dry run:** the §1 read-only query again. `measurements`, `goals_migrated` and
  `backfill_audits` must all still be 0.

**B2 — the eight goals, and repeating.**
- **The dry run must answer exactly:**
  - `made_pi: 2`
  - `made_none: 6`
  - `rows_copied: 2`
  - `not_clean: []`, `left_null: []`, `listed: []`, `refused: []`, `skipped: []`
  - `apply_refused: null`

  These follow from #557 §7: 6 goals with a NULL target and no log; 2 with a positive target and a log of 2 rows.
- **Any other answer stops the plan for a new review** before any apply. The apply's answer must then equal the dry
  run's.
- **Repeating is safe:**
  - `legacy_progress_id` has a UNIQUE index, so a row can never be copied twice.
  - The backfill copies only rows with no copy.
  - The test «idempotent: a second apply copies nothing and changes nothing» passes.

**B3 — keeping the 503 window short.**
- **When the window opens.** Opening the switch redeploys the service. The last deploy took about a minute, from the
  deploy at 08:27 to `listening` at 08:28:24. During that minute the old container keeps serving the old behaviour.
  The 503s start only when the new container takes traffic, and end when the apply finishes.
- **How to keep it to seconds:**
  1. The apply command is ready and its syntax checked **before** the switch opens.
  2. The Deploy Logs are watched, and the apply is sent as soon as `tec-life-service listening` appears.
  3. The time chosen is a quiet one. The whole π log held 2 rows on 30 Nov; a read-only query of the last π step's
     time can confirm it on the day.

**B4 — the apply must reach the running process (K1).** `DeletionGuard` is in-process state. The apply must be
handled by **the one running process**, so a separate `node` script in the console is excluded: it would have a guard
of its own. Two ways remain, and the owner chooses:
- **(a) The admin endpoint, called from inside the service's container.** Evidence that the Railway console *is* that
  container:
  - its header shows replica `a18da636`, and `RAILWAY_REPLICA_ID` printed `a18da636-0c62-…`;
  - `fetch('http://localhost:$PORT/health')` from the console returned **200**. Only the server process listens on
    that port in that container, so it answered.

  The request needs `x-internal-key` (every route but `/health` and `/ready`; the value is in the container's own
  environment) and an **admin** JWT, the owner's own. The token must never pass through the chat.
- **(b) An admin button in Tec-Life behind its BFF.** It needs a new frontend PR. It reaches the service through the
  gateway, so it reaches the same process **only because there is one replica**.

**The owner's choice: (a)** — after the reviewer's recommendation of the least change to production. (a) holds
only on **one more condition: the same *process*, not only the same container.**
- **From the code** (tec-core-backend `main`):
  - nothing in `src/` uses `cluster`, `fork` or `worker_threads`;
  - the start command is `node scripts/migrate.cjs && node dist/main.js` — one server process.
- **The Deploy Logs:** every `[Nest]` line carries **PID 72**, the one process that started.
- **To check on the day, read-only, before the dry run.** List the container's node processes:
  ```bash
  for p in /proc/[0-9]*; do c=$(tr '\0' ' ' < "$p/cmdline" 2>/dev/null); case "$c" in *node*) echo "${p#/proc/} $c";; esac; done
  ```
  Exactly one line should read `node dist/main.js`, and its PID should be the one in the current deployment's
  `[Nest]` lines.

  `localhost:$PORT` can then only reach that process. No second server process exists to answer it. That process
  holds `DeletionGuard`.
- **Secrets:** `x-internal-key` is read from `$INTERNAL_SECRET` inside the container, never typed or printed. The
  owner's admin JWT is read with `read -rs`, so it is not echoed and stays out of the shell's history. Neither may
  appear in the chat, a log or a screenshot.

**Under either way, K1 rests on one replica, confirmed before each apply.** The backfill's answer carries `replica`
(`RAILWAY_REPLICA_ID`), and so does its audit row. That proves after the fact which process ran it, and it must
equal the console's replica.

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

## 7. The check before the dry run — on deployment `221cb90b` (1 Dec, 11:23–11:30)

Merging #563 (tests only) redeployed the service. Every earlier production result belonged to the deployment before
it, so the owner's reviewer asked for the check again, on the new deployment. It was run read-only by the **owner**,
and sent as screenshots of Deployments, the Deploy Logs and the console. Neither Claude nor the reviewer has Railway
access.

| Condition | Result |
|---|---|
| The active deployment | **ACTIVE**, «Deployment successful», «Merge pull request #563» |
| Its id | `221cb90b`, which equals `RAILWAY_DEPLOYMENT_ID` (`221cb90b-f616-433f-b4e2-f463dcca25da`) |
| The deployed commit | `RAILWAY_GIT_COMMIT_SHA = 583f1d883ec9450d60c84791cb763176c8d43f08` (#563's merge) |
| Replicas | **1 Replica**; the console's replica `7f6a6c1a…` |
| No staged change | no «Apply … change» bar |
| **One server process** | `/proc` lists **PID 72: `node dist/main.js`** and PID 14: `sh -c node scripts/migrate.cjs && node dist/main.js` (its wrapper). There is no other `dist/main.js` |
| **The same PID in the logs** | every `[Nest]` line of deployment `221cb90b` carries **72** |
| One start | `Nest application successfully started`, then `tec-life-service listening` at 11:23:21, once; then `deletion ledger replayed … — Life is ready` |
| Health | `GET /health` → **200** |
| The switches | `LIFE_MEASURES_DUAL_WRITE`, `LIFE_MEASURES_BACKFILL` and `LIFE_MEASURES_ENABLED` all unset |
| Nothing has run | `compare_rows 0`, `measurements 0`, `goals_migrated 0`, `backfill_audits 0`, `compare_audits 0`, `goals 8` |

**K1 / B4 on the day: met.** `localhost:$PORT` in this container reaches **PID 72**, the one process that holds
`DeletionGuard`.

**No error on this deployment (added 1 Dec, 11:47).** The owner ran `@level:error` on the Deploy Logs of deployment
`221cb90b` (header: `tec-life-service / 221cb90b`, Active, 2026-12-01 11:22). The answer: **«No logs found for this
filter»**. The filter was applied: the box shows the clear (×) button, and an unapplied filter leaves the log lines in
view. The window is the deployment's whole life up to 11:47, about 25 minutes from its start.

**Not evidence:** a screenshot of **Vercel** runtime logs was also sent. It is another platform and another project,
not `tec-life-service`.

**Readiness for B1–B4: all met.** The next step needs the owner's own approval: open `LIFE_MEASURES_BACKFILL` **alone**,
then run **a dry run only**. Its answer must be exactly §3b B2's: `made_pi: 2`, `made_none: 6`, `rows_copied: 2`, and
every list empty. Any other answer is a **STOP**, never a correction made on production.

## 8. The dry-run runbook — for review; not approved to run

This section is **written to be reviewed**. Running it needs the owner's approvals, each separate:
1. opening `LIFE_MEASURES_BACKFILL`;
2. running the dry run.

It **never** opens `LIFE_MEASURES_DUAL_WRITE` and **never** applies.

**Secrets.**
- `INTERNAL_SECRET` is read from the container's own environment by the script. It is never typed, printed or shown.
- The owner's admin JWT is read with `read -rs`: it is not echoed and stays out of the shell's history. The script
  prints only its length, to confirm the paste.
- **Neither may appear in the chat, a log, a screenshot, or this file.**

**The JWT.** It is the owner's own Hub access token. The route accepts it only if:
- it verifies under the service's `JWT_SECRET`;
- it carries `role: "admin"` (`requireAdmin`);
- it carries the owner's `pi_uid` and `pi_username` (`resolveUserId`, which names the actor in the answer).

It is short-lived, so it is copied right before step 3.

### Step 1 — open `LIFE_MEASURES_BACKFILL` alone (owner, Railway UI; needs its own approval)

Variables → New Variable → `LIFE_MEASURES_BACKFILL` = `true` → Deploy. The service **redeploys**, so every check
below runs on the **new** deployment.

### Step 2 — the check before (console, read-only)

Run §7's command again, then `@level:error` on the new deployment's Deploy Logs. **Expected:**
- `BACKFILL=[true]` and **`DUAL_WRITE=[]`**;
- one `node dist/main.js`, whose PID equals the new deployment's `[Nest]` PID;
- `health 200`;
- every count 0, and `goals 8`;
- `@level:error` → «No logs found for this filter»;
- `SELECT version()`, run in the same `READ ONLY` transaction as the counts, prints production's PostgreSQL version.
  It is **recorded** with the result, so the version the settle checks run on is on file. They were tested on
  PostgreSQL 16; `hashtextextended` needs 11 or later.

Anything else: **STOP**. A version below 11 is also a **STOP**.

### Step 3 — the dry run (console; needs its own approval)

```bash
read -rs TOKEN && export TOKEN && echo "token read (${#TOKEN} chars)"
node <<'EOF'
(async () => {
  const res = await fetch(`http://localhost:${process.env.PORT}/identity/life/admin/goal-measures/backfill`, {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-internal-key': process.env.INTERNAL_SECRET, authorization: `Bearer ${process.env.TOKEN}` },
    body: '{}',                                   // {} = the backfill's DRY RUN; it never carries "apply"
    signal: AbortSignal.timeout(60_000),          // the script ends on its own after 60 s; it never retries
  });
  const j = await res.json().catch(() => ({}));
  const d = j.data ?? {};
  const keys = ['apply', 'undo', 'apply_refused', 'replica', 'open_deletion', 'clean_read', 'people', 'migrated', 'made_pi',
    'made_none', 'rows_copied', 'rows_already_copied', 'target_resynced', 'not_clean', 'left_null', 'listed', 'refused', 'skipped'];
  console.log('status', res.status);
  console.log(JSON.stringify(Object.fromEntries(keys.map((k) => [k, d[k]])), null, 1));
  if (!res.ok) console.log('error', JSON.stringify(j.error ?? j.message ?? j));
})().catch((e) => console.error('ERR', e.message));
EOF
unset TOKEN
```

**The body is `{}`, the dry run.** The script holds no `apply`: an apply cannot be sent by accident from this
runbook.

**A failure or a timeout never causes a second run.**
- **One request.** The script sends exactly one request and has no retry. `fetch` does not retry on its own, and
  `AbortSignal.timeout(60_000)` ends the script after 60 s.
- **Nothing to repeat on the server.** If the client stops waiting, or the connection drops, the server still
  finishes the dry run. A dry run is one transaction that **rolls itself back** at its end (`throw new DryRun`), so
  there is nothing half-written to repeat.
- **The rule on any error, timeout or unexpected status:** **do not run step 3 again.** Report the output. The next
  action is step 4's read-only check, then a review.
- A second dry run would be harmless: it writes nothing (the all-tables test, #563). It still needs the owner's word,
  because «run it again» is how an unplanned apply would start.
- **A client timeout does not mean the server stopped** (owner's reviewer). Before any next decision, the server's
  state is confirmed settled.
  - **The server's own bound:** the backfill's transaction has a 60 s limit of its own (Prisma `timeout: 60_000`), and
    Prisma rolls it back past that. So, **two minutes after the request**, the dry run has either finished or been
    rolled back.
  - **How to confirm it, read-only,** in a `READ ONLY` transaction. Both checks are **scoped to this service**, so a
    lock or a transaction of another service is never read as the dry run (owner's reviewer):
    - **The backfill's own locks.** The dry run holds each person's key, `hashtextextended('life:' || user_id, 0)`, for
      its whole transaction. The check counts **those keys only**, in **this** database:
      ```sql
      SELECT count(*)::int AS backfill_locks FROM pg_locks l
      WHERE l.locktype = 'advisory' AND l.objsubid = 1
        AND l.database = (SELECT oid FROM pg_database WHERE datname = current_database())
        AND ((l.classid::bigint << 32) | l.objid::bigint)
            IN (SELECT hashtextextended('life:' || user_id, 0) FROM (SELECT DISTINCT user_id FROM life_goals) u);
      ```
      A 64-bit advisory key is stored as two 32-bit halves (`classid`, `objid`, `objsubid = 1`); the expression puts
      them back together. **Expected: 0.**
    - **Long transactions of this service.** These are transactions in this database, under this service's own role
      (`current_user`), other than the check itself, open for more than 5 seconds:
      ```sql
      SELECT count(*)::int AS long_tx FROM pg_stat_activity
      WHERE datname = current_database() AND usename = current_user AND pid <> pg_backend_pid()
        AND state IN ('active', 'idle in transaction') AND xact_start < now() - interval '5 seconds';
      ```
      **Expected: 0.** If another service shares this database *and* this role, a non-zero count here is not proof by
      itself. The lock count above is the decisive one, because only Life takes those keys.
  - **Then** step 4.

**Expected — exactly:**

| Field | Value |
|---|---|
| `status` | `201` (corrected 1 Dec: Nest answers a successful `POST` with 201, and the route has no `@HttpCode`; the first version of this table said 200 — see §10) |
| `apply` | `false` |
| `undo` | `false` |
| `apply_refused` | `null` |
| `replica` | the console's `RAILWAY_REPLICA_ID` |
| `open_deletion` | `false` |
| `clean_read` | `{ clean: true, non_exact: 0, log_mismatch: 0, copy_mismatch: 0 }` |
| `made_pi` | `2` |
| `made_none` | `6` |
| `rows_copied` | `2` |
| `rows_already_copied` | `0` |
| `target_resynced` | `[]` |
| `not_clean` | `[]` |
| `left_null` | `[]` |
| `listed` | `[]` |
| `refused` | `[]` |
| `skipped` | `[]` |

**Any other value is a STOP.** The data has changed since 30 Nov, or something is wrong. It is reviewed, **never
corrected on production**.

### Step 4 — the check after (console, read-only)

Run §7's database query again. **It is read-only:**
- the counts run inside `SET TRANSACTION READ ONLY`, so the database itself refuses any write in that transaction;
- `/health` is a GET;
- the switches are read with `echo`;
- the processes are read from `/proc`.

Nothing in step 2 or step 4 can write. **Expected: unchanged.** `measurements 0`, `goals_migrated 0`, `backfill_audits 0`,
`compare_rows 0`, `compare_audits 0`, `goals 8`. A dry run writes no audit row, so `backfill_audits` must stay 0.

### Step 5 — after the dry run (a decision, not a step)

`LIFE_MEASURES_BACKFILL` stays open, or is closed again (delete the variable; the service redeploys). Two choices:
- **Keep it open:** the route stays reachable, by an admin only, until the apply.
- **Close it:** production returns to the state checked in §7, and the apply needs the switch reopened, with its own
  redeploy and check.

**Recommendation: close it** unless the apply is approved in the same sitting. Opening `LIFE_MEASURES_DUAL_WRITE`
and the apply are **later, separate approvals**, per §3 and §3b.


## 9. Step 1 and step 2 — done (1 Dec, 13:26–13:35 GMT+2)

**Approvals.** The owner's reviewer approved the readiness, and KB #264 was merged (`5db6bd7`). The owner then
opened the switch themselves. **The dry run is not approved and was not run.** The apply and `LIFE_MEASURES_DUAL_WRITE`
are not authorized.

**The rule while GitHub Actions is locked.** Since about 1 Dec, every Actions job in these repositories is refused:
«The job was not started because your account is locked due to a billing issue». The owner chose not to pay now, and
set this rule:
- no code is merged into `tec-core-backend` until Claude has run, locally, what CI runs for `tec-life-service`:
  type-check, the unit tests, the real-PostgreSQL tests (`-db.spec`), and the migrations on an empty database;
- the full output is shown to the owner, and the merge needs the owner's explicit word;
- a STOP from the dry run closes `LIFE_MEASURES_BACKFILL` and waits. Nothing is corrected on production.

KB #264 was merged on `preflight.sh` 24/24 run locally, which runs what CI runs, in CI's order.

### Step 1 — `LIFE_MEASURES_BACKFILL` opened alone (owner, Railway UI)

- Variables: `LIFE_MEASURES_BACKFILL = true`. `LIFE_MEASURES_DUAL_WRITE` and `LIFE_MEASURES_ENABLED` are **absent**.
  12 service variables; every other value stayed masked.
- The redeploy: **`bbec55a7`** is ACTIVE, «Deployment successful», 1 Replica. `221cb90b` is REMOVED. The message is
  still «Merge pull request #563»: the variable changed, the code did not.

### Step 2 — the check before, on `bbec55a7` (owner, read-only)

| Condition | Result |
|---|---|
| The deployment | `RAILWAY_DEPLOYMENT_ID = bbec55a7-53c9-4d21-95c5-6cbb75640fe2` |
| The commit | `RAILWAY_GIT_COMMIT_SHA = 583f1d883ec9450d60c84791cb763176c8d43f08` (#563, unchanged) |
| The replica | `b81f60fc-82b2-4c06-8aad-ac740f90ce9c`, the console's own |
| The switches | `DUAL_WRITE=[]`, **`BACKFILL=[true]`**, `MEASURES=[]` |
| One server process | **PID 72: `node dist/main.js`**; PID 14 is its wrapper (`sh -c node scripts/migrate.cjs && node dist/main.js`) |
| The same PID in the logs | every `[Nest]` line of `bbec55a7` carries **72** |
| One start | `Nest application successfully started`, `tec-life-service listening` at 11:26:27Z, once; then `deletion ledger replayed (9 request(s)) — Life is ready` |
| Health | `GET /health` → **200** |
| Nothing has run | `compare_rows 0`, `measurements 0`, `goals_migrated 0`, `backfill_audits 0`, `compare_audits 0`, `goals 8` |
| PostgreSQL | **`PostgreSQL 18.6 (Debian 18.6-1.pgdg13+2)`**, from `SELECT version()` in the same `READ ONLY` transaction |
| No error | `@level:error` on `bbec55a7`'s Deploy Logs → **«No logs found for this filter»**; the filter applied (×), from 11:26 to 11:35 |

The startup line `life.consent.ungated_rows=2` is a known `LOG` line from backend batch 1 (§17), not an error.

**Step 2: met.**

### The PostgreSQL version: 18.6, not 16

Every database test and the two settle checks of §8 had been run on PostgreSQL 16. Production runs **18.6**, so they
were run again, locally, on **PostgreSQL 18.6** (`@embedded-postgres/linux-x64@18.6.0-beta.19`), on `main`'s code
(`583f1d88`):
- every migration applies to an empty database;
- the real-PostgreSQL suites: **10 suites, 202 tests, all pass**, the dry-run all-tables test (#563) among them;
- the two settle checks, **text unchanged from §8**:

| State | `backfill_locks` | `long_tx` |
|---|---|---|
| nothing held | 0 | 0 |
| one transaction holds Life's key for each of 2 people, past 5 s | **2** | **1** |
| only keys that are not Life's (`other:x`, `-1`) | **0** | — |
| after it commits | 0 | 0 |

### What is open now, and what is not

- `LIFE_MEASURES_BACKFILL` is **open**. The route answers an admin only (`x-internal-key` + an admin JWT).
- No request has been sent to it. No dry run, no apply.
- `LIFE_MEASURES_DUAL_WRITE` and `LIFE_MEASURES_ENABLED` are closed.

**Next, on the owner's separate approval:** §8 step 3, the dry run, once. Its answer must be exactly §8's table.

## 10. The dry run — done once (1 Dec, ~14:00 GMT+2, deployment `bbec55a7`)

**Approval.** The owner ran it in the console, which is the owner's approval of the dry run and of the token change
below. It was sent **once**. No `apply` was sent. `LIFE_MEASURES_DUAL_WRITE` and `LIFE_MEASURES_ENABLED` stayed closed.

### The token — a change to §8, made because the owner has no computer

§8 had the owner copy their own Hub `tec_access_token` from DevTools. On a phone that is not possible (Pi Browser has no
DevTools). **Changed:** the script signs a 120-second token **inside the process**, with the container's own
`JWT_SECRET` (the secret `tec-auth-service` signs with), carrying `role: "admin"`, the owner's `pi_uid` and
`pi_username: yas55eR82`.
- The token is never printed and never leaves the node process. Nothing was pasted.
- **What it gives up:** the admin role is not issued by `tec-auth-service` (`ADMIN_PI_USERNAMES`); the operator asserts
  it. Whoever holds the console already holds `JWT_SECRET` and `INTERNAL_SECRET`, so this adds no power. It is recorded
  here so it is not mistaken for an auth-service token.
- **The identity is the owner's exact one.** The route resolves the actor by find-or-create, so a wrong `pi_uid`
  would have created a user in `tec-identity-service`. The `pi_user_id` was first read from identity-service's
  database, in a `READ ONLY` transaction: `found 1`, and `similar 1` (case-insensitive), for `yas55eR82`.
- A first attempt read the `pi_uid` with `read -r`; the value did not reach it, and the script printed
  `STOP: missing … — nothing sent`. **No request was made.** The second version carries the `pi_uid` in the script
  (it is not a secret).
- Tested locally before use: a listener received `POST /identity/life/admin/goal-measures/backfill`, body `{}`, and a
  token that `JwtService` verifies (HS256) with `role admin` and the two claims; a missing secret prints `STOP` and
  sends nothing.

### The answer

| Field | Expected (§8) | Production |
|---|---|---|
| `status` | 200 → **corrected to 201** | **201** |
| `apply` / `undo` | `false` / `false` | `false` / `false` |
| `apply_refused` | `null` | `null` |
| `replica` | the console's | `b81f60fc-82b2-4c06-8aad-ac740f90ce9c` |
| `open_deletion` | `false` | `false` |
| `clean_read` | clean, 0 / 0 / 0 | `{ clean: true, non_exact: 0, log_mismatch: 0, copy_mismatch: 0 }` |
| `made_pi` / `made_none` | 2 / 6 | **2 / 6** |
| `rows_copied` / `rows_already_copied` | 2 / 0 | **2 / 0** |
| `target_resynced` · `not_clean` · `left_null` · `listed` · `refused` · `skipped` | `[]` | `[]` |

Not in the table, and consistent with it: `people 2`, `migrated 2` — the 8 goals belong to 2 people, and both would
change on the apply.

**The one difference is the status code**, and it is the table's error, not production's: the route is a `@Post`
with no `@HttpCode` anywhere in the controller, and Nest answers every successful `POST` with 201. By the rule
«any other value is a STOP» it is reported, not waved through; it needs the reviewer's acceptance as a correction.

### Step 4 — the check after (read-only, same deployment)

`deployment=bbec55a7…`, `BACKFILL=[true]`, `DUAL_WRITE=[]`, `MEASURES=[]`; one `node dist/main.js` (PID 72);
`health 200`; PostgreSQL 18.6; **`compare_rows 0`, `measurements 0`, `goals_migrated 0`, `backfill_audits 0`,
`compare_audits 0`, `goals 8`** — unchanged. The dry run wrote nothing.

### Next

- Step 5 (§8): `LIFE_MEASURES_BACKFILL` is still open. The recommendation is to close it, since no apply is approved.
- The apply, `LIFE_MEASURES_DUAL_WRITE`, and the 7-day gate are later, separate approvals (§3, §3b).

## 11. Step 5 — `LIFE_MEASURES_BACKFILL` closed again (1 Dec, ~14:08 GMT+2)

The owner deleted the variable, as §8 step 5 recommends when no apply is approved. The service redeployed. The
check on the new deployment (owner, console, read-only):

| Condition | Result |
|---|---|
| The deployment | `RAILWAY_DEPLOYMENT_ID = ade4f294-4006-4d00-b627-7a4d80fb813b` (new; not `bbec55a7`) |
| The commit | `583f1d88…` (#563, unchanged) |
| The replica | `eac5bfb3-ad5d-4757-af4c-6e1ee08eb720`, the console's own |
| The switches | `DUAL_WRITE=[]`, **`BACKFILL=[]`**, `MEASURES=[]` |
| One server process | PID 72 `node dist/main.js`; PID 14 its wrapper |
| Health | **200** |
| PostgreSQL | 18.6 |
| Nothing written | `compare_rows 0`, `measurements 0`, `goals_migrated 0`, `backfill_audits 0`, `compare_audits 0`, `goals 8` |

**Production is back in §7's state**: every `LIFE_MEASURES_*` switch closed, every count 0, 8 goals. The dry run's
answer is on file (§10).

**Open, each its own approval:** the reviewer's acceptance of `201` and of the in-process token (§10); then the apply
with `LIFE_MEASURES_DUAL_WRITE` (§3, §3b), which needs `LIFE_MEASURES_BACKFILL` reopened with its own redeploy and
check; then the 7-day gate; then B-2.
