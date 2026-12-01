# The restore test of the 2026-12-02 backup — in an isolated Railway project (DRAFT)

> Truth State: **[Planned State]** · Governance State: **[Draft]** — written for the owner's reviewer; **nothing here
> is approved to run.** · Verification: **[Documentation Verified]** against tec-core-backend `e2c18874`
> (`tec-backup-job`: `restore-check.ts`, `restore.ts`, `config.ts`, `Dockerfile`; `.github/workflows/restore-check.yml`).
> Part of `GOAL_MEASUREMENT_APPLY_RUNBOOK_DRAFT_2026-12-01.md` (§9: the reviewer's conditions before step 1).

## 1. What this proves, and why here

The reviewer's condition before the goal-measure apply (runbook §9): a **fresh** backup that contains `tec_life`,
**restored** into a scratch PostgreSQL 18 with exact row counts and no problems, by the restore check's own
mechanism, never touching a production database.

- **The backup:** tonight's automatic run, `daily/2026-12-02/` (01:23 UTC). Not a manual Run now, which would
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
| R2 **read-only** token (`R2_ACCOUNT_ID`, `R2_BUCKET`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`) | the read-only token made for the restore check (tec-backup-job README, setup step 2); or a **new** read-only token scoped to the bucket | **Never the read-write token** that `backup-job` holds: this test must not be able to write or delete a backup |
| `BACKUP_PASSPHRASE` | the owner's password manager | typed into Railway only |
| A PostgreSQL **18** server | the new project | the dumps come from `pg_dump` 18; the production servers run 17 and 18 |

**No secret is pasted into the chat, a screenshot or a document.** The values go into Railway's variable form only.

## 3. The steps (owner, Railway UI — each its own approval)

**Step A — the project.**
1. Railway → **New Project** → **Empty Project**. Name it `restore-test-2026-12-02`.
2. It must be a **new project**, not an environment of `Tec-Ecosystem`.

**Step B — the scratch PostgreSQL 18.**
1. In the new project: **+ Create** → **Docker Image** → `postgres:18`.
2. Name the service `scratch-pg`.
3. Variables:
   - `POSTGRES_PASSWORD` = `${{secret(32)}}`, so Railway generates it and nobody types or sees it.
   - `PGDATA` = `/var/lib/postgresql/data/pgdata`.
4. **No volume**: the server is thrown away with the project.
5. Deploy. Its logs must end with `database system is ready to accept connections`.

**Step C — the restore-check service.**
1. **+ Create** → **GitHub Repo** → `Yasira82/Tec-core-backend`, branch `main`.
2. Name it `restore-check`.
3. Settings:
   - **Root Directory** `/tec-backup-job` (the same Dockerfile as `backup-job`).
   - **Custom Start Command** `node dist/restore-check.js` (the image's default is the backup, `run-backup.js`; it
     must not run).
   - **Cron Schedule**: none.
   - **Restart Policy**: **Never** (a failed check exits 1; it must not repeat).
4. Variables:

   | Variable | Value |
   |---|---|
   | `R2_ACCOUNT_ID` · `R2_BUCKET` · `R2_ACCESS_KEY_ID` · `R2_SECRET_ACCESS_KEY` | the **read-only** token (§2) |
   | `BACKUP_PASSPHRASE` | the passphrase |
   | `RESTORE_DATABASE_URL` | `postgresql://postgres:${{scratch-pg.POSTGRES_PASSWORD}}@${{scratch-pg.RAILWAY_PRIVATE_DOMAIN}}:5432/postgres` |
   | `RESTORE_ALLOW_REMOTE` | `1` (the host is not `localhost`; the empty-server guard still runs) |
   | `PG_BIN` | `/usr/lib/postgresql/18/bin` (the image's `postgresql-client-18`) |

   Do **not** set `ALERT_WEBHOOK_URL`, `BACKUP_DB_*` or any variable copied from the production project.

5. **Before deploying, check:**
   - its Variables tab lists exactly the eight variables above;
   - the deployment's commit is `e2c18874…` or later (it must include #564).
6. Deploy once.

**Step D — the result (owner: screenshots of the `restore-check` Deploy Logs).**

The program prints one JSON report and exits. **Expected:**
- `"backupDate": "2026-12-02"`, `"ageDays": 0` or `1`;
- `"ok": true`, `"problems": []`;
- in `results`: `{"server": "notification-realtime", "database": "tec_life", "ok": true, "tables": 20, "rows": <n>,
  "problems": []}`. **20 tables:** 15 in the 11-10 report, plus five created by migrations since —
  `20261130000000_life_batch_1` (`life_memory_answers`, `life_words_settings`, `life_words_hidden`),
  `20261203000000_life_goal_measures` (`life_goal_measurements`), `20261204000000_life_goal_compare_days`
  (`life_goal_compare_days`). `rows` is whatever the night held; the check itself demands that every table's count
  equal the backup's own snapshot;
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

## 5. Open for the reviewer

1. The scratch server as a `postgres:18` Docker image with no volume, rather than Railway's Postgres template (whose
   major version is not stated in the UI).
2. Reusing the restore check's existing read-only token, or making a new one for this test and revoking it after.
3. The «20 tables» expectation for `tec_life` (15 on 11-10 + 5 from three migrations since): any other number is
   explained before the result counts.
