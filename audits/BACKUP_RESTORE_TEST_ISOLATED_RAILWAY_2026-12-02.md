# The restore test of the 2026-12-02 backup — in an isolated Railway project

> Truth State: **[Current State]** — the test was run and is **closed** (2–3 Dec): Steps A–E completed, Step D
> passed, Step C with procedural exceptions (§5, §7, §8). · Governance State: **[Governance Approved]** — the
> reviewer approved this document as the engineering plan on 2 Dec (after #278), and each step under its own
> approval. **This approves nothing further: Production Apply is not approved** by this document or by its passing
> result; it is a separate decision under the apply runbook. · Verification: **[Runtime Verified]** 2–3 Dec (§6–§8),
> against tec-core-backend `e2c18874`
> (`tec-backup-job`: `restore-check.ts`, `restore.ts`, `config.ts`, `Dockerfile`; `.github/workflows/restore-check.yml`).
> Part of `GOAL_MEASUREMENT_APPLY_RUNBOOK_DRAFT_2026-12-01.md` (§9: the reviewer's conditions before step 1).

## 1. What this proves, and why here

The reviewer's condition before the goal-measure apply (runbook §9): a **fresh** backup that contains `tec_life`,
**restored** into a scratch PostgreSQL 18 with exact row counts and no problems, by the restore check's own
mechanism, never touching a production database.

- **The backup:** tonight's automatic run, `daily/2026-12-02/` (scheduled 01:23 UTC; it ran at 01:27 UTC — §6). Not a manual Run now, which would
  overwrite the day's backup and manifest (the reviewer's finding).
- **Where:** GitHub Actions — where the restore check normally runs — is locked (billing). So the same program
  (`node dist/restore-check.js`, the same code the workflow builds) runs in a **separate Railway project** with its
  own throwaway PostgreSQL 18 (path B, chosen by the reviewer).
- **Why it cannot touch production:**
  1. the new project holds **no production variable** — no `DATABASE_URL` of any production server, no reference to
     the production project's services (Railway references `${{service.VAR}}` resolve inside one project only);
  2. `RESTORE_DATABASE_URL` points at the new project's own PostgreSQL;
  3. the restore check (since #564) refuses a scratch server holding any user relation, or any database it cannot
     open — every production server holds tables — and drops only databases it created;
  4. the scratch PostgreSQL is **dedicated** to this run (the reviewer's condition on #564).

## 2. What is needed, and where it comes from

| Needed | Source | Note |
|---|---|---|
| R2 **read-only** token (`R2_ACCOUNT_ID`, `R2_BUCKET`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`) | a **new** token for this test (the reviewer's preference): Cloudflare → R2 → Manage API tokens → **Object Read only**, applied to **the backup bucket only**; revoked in Step E | **Never the read-write token** that `backup-job` holds. Before it goes into Railway, a screenshot of the token's **permissions** (no secret on it) shows «Object Read only» and the one bucket |
| `BACKUP_PASSPHRASE` | the owner's password manager | typed into Railway only |
| A PostgreSQL **18** server | the new project | the dumps come from `pg_dump` 18; the production servers run 17 and 18 |

**No secret is pasted into the chat, a screenshot or a document.** The values go into Railway's variable form only.

## 3. The steps (owner, Railway UI — each its own approval): A → B → B2 → C → D → E

**Step A — the project.**
1. Railway → **New Project** → **Empty Project**. Name it `restore-test-2026-12-02`.
2. It must be a **new project**, not an environment of `Tec-Ecosystem`. It is started from the **projects list**
   (Railway's home), never from **+ Create / New** inside `Tec-Ecosystem` — that adds a service to production (§7).
3. Railway's **Empty Project** comes with one **empty service** (no source). Done on 2 Dec: that service was
   renamed `restore-check` and is kept, by the reviewer's decision (§7); it is configured only in Step C.

**Step B — the scratch PostgreSQL 18.**
1. In the new project: **+ Create** → **Docker Image** → `postgres:18`.
2. Name the service `scratch-pg`.
3. Variables:
   - `POSTGRES_PASSWORD` = a strong value **generated in the owner's password manager** (32+ random characters, letters
     and digits only, so it needs no escaping inside the URL), entered in Railway's variable form only — never in the
     chat, a screenshot or the KB. (`${{secret(32)}}` is not used: Railway documents it as a function evaluated when a
     *template* is deployed, not as something a hand-entered service variable is guaranteed to evaluate.) It protects a
     throwaway server reachable only on the project's private network, and is deleted with the project.
   - **No `PGDATA`.** The image's own default is used: from PostgreSQL 18 the official image keeps its data in
     `/var/lib/postgresql/18/docker` and declares `VOLUME /var/lib/postgresql`. Overriding it buys nothing here.
4. **No Railway volume**: no Railway Persistent Volume is attached to `scratch-pg`. Without one, nothing the
   server writes is relied on past a redeploy, and all of it is removed with the project in Step E. Whether Railway
   keeps the `VOLUME` the image declares is **not established** here, and the test does not depend on it: the
   restore check refuses a scratch server that holds any user relation (§1), so a server that kept data could only
   stop the test, never pass it.
5. Deploy. Its logs must end with `database system is ready to accept connections`.
6. **Network check — the scratch server is private only. Before Step C.** In `scratch-pg` → **Settings →
   Networking** (owner: one screenshot of that section; it shows no secret):
   - **Public Networking:** no domain (neither a Railway-generated `*.up.railway.app` nor a custom one) and **no
     TCP Proxy**. Nothing is generated or added here, ever, during this test.
   - **Private Networking:** `scratch-pg.railway.internal` — the only address.

   **STOP if** a public domain or a TCP Proxy is present, or the section cannot be seen clearly enough to prove both
   are absent. No Step C, no deploy: the project is deleted in Step E and the procedure is reviewed again. (A
   server reachable from the internet with a typed password is not a throwaway server any more.)

**Step B2 — the expected `tec_life` table count, read from production (read-only; owner, `tec-life-service` console). Before Step C.**

```bash
node <<'JS'
const { PrismaClient } = require('@prisma/client');
const p = new PrismaClient();
p.$transaction(async (tx) => {
  await tx.$executeRawUnsafe('SET TRANSACTION READ ONLY');
  const t = await tx.$queryRawUnsafe(`SELECT count(*)::int AS n FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
    WHERE c.relkind = 'r' AND n.nspname NOT IN ('pg_catalog', 'information_schema') AND n.nspname NOT LIKE 'pg!_%' ESCAPE '!'`);
  const m = await tx.$queryRawUnsafe(`SELECT migration_name, finished_at FROM _prisma_migrations WHERE finished_at IS NOT NULL AND rolled_back_at IS NULL ORDER BY finished_at DESC LIMIT 3`);
  return { tables: t[0].n, last_migrations: m.map((r) => ({ name: r.migration_name, finished_at: r.finished_at })) };
}).then((r) => console.log(JSON.stringify(r))).catch((e) => console.error('ERR', e.message)).finally(() => p.$disconnect());
JS
```

- `tables` is counted as the restore check's `countRows()` counts (`relkind = 'r'`, outside the system schemas,
  `_prisma_migrations` included): the number the report must show.
- `last_migrations` shows the last migrations production **applied, by `finished_at`** (when each actually ran), so
  the number rests on what was deployed, not on folder names.
- Tried locally on a database migrated to `main` (PostgreSQL 18.6): `tables: 20`, the last three migrations
  `20261204000000_life_goal_compare_days`, `20261203000000_life_goal_measures`, `20261202000000_life_c2_kept_day`. That is the code's count, **not** production's: production's number is the one read here.
- The start command's pin was tried with `sh`: the reviewed commit runs; any other commit, or none, prints
  `STOP … nothing run` and exits 1.
- Read **after** the backup of 12-02 (scheduled 01:23 UTC, ran 01:27 UTC) and before Step C.
- **STOP if any migration's `finished_at` is later than the backup's scheduled time (2026-12-02 01:23 UTC).** The scheduled time is used, not the
  actual start (01:27 UTC): it is the earlier of the two, so the check is the stricter one. The count read
  now would then not be the schema the backup holds. Nothing is assumed: the test waits until the schema at backup
  time is established (for instance from the next night's backup, taken after the change).

**Step C — the restore-check service: configured first, its source connected last.**

Creating a service **from a GitHub repo** starts a build and a deployment at once, with the image's default command
(`node dist/run-backup.js`). So the service is created **empty**, configured, given its source, every staged change
reviewed — and only then deployed, once, by hand (Railway's own monorepo procedure: empty service → settings and
variables → connect the repository → review → Deploy).

1. **The empty service `restore-check` already exists** (Step A.3, §7) — it is not created again. **Check it first,
   before any setting:** Settings → Source shows only «Connect Repo» / «Connect Image» (nothing connected); Root
   Directory `/`; Networking: no public domain, no TCP Proxy; no start command, no cron; Variables: «No Environment
   Variables» and only the variables added by Railway; Deployments: none; the service offline. **Anything else →
   STOP**: it is reported, not fixed, and the project is deleted in Step E. (An empty service has nothing to build
   or run.)
2. Settings, all of them, before step 7:
   - **Root Directory** `/tec-backup-job` (the same Dockerfile as `backup-job`).
   - **Custom Start Command** — the commit is pinned in the command itself, because the service builds from `main`'s
     newest commit and runs at once:
     ```
     sh -c 'if [ "$RAILWAY_GIT_COMMIT_SHA" = "e2c18874ea8c7872df0d76aadd8808862875fd43" ]; then exec node dist/restore-check.js; else echo "STOP: commit $RAILWAY_GIT_COMMIT_SHA is not the reviewed e2c18874 - nothing run"; exit 1; fi'
     ```
     Only the reviewed code runs. A newer `main` prints `STOP`, runs nothing and **exits 1** — a failed deployment,
     never one that looks finished. The image's default command (the backup, `run-backup.js`) is replaced and never
     runs. A newer commit is used only after its own review, with this line changed.
   - **Cron Schedule**: none.
   - **Restart Policy**: **Never** (a failed check exits 1; it must not repeat). An empty service starts with
     **On Failure, 10 retries** (seen on 2 Dec): it is changed to Never here, before any deploy.
3. Variables, all eight, before step 7:

   | Variable | Value |
   |---|---|
   | `R2_ACCOUNT_ID` · `R2_BUCKET` · `R2_ACCESS_KEY_ID` · `R2_SECRET_ACCESS_KEY` | the **read-only** token (§2) |
   | `BACKUP_PASSPHRASE` | the passphrase |
   | `RESTORE_DATABASE_URL` | `postgresql://postgres:${{scratch-pg.POSTGRES_PASSWORD}}@${{scratch-pg.RAILWAY_PRIVATE_DOMAIN}}:5432/postgres` — a reference, so the password is never typed twice |
   | `RESTORE_ALLOW_REMOTE` | `1` (the host is not `localhost`; the empty-server guard still runs) |
   | `PG_BIN` | `/usr/lib/postgresql/18/bin` (the image's `postgresql-client-18`) |

   Do **not** set `ALERT_WEBHOOK_URL`, `BACKUP_DB_*` or any variable copied from the production project.

4. **Check, before the source is connected:** the Variables tab lists exactly the eight variables above; Settings
   show Root Directory `/tec-backup-job`, the start command exactly as above, no cron, restart **Never**.
   **`RESTORE_DATABASE_URL` uses the private domain only:** its text, as entered (the `${{…}}` references, never the
   resolved value, which holds the password — no screenshot of a resolved value), is exactly the line in the table:
   the host is `${{scratch-pg.RAILWAY_PRIVATE_DOMAIN}}`, port `5432` — never `RAILWAY_TCP_PROXY_DOMAIN`,
   `RAILWAY_PUBLIC_DOMAIN`, a `*.proxy.rlwy.net` / `*.up.railway.app` host or any address typed by hand.
5. **Settings → Source → Connect Repo** → `Yasira82/Tec-core-backend`, branch `main`. Connecting the source
   **stages** it with the other changes; it does not deploy by itself (Railway: settings changes collect as staged
   changes, applied by Deploy).
6. **Review the staged changes.** Root Directory `/tec-backup-job`, the start command exactly as above, the eight
   variables (`RESTORE_DATABASE_URL` on `RAILWAY_PRIVATE_DOMAIN`), no cron, restart **Never** — and `scratch-pg`'s
   Networking still as in Step B6: no public domain, no TCP Proxy. If Root Directory could not be set before the source was connected, set it
   **now** — still before any deploy.
7. **Deploy once.** This is the first and only deployment. Do not press Deploy again; a STOP is reported, not retried.

**If the interface will not hold every setting before the first deployment** (any of them missing at step 6, `RESTORE_DATABASE_URL` not on the private domain, `scratch-pg` with a public domain or
a TCP Proxy, or a deployment that starts on its own before step 7): **STOP.** Nothing is deployed to be fixed afterwards; the project
is deleted and the procedure is reviewed again.

**Backstops — never a substitute for step 6:** the pinned start command runs nothing but `restore-check.js` on the
reviewed commit (else `STOP`, exit 1); if the image's default `run-backup.js` ever ran, it would stop on «no
BACKUP_DB_<SERVER> variable is set — there is nothing to back up» (exit 1) before any connection; and the R2 token
is read-only, so nothing could be written to the bucket.

**Step D — the result (owner: screenshots of the `restore-check` Deploy Logs).**

The program prints one JSON report and exits. **Expected:**
- `"backupDate": "2026-12-02"`, `"ageDays": 0` or `1`;
- `"ok": true`, `"problems": []`;
- in `results`: `{"server": "notification-realtime", "database": "tec_life", "ok": true, "tables": N, "rows": <n>,
  "problems": []}`, where **N is the number read from production before the test** (Step B2), not computed from
  migration names: a migration's folder name carries the date its author gave it, not the date it reached
  production. `rows` is whatever the night held; the check itself demands that every table's count equal the
  backup's own snapshot;
- every other entry `"ok": true`.

**Any `"ok": false`, a `problems` entry, `refusing the scratch server`, or a `backupDate` other than 2026-12-02 is a
STOP** — reported and reviewed, never retried by hand.

The report holds no secret (credentials are redacted in every message); it is copied into the KB with the result.

**Step E — tear down.**
1. Delete the project `restore-test-2026-12-02`. This removes the scratch server, the service and their variables.
2. If a **new** R2 token was made for this test, revoke it in Cloudflare.

## 4. What this does not change

- No production variable, service or database. `backup-job`'s schedule and token are untouched.
- No switch on `tec-life-service`; Production Apply is not approved by a passing restore. The decision on step 1 is
  separate, and the reviewer's.

## 5. The reviewer's decisions (2 Dec)

Reviewed on `main` at `743ba0d7`, with tec-backup-job at `e2c18874`. The four choices once open here are
**accepted**. Accepting them approves the design, **not its execution**: each step has its own approval (below).

| # | Choice | Decision | Why (the reviewer) |
|---|---|---|---|
| 1 | The scratch server: a `postgres:18` Docker image, the image's default `PGDATA`, no Railway volume (§3 Step B) | **Accepted** | it fixes the major version at 18, instead of a template whose version the UI does not state |
| 2 | A **new** R2 token, Object Read only, the backup bucket only, revoked in Step E (§2) | **Accepted** | the test's rights stay apart from `backup-job`'s |
| 3 | The `tec_life` table count read from production (Step B2: **N = 20**, §6), not computed | **Accepted** | a measured number over one inferred from migration names |
| 4 | The commit `e2c18874` pinned in the start command (§3 Step C) | **Accepted** | no newer, unreviewed commit can run; a different SHA prints `STOP` and exits 1 |

**The steps — approvals (updated as each is given):**

| Step | State |
|---|---|
| A — the project | **Approved and completed** (2 Dec; carried out with an incident — §7) |
| B — `scratch-pg` (with B6, the network check) | **Completed** (2 Dec) — deployment `d92df3be` successful, PostgreSQL 18.7 ready; B6 passed; with a procedural note (§7.6–7.8) |
| B2 — the expected table count | **Completed** — read-only, **N = 20** (§6) |
| C — `restore-check` configured and deployed | **Completed with procedural exceptions** (2 Dec) — two deployments, the second before the Details/C6 review (§8) |
| D — the result | **Passed** (2 Dec, the reviewer) — `ok: true`, 26/26 databases; `tec_life` 20 tables, 379 rows (§8) |
| E — tear down, revoke the token | **Completed** (3 Dec) — project deleted, token deleted, both verified (§8, Step E) |

The reviewer's note on the guards: `RESTORE_ALLOW_REMOTE=1` lifts only the localhost condition, never the
empty-server check; it is safe only together with a separate project that holds no production variable.

## 6. Backup Verification — 2026-12-02

> Truth State: **[Current State]** · Governance State: **[Draft]** (evidence only — it approves nothing) ·
> Verification: **[Runtime Verified]** 2026-12-02, from the owner's screenshots (Railway `backup-job` Cron Runs and
> Deploy Logs; Cloudflare R2 bucket `tec-db-backups`; Railway `tec-life-service` Console and Deployments). Read only:
> no code changed, no service run, no variable set, no Run now. Last verified: 2026-12-02.

| Item | Result | Evidence (time in UTC) |
|---|---|---|
| Backup run | **SUCCESS** | `backup-job` Cron Run scheduled 01:23, ran 2026-12-02 01:27 (03:27 GMT+2), 50 s, deployment `7ce82f4d` («Merge pull request #564»); log `backup: complete … date: 2026-12-02 databases: 26 bytes: 1707372 failures: []` |
| `backupDate` | **2026-12-02** | the log line above; R2 prefix `daily/2026-12-02/` |
| Server folders | 9 | `auth-db` · `db-asset` · `db-commerce` · `db-identity` · `db-kyc` · `db-storage` · `notification-realtime` · `payment-db` · `wallet-db` — the same servers as the 11-10 restore check (26 databases); no `supabase/` |
| `tec_life.dump.enc` | **178.23 kB** | `daily/2026-12-02/notification-realtime/tec_life.dump.enc`, created 01:28:07, `application/octet-stream`, Standard |
| `notification-realtime` | 5 dumps | `postgres` 1.4 kB · `railway` 71.9 kB · `tec_ai` 9.14 kB · `tec_life` 178.23 kB · `tec_platform` 53.4 kB — the known set |
| Manifest | **present** | `daily/2026-12-02/manifest.json` (its contents not opened) |
| Bucket | public access Disabled | R2 bucket Settings |
| Step B2 | **N = 20** | `tec-life-service` Console, replica `ca5a2591` (of deployment `fbda73f9`; corrected 3 Dec), ~03:54, the §3 Step B2 query in a READ ONLY transaction: `{"tables":20,…}` |
| Last migration | **before the backup** | `20261204000000_life_goal_compare_days` finished `2026-12-01T04:32:12.995Z`; then `20261203000000_life_goal_measures` `2026-11-30T17:49:35.929Z`, `20261202000000_life_c2_kept_day` `2026-11-30T11:46:08.939Z` — all before the backup's scheduled time (2026-12-02 01:23) and so before its actual start (01:27); the Step B2 STOP condition is not met |
| Active commit | **`e2c18874`** | `tec-life-service` Deployments: ACTIVE «Merge pull request #564 …», ~9 h before 03:57 |
| Deployment | **Successful** | the same row: «Deployment successful» |
| `BACKUP_DB_SUPABASE` | **not set — open gap** | no `supabase/` folder; 26 databases, as on 11-10 before #503 |

**Engineering notes**

1. *(Corrected 3 Dec: `ca5a2591` is the Console's **replica** id; the deployment is `fbda73f9-27ff-49c3-90b2-3f538f2098ea` — read with `RAILWAY_DEPLOYMENT_ID`. The conclusion stands.)* `a05b5a99` (recorded in the runbook §10) and `ca5a2591` (today's Console) are two deployments of the **same
   commit**, not two versions of the code: the Deployments history shows two «Merge pull request #564» rows — one
   ACTIVE, one REMOVED — and nothing newer. The likely cause is a redeploy after the owner saved Watch Paths (a
   setting change redeploys); not confirmed, and it changes nothing: the runbook's `EXPECTED_SHA` is still
   `e2c18874`, and the apply script checks it at run time.
2. No commit newer than #564 is in the active deployment, by the Deployments history reviewed (#563, #562 … all
   older).
3. **The Supabase gap is not closed by a good `tec_life` backup.** Analytics' Supabase database is not backed up:
   tec-backup-job supports it since #503 (`BACKUP_DB_SUPABASE` = the **session pooler** URL, port 5432;
   `BACKUP_SCOPE_SUPABASE` = `postgres:public` — tec-backup-job README), but the variable is not set on `backup-job`.
   It stays a separate open item until the variable is set — a production change, its own approval — and a
   following night's backup shows `daily/<date>/supabase/` and a passing restore check of it.

**Gates for what comes next — unchanged by this evidence**

- No restore into any production database.
- No Production Apply: a good backup and N = 20 do not approve step 1 of the apply runbook.
- The reviewer's approval of this document (#275) is not bypassed.
- Step A starts only after that approval, and each of A → B → C → D → E has its own approval.

## 7. Step A — what happened (2 Dec, ~06:43–08:53 UTC)

> Truth State: **[Current State]** · Verification: **[Runtime Verified]** from the owner's screenshots. Last
> verified: 2026-12-02. The reviewer approved Step A alone (§3); this records how it was carried out.

1. **First attempt — a service inside production.** A service named `restore-test-2026-12-02` was created **inside
   `Tec-Ecosystem / production`**, from the GitHub repository; Railway built at once from «Merge pull request #564».
   The build **failed** (`Build › Build image`, 29 s); **Deploy** and **Post-deploy: Not started** — no code ran.
   The owner **deleted the service before the reviewer's decision** and before its Variables tab was seen, so
   whether it had received `Tec-Ecosystem`'s shared variables is **not known**. It changes nothing that ran: the
   image was never built. Afterwards `Tec-Ecosystem` showed **31/31 services online** (its usual services) and
   `backup-job` «Last run succeeded».
2. **The project.** `restore-test-2026-12-02` was then created as a **separate project** from the projects list —
   beside `Tec-Ecosystem`, not inside it.
3. **An empty service came with it** (Railway's Empty Project). Checked by screenshots: no source («Connect Repo» /
   «Connect Image» only), Root Directory `/`, no public domain, no TCP Proxy (private `….railway.internal` only),
   no start command, no cron, Restart Policy On Failure / 10, «No Environment Variables» (7 added by Railway), no
   deployment, offline.
4. **Renamed `restore-check` before the reviewer's decision.** The reviewer then accepted keeping it (option b,
   2 Dec) on conditions: no setting changed until Step C; no repository, image or variable; no `scratch-pg` without
   Step B's own approval; this record and Step C's wording (§3) merged first. Step B is **not approved** by any of
   this.
5. **The lesson, now in the procedure:** the owner sends the screenshot of a screen **before** pressing anything on
   it, so each action passes the reviewer first; and a new project starts from the projects list (Step A.2).
6. **Step B — the result (2 Dec, approved by the reviewer).** `scratch-pg` from `postgres:18`, in the separate
   project: deployment `d92df3be` **ACTIVE**, «Deployment successful»; Deploy Logs: PostgreSQL **18.7**, data in
   the image's default `/var/lib/postgresql/18/docker`, `database system is ready to accept connections` at
   10:02:56 UTC. One service variable, `POSTGRES_PASSWORD` (masked); no `PGDATA`; no Railway volume. **B6 passed:**
   Settings → Networking shows no public domain, no custom domain, no TCP Proxy (the three buttons unused), Private
   Networking `scratch-pg.railway.internal` only, Outbound IPv6 off; the service is «Unexposed». C6 checks Networking
   again at its own time; the B6 screenshot does not stand in for it.
7. **Procedural note — the deploy came before the review.** Step B's approval required the pre-deploy screenshots
   to be reviewed **before** Deploy. Deploy was pressed before that review. The technical result is sound, but this
   is recorded as a **breach of the review order, not as an approval given after the fact**.
8. **The first password was shown — and replaced before the first deploy.** Railway's **Details** window (the
   staged changes) shows variable values **in clear**; a screenshot of it, asked for in this session, showed the
   first `POSTGRES_PASSWORD`. The owner states it was replaced by a new value before the first Deploy — the value
   `initdb` used at 10:02:53 UTC — so the exposed one was never used; no redeploy was needed for it. The screenshot
   is not kept.
9. **The lesson:** **no screenshot is taken of the Details window or of any screen that shows variable values** —
   the variable form while typing included. Evidence of variables comes only from the Variables list, where values
   are masked; the staged changes are described in words.

## 8. Steps C and D — the result (2 Dec)

> Truth State: **[Current State]** · Verification: **[Runtime Verified]** from the owner's screenshots of the
> `restore-check` Deploy Logs (deployment `b27f5dff`). Last verified: 2026-12-02. The reviewer accepted the technical
> result of Step D **with a procedural exception**; Step C is not counted as carried out to plan.

**The result** — `node dist/restore-check.js` on commit `e2c18874` (`main` had nothing newer), against `scratch-pg`
(PostgreSQL 18.7), with the new read-only R2 token: `checkedAt` `2026-12-02T18:40:32.470Z`, `backupDate`
**`2026-12-02`**, `ageDays` **0**, `ok` **true**, `problems` **[]**; the deployment ended «Completed» and the VM
stopped. No secret appears in the report. Every table's row count equalled the backup's own snapshot.

| Server | Database: tables / rows (all `ok: true`, `problems: []`) |
|---|---|
| auth-db | postgres 0/0 · railway 11/68 |
| db-asset | postgres 0/0 · railway 5/558 · tec_business 7/22 · tec_nexus 9/80 · tec_search 4/3 |
| db-commerce | postgres 0/0 · railway 14/592 |
| db-identity | postgres 0/0 · railway 12/267 |
| db-kyc | postgres 0/0 · railway 3/59 |
| db-storage | postgres 0/0 · railway 4/10 · tec_connection 20/188 · tec_trust 9/99 |
| notification-realtime | postgres 0/0 · railway 6/990 · tec_ai 3/3 · **tec_life 20/379** · tec_platform 15/376 |
| payment-db | postgres 0/0 · railway 5/10687 |
| wallet-db | postgres 0/0 · railway 6/2852 |

**26 databases**, as the night's log (§6). **`tec_life`: 20 tables = N read from production in Step B2.**

**Procedural exceptions — recorded, not approved after the fact:**
1. **`fc0bf928` (20:30 GMT+2) — Deploy pressed by mistake**, before C6 and the staged-changes review. The build
   succeeded; the deploy stopped at «Failed to parse start command»: the saved start command had been pasted
   truncated (`sh -c 'if [ "$RAILWAY_GIT_COMMIT_SHA" = "e2c1887`, an unclosed quote). No container started; no code
   ran; nothing reached R2 or `scratch-pg`. It failed closed.
2. **`b27f5dff` (20:40 GMT+2) — deployed before the corrected start command was checked in Details and before
   C6.** The command that ran was the guard (otherwise `restore-check.js` would not have run and `STOP` would have
   been printed), but the review order was broken; the result does not make it compliant.
3. Before them, during configuration: the guard was first saved as the **Build** command (a staged change, caught in
   Details and removed before any deploy); the repository was selected without the picker's screenshot.
4. **C6 after the fact** (3 Dec, ~00:52 UTC, before the teardown): `scratch-pg` → Settings → Networking shows no
   public domain, no custom domain, no TCP Proxy (the three buttons unused), Private Networking
   `scratch-pg.railway.internal` only, Outbound IPv6 off. **Later evidence only**; it does not stand in for a C6 check
   before Deploy.

**Lessons:** paste long commands with the copy button, never by selection; check the stored command in Details (or the
field, end to end) before any deploy; keep away from the bottom bar's **Deploy** until the reviewer says so.

A passing restore **does not approve Production Apply**: no restore into production, no apply, every
`LIFE_MEASURES_*` switch stays closed.

**Step E — completed (3 Dec, verified by screenshots):**
1. Evidence kept outside Railway first: the `b27f5dff` Deploy Logs downloaded to the owner's phone; the report is
   transcribed in this section; the C6 photograph above.
2. **The project `restore-test-2026-12-02` deleted** (~00:56 UTC). The projects list shows «1 Project · 1 Deleted»:
   `Tec-Ecosystem` alone, **31/31 services online**. Nothing in `Tec-Ecosystem` was touched. (The final confirmation
   was pressed without its screenshot being sent first; the result is as intended.)
3. **The R2 token `restore-test-2026-12-02-readonly` deleted** (~01:00 UTC). The Account API Tokens list shows the
   three earlier tokens only — `tec-storage-2026-10` (tec-storage), `tec-backups-2026-10` and `github-backup-read`
   (tec-db-backups) — untouched.

**The restore test is closed.** Production Apply remains a separate engineering decision, not approved by any of this.

