# Goal measurement — the apply runbook (DRAFT v2, 1 Dec 2026)

> Truth State: **[Current State]** — **steps 1–4 carried out on 3 Dec 2026** (§13); step 5 (the gate) runs daily
> from 4 Dec · Governance State: **[Draft]** v2 — steps 1–4 were carried out on 3 Dec; procedural exceptions are
> recorded in §13.3. This record does not retroactively authorize those actions or approve any later step;
> `LIFE_MEASURES_ENABLED`, B-2 and `MEASUREMENTS` are **not approved** (§8). · Verification: **[Code Verified]** locally (§6) on PostgreSQL 18.6,
> production's version. Follows `GOAL_MEASUREMENT_PRE_SWITCH_REVIEW_2026-12-01.md` (the review), §3, §3b, §10, §11.

## 0. The reviewer's decisions on v1 (1 Dec)

| Point | Decision | Where v2 meets it |
|---|---|---|
| The review's §10: `201`, and the in-process token | accepted — the token as **break-glass** only | §5 |
| D1 — both switches in one deploy | **accepted on a condition:** a dry run that fails or differs closes both switches at once | §3 step 2 · §7 |
| D2 — one script, dry run then apply | **accepted once the check is complete:** `success`, the exact key set, every value; anything extra, missing or unexpected refused; no apply after an error, a timeout or an incomplete answer | §5 · §6 |
| The undo while B-1 alone is open | **accepted on conditions** (dual-write closed first, `LIFE_MEASURES_ENABLED` closed, no reads built, its dry run first, a separate approval for `confirm`); **not after B-2** without a new design | §7 |
| The `pi_uid` in the file | not written here — read at run time | §5 |
| v2 review: the ADMIN check's wording | `isAdmin` policy (allowlist **or** persisted role), not «a record» | §5 |
| v2 review: the apply checks the code too | `RAILWAY_DEPLOYMENT_ID` required and `RAILWAY_GIT_COMMIT_SHA` = the deployed commit whose Life code was tested — `e2c18874…` since §11 (not this document's commit), before any request | §5 |
| v2 review: §5b reads without checking where it runs | a guard before any query: the switches, the deployment id, the approved commit | §5b |
| v2 review: the compare route needs `LIFE_MEASURES_BACKFILL` | the gate is read in the console, read-only, by the service's own `gate()`; the backfill switch stays closed | §3 step 5 · §5b |

No backend change is asked for.

## 1. What the apply does, and what it costs

- **The apply:** the backfill with `{ "apply": true }`, once. It sets each of the 8 goals to `PI` (2) or `NONE` (6),
  copies the 2 π log rows into `life_goal_measurements`, and writes 3 audit rows: one `life.goal.backfill` per person
  changed (2), and one `life.goal.backfill.run`.
- **Why `LIFE_MEASURES_DUAL_WRITE` opens with it** (review §3, order (b)): once goals carry a measure, π writes must
  write both logs, or the copies fall out of step.
- **The cost — the 503 window** (review §3): with dual-write open, a π tap or a π target change on a goal still NULL
  answers 503. All 8 goals are NULL until the apply. The window runs from the new container taking traffic to the
  apply's answer.
- **The comparison's first row:** its first run is about 60 s after the start. Before the apply, today's row records
  `mismatches = 8` and a `life.goal.compare.mismatch` audit row; after it, `mismatches = 0`. Either is the comparison
  working. The W10 window starts the day after the apply.

## 2. Why one deploy and one script (D1, D2 — accepted)

- **One deploy for both switches.** While dual-write is open and the goals are NULL, every π write answers 503, so
  nothing can change the π data between the dry run and the apply. Two deploys would add a gap in which a tap could.
- **One script.** It sends the apply only if the dry run's **whole answer** equals §4's, key for key and value for
  value. That keeps the window to seconds, and the rule «any other value is a STOP» is applied by code, and tested
  (§6).

## 3. The steps (each its own approval)

**Step 0 — on the day (owner, read-only).** A quiet time of day. The counts command (review §9 step 2): every count
0, `goals 8`, every switch `[]`.

**Step 1 — both switches, one deploy (owner, Railway UI).** Add `LIFE_MEASURES_BACKFILL = true` and
`LIFE_MEASURES_DUAL_WRITE = true`; `LIFE_MEASURES_ENABLED` stays absent. Deploy once. Watch the Deploy Logs; as soon
as `tec-life-service listening` appears, step 2.

**Step 2 — the script (owner, console; its own approval). The 503 window is open.**
- Open the console on the **new** deployment (its replica in the header) and paste §5's script once.
- **On any `STOP` before `sending the apply`, or an `ERR` with no `sending the apply` line:** nothing was applied.
  **Delete both variables at once** (one deploy) — the window ends with that deploy. Then report; investigate with the
  switches closed.
- **On `STOP` after `sending the apply`, or an `ERR` after it:** do not send anything again. Step 3's read-only counts
  say what happened; then §7.

**Step 3 — the check after (owner, console, read-only).** The counts command; §4's second table.

**Step 4 — close `LIFE_MEASURES_BACKFILL` (owner, Railway UI).** Delete the variable; one deploy.
`LIFE_MEASURES_DUAL_WRITE` **stays open** — it is B-1, and the W10 gate counts its days.

**Step 5 — the days after: the gate, with `LIFE_MEASURES_BACKFILL` closed (owner, console, read-only).**
- The admin route `GET …/goal-measures/compare` calls `assertBackfillOn()` first, so **with the backfill switch closed
  it answers 403** (tested, §6). Reopening that switch only to read would also reopen the backfill's write route; it
  is not done.
- **What still runs with it closed:** the hourly comparison. `GoalCompareService.onModuleInit` starts it on
  `LIFE_MEASURES_DUAL_WRITE` alone, and it writes each UTC day's row (tested, §6).
- **How the gate is read:** §5b's script, in the console, once a day. It runs the service's own `gate()` and
  `compareNow()` from `dist/` — the same code the route runs, so no second definition of the gate (P1). `gate()`
  runs inside a `READ ONLY` transaction the script opens; `compareNow()` opens its own, `REPEATABLE READ` and
  `READ ONLY` (§5b shows both). It calls no route; the backfill stays closed.
- **Later, a code change (not in this runbook):** a read-only gate route behind `LIFE_MEASURES_DUAL_WRITE` rather
  than the backfill's switch would separate the two permissions. It would be a tec-core-backend PR under the local-CI
  rule, reviewed on its own. The console read needs no code change.

## 4. Expected answers

**The dry run and the apply — the whole body, exactly** (`apply` is `false`, then `true`; `replica` is the console's
`RAILWAY_REPLICA_ID`). HTTP status `201`.

```json
{"success":true,"data":{"apply":false,"undo":false,"apply_refused":null,"replica":"<RAILWAY_REPLICA_ID>","open_deletion":false,
 "clean_read":{"clean":true,"non_exact":0,"log_mismatch":0,"copy_mismatch":0},"people":2,"migrated":2,"skipped":[],
 "refused":[],"not_clean":[],"made_pi":2,"made_none":6,"target_resynced":[],"left_null":[],"listed":[],"rows_copied":2,
 "rows_already_copied":0,"rows_deleted":0,"goals_reset":0}}
```

These 20 keys of `data` are the route's whole answer on `583f1d88` (read from the built service, §6). `rows_deleted`
and `goals_reset` belong to the undo and are 0 here. The 1 Dec dry run printed 18 of them; it matched on all 18.

**The counts after (step 3):**

| Count | Before | After |
|---|---|---|
| `goals` | 8 | **8** |
| `goals_migrated` | 0 | **8** |
| `measurements` | 0 | **2** |
| `backfill_audits` | 0 | **3** |
| `compare_rows` | 0 | 0 or 1 (§1) |
| `compare_audits` | 0 | 0, or 1 if the comparison ran before the apply |

Any other value: **STOP**. Nothing is corrected on production.

## 5. The script (draft — not to run)

**The token is break-glass.** It is not evidence that the owner holds `admin` through the usual path, where
`tec-auth-service` issues the role. Its conditions are mandatory:
- it is signed inside the node process with the container's own `JWT_SECRET`, lives **120 s**, and is never printed
  or written anywhere;
- its `pi_uid` comes from **identity-service at run time**, read-only (`GET /identity/internal/users/lookup`, which
  never creates a user), and must name the same user as the exact-name lookup (`by-username`);
- identity-service must confirm that the operator (`yas55eR82`) is an **ADMIN** under its canonical `isAdmin` policy
  (`GET …/is-admin`), whether through the bootstrap admin allowlist (`PLATFORM_ADMIN_USERNAMES`) or a persisted
  ADMIN role. This confirms the operator's authority as identity-service defines it; it does not show which of the two
  grants it. If identity-service does not confirm it, the script stops before anything is sent.

**Its order, fail closed:** (1) the secrets, the port, the replica and the deployment id present; (2) the deployed
commit equal to `e2c18874…` (§11: Life's code there is identical to the tested `583f1d88`); (3) the three switches; (4) identity-service, read-only; only then (5) the dry run and
(6) the apply. A failed step prints `STOP` or `ERR` and nothing after it runs. The commit is checked again here, not
only in §5b, because a deploy can land between a check and the run.

The script sends at most two requests to the backfill, both to `localhost`: the dry run, and — only on an exact
match — the apply. Neither is retried.

```bash
node <<'EOF'
(async () => {
  const USERNAME = 'yas55eR82';
  const EXPECTED_SHA = 'e2c18874ea8c7872df0d76aadd8808862875fd43';   // Life's deployed code: identical to the tested 583f1d88 (§11)
  // 1. Preconditions — nothing is sent anywhere unless all hold.
  const missing = ['JWT_SECRET', 'INTERNAL_SECRET', 'PORT', 'RAILWAY_REPLICA_ID', 'RAILWAY_DEPLOYMENT_ID', 'IDENTITY_SERVICE_URL'].filter((k) => !process.env[k]);
  if (missing.length) { console.log('STOP: missing ' + missing.join(', ') + ' - nothing sent'); return; }
  console.log('deployment', process.env.RAILWAY_DEPLOYMENT_ID, 'commit', process.env.RAILWAY_GIT_COMMIT_SHA, 'replica', process.env.RAILWAY_REPLICA_ID);
  if (process.env.RAILWAY_GIT_COMMIT_SHA !== EXPECTED_SHA) { console.log('STOP: commit mismatch (expected ' + EXPECTED_SHA + ') - nothing sent'); return; }
  if (process.env.LIFE_MEASURES_BACKFILL !== 'true' || process.env.LIFE_MEASURES_DUAL_WRITE !== 'true' || process.env.LIFE_MEASURES_ENABLED !== undefined) {
    console.log('STOP: switches must be BACKFILL=true, DUAL_WRITE=true, ENABLED unset - nothing sent'); return;
  }
  // 2. The owner's identity, read-only from identity-service (never creates): pi_uid, the same user by exact name, and the ADMIN role.
  const idBase = process.env.IDENTITY_SERVICE_URL.replace(/\/+$/, '');
  const idGet = async (path) => {
    const res = await fetch(idBase + path, { headers: { 'x-internal-key': process.env.INTERNAL_SECRET, 'x-service-name': 'tec-life-service' }, signal: AbortSignal.timeout(10_000) });
    const j = await res.json().catch(() => null);
    if (!res.ok || !j || j.success !== true || !j.data) throw new Error('identity ' + path.split('?')[0] + ' answered ' + res.status);
    return j.data;
  };
  const look = await idGet('/identity/internal/users/lookup?username=' + encodeURIComponent(USERNAME));
  const exact = await idGet('/identity/internal/users/by-username/' + encodeURIComponent(USERNAME));
  const role = await idGet('/identity/internal/users/is-admin?username=' + encodeURIComponent(USERNAME));
  if (typeof look.pi_user_id !== 'string' || !look.pi_user_id || look.id !== exact.id) { console.log('STOP: the owner\'s identity is not unambiguous - nothing sent'); return; }
  if (role.admin !== true) { console.log('STOP: identity-service did not confirm ' + USERNAME + ' as ADMIN (its isAdmin policy) - nothing sent'); return; }
  console.log('identity: one user, ADMIN in identity-service');
  // 3. The break-glass token: signed here, 120 s, never printed.
  const jwt = require('jsonwebtoken');
  const url = `http://localhost:${process.env.PORT}/identity/life/admin/goal-measures/backfill`;
  const call = async (body) => {
    const token = jwt.sign({ role: 'admin', pi_uid: look.pi_user_id, pi_username: USERNAME }, process.env.JWT_SECRET, { algorithm: 'HS256', expiresIn: 120 });
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'content-type': 'application/json', 'x-internal-key': process.env.INTERNAL_SECRET, authorization: `Bearer ${token}` },
      body: JSON.stringify(body),
      signal: AbortSignal.timeout(60_000),
    });
    const text = await res.text();
    let j = null; try { j = JSON.parse(text); } catch { /* compared below as not JSON */ }
    return { status: res.status, j, text };
  };
  // 4. The whole answer must equal this — every key, no more, no fewer, every value.
  const expected = (apply) => ({ success: true, data: {
    apply, undo: false, apply_refused: null, replica: process.env.RAILWAY_REPLICA_ID, open_deletion: false,
    clean_read: { clean: true, non_exact: 0, log_mismatch: 0, copy_mismatch: 0 },
    people: 2, migrated: 2, skipped: [], refused: [], not_clean: [], made_pi: 2, made_none: 6,
    target_resynced: [], left_null: [], listed: [], rows_copied: 2, rows_already_copied: 0, rows_deleted: 0, goals_reset: 0 } });
  const diff = (want, got, path, out) => {
    if (Array.isArray(want)) {
      if (!Array.isArray(got) || got.length !== want.length) out.push(path + ' = ' + JSON.stringify(got));
      else want.forEach((w, i) => diff(w, got[i], path + '[' + i + ']', out));
    } else if (want !== null && typeof want === 'object') {
      if (got === null || typeof got !== 'object' || Array.isArray(got)) { out.push(path + ' = ' + JSON.stringify(got)); return out; }
      for (const k of Object.keys(want)) if (!(k in got)) out.push(path + '.' + k + ' missing');
      for (const k of Object.keys(got)) if (!(k in want)) out.push(path + '.' + k + ' unexpected');
      for (const k of Object.keys(want)) if (k in got) diff(want[k], got[k], path + '.' + k, out);
    } else if (got !== want) out.push(path + ' = ' + JSON.stringify(got));
    return out;
  };
  const check = (r, apply) => { const p = r.status === 201 ? [] : ['status ' + r.status]; if (r.j === null) p.push('not JSON'); else diff(expected(apply), r.j, 'answer', p); return p; };
  const dry = await call({});
  console.log('DRY RUN status', dry.status); console.log(dry.text);
  const pd = check(dry, false);
  if (pd.length) { console.log('STOP: the dry run differs (' + pd.join('; ') + ') - NO apply sent. Delete both switches now.'); return; }
  console.log('dry run exactly as expected - sending the apply once');
  const ap = await call({ apply: true });
  console.log('APPLY status', ap.status); console.log(ap.text);
  const pa = check(ap, true);
  console.log(pa.length ? 'STOP: the apply answer differs (' + pa.join('; ') + ') - do NOT send anything again; report' : 'APPLY OK - exactly as expected');
})().catch((e) => console.error('ERR', e.message, '- if no "sending the apply" line above, nothing was applied; either way do NOT send anything again; report'));
EOF
```

## 5b. Reading the gate (step 5) — read-only, no switch (v3, 5 Dec)

v3 replaces the read used on 3 Dec (v1, §13.5). The reasons are in §13.6. **sha256 of the block below, byte for byte:
`6a2c4bf3eb10cc66f60cca61b6fff0c6f8fb1de3f7b849a07d9c16f68eea2317`.** The reviewer checks this hash, and that the
deployment id and the connection still match, before it runs. Approving this text is not approval to run it.

```bash
node <<'EOF'
// W10 gate read v3 — read only; no route, no switch, no write. Every check below runs before the first query.
const EXPECTED_SHA = 'e2c18874ea8c7872df0d76aadd8808862875fd43';
const EXPECTED_DEPLOYMENT = '7fe3acad-3951-4956-b216-1f9151e4a9c8';
const EXPECTED_DB = 'tec_life';
const EXPECTED_ROLE = 'tec_life_svc';
(async () => {
  const env = process.env;
  // A URL that does not parse or decode names no database: '' for both, and the check below stops.
  let db = '', role = '';
  try {
    const url = new URL(env.DATABASE_URL);
    db = decodeURIComponent(url.pathname.replace(/^\//, ''));
    role = decodeURIComponent(url.username);
  } catch { db = ''; role = ''; }
  console.log('deployment', env.RAILWAY_DEPLOYMENT_ID, 'commit', env.RAILWAY_GIT_COMMIT_SHA,
    'DUAL_WRITE=[' + (env.LIFE_MEASURES_DUAL_WRITE ?? '') + '] BACKFILL=[' + (env.LIFE_MEASURES_BACKFILL ?? '') + '] MEASURES=[' + (env.LIFE_MEASURES_ENABLED ?? '') + ']',
    'db=[' + db + '] role=[' + role + ']');
  const stops = [];
  if (env.LIFE_MEASURES_DUAL_WRITE !== 'true') stops.push('DUAL_WRITE is not true');
  if (env.LIFE_MEASURES_BACKFILL !== undefined) stops.push('BACKFILL is set');
  if (env.LIFE_MEASURES_ENABLED !== undefined) stops.push('MEASURES is set');
  if (env.RAILWAY_GIT_COMMIT_SHA !== EXPECTED_SHA) stops.push('commit is not ' + EXPECTED_SHA);
  if (env.RAILWAY_DEPLOYMENT_ID !== EXPECTED_DEPLOYMENT) stops.push('deployment is not ' + EXPECTED_DEPLOYMENT);
  if (db !== EXPECTED_DB || role !== EXPECTED_ROLE) stops.push('DATABASE_URL is not ' + EXPECTED_ROLE + '@.../' + EXPECTED_DB);
  if (stops.length) { console.log('STOP: ' + stops.join('; ') + ' - nothing read; report'); process.exitCode = 2; return; }

  // Loaded only after the checks: nothing connects before them.
  const { PrismaClient, Prisma } = require('@prisma/client');
  const { GoalCompareService } = require('./dist/modules/life/goal-compare');
  const p = new PrismaClient();
  try {
    // ONE transaction: REPEATABLE READ (one snapshot for every read) and READ ONLY (the database refuses any write).
    const out = await p.$transaction(async (tx) => {
      await tx.$executeRawUnsafe('SET TRANSACTION READ ONLY');
      // The connection itself, before any Life table: the server's own answer, not the URL's.
      const [who] = await tx.$queryRawUnsafe("SELECT current_database() AS db, current_user AS role, current_setting('transaction_read_only') AS ro, current_setting('transaction_isolation') AS iso");
      if (who.db !== EXPECTED_DB || who.role !== EXPECTED_ROLE || who.ro !== 'on' || who.iso !== 'repeatable read') {
        return { stop: 'connection is ' + who.role + '@' + who.db + ' read_only=' + who.ro + ' isolation=' + who.iso };
      }
      return { who, gate: await new GoalCompareService(tx).gate(new Date()) };
    }, { isolationLevel: Prisma.TransactionIsolationLevel.RepeatableRead });
    if (out.stop) { console.log('STOP: ' + out.stop + ' - gate not read; report'); process.exitCode = 2; return; }
    console.log('connection', JSON.stringify(out.who));
    console.log('gate', JSON.stringify(out.gate));   // counts per day only: no goal id, no user id
  } finally {
    await p.$disconnect();
  }
})().catch((e) => { console.error('ERR', e && e.message ? e.message : String(e), '- no result; report'); process.exitCode = 1; });
EOF
```

**Every check runs before the first query.** Before `@prisma/client` is loaded, the script requires all of:
- `LIFE_MEASURES_DUAL_WRITE=true`;
- `LIFE_MEASURES_BACKFILL` and `LIFE_MEASURES_ENABLED` unset;
- `RAILWAY_GIT_COMMIT_SHA` = `e2c18874…`;
- **`RAILWAY_DEPLOYMENT_ID` = `7fe3acad-…`** — v1 only required one to be present;
- a `DATABASE_URL` that names the role `tec_life_svc` and the database `tec_life` (the placement in `schema.prisma`'s header).

If any is missing, it prints the reason and `STOP … nothing read`. It prints the names it read, never the URL or the
password.

**A later deploy of other code, or a new deployment id, makes it stop.** The constants then change in a reviewed edit,
never by hand on the day.

**One transaction, `REPEATABLE READ` then `READ ONLY`.** Inside it:
1. **Identity first.** The server must answer `current_database() = 'tec_life'`, `current_user = 'tec_life_svc'`,
   `transaction_read_only = on` and `transaction_isolation = repeatable read`. Otherwise: `STOP … gate not read`.
2. **Then `gate()`** (`goal-compare.ts` at `e2c18874`), which makes two `findMany` reads: the `life.goal.backfill.run`
   audit rows, and the last 30 `life_goal_compare_days` rows. It writes nothing.

**`compareNow()` is no longer called.** It read the goals, the π log and the measurements, and could print goal ids;
W10 is decided by `gate()` alone. The output is counts per day only.

**Exit codes:**
- `0` — the gate was read;
- `2` — `STOP`, nothing read (or the gate was not read);
- `1` — `ERR`, no result.

A URL that does not parse or decode is a `STOP`, not an `ERR`.

**Expected:**
1. `deployment 7fe3acad-…`, `commit e2c18874…`, `DUAL_WRITE=[true] BACKFILL=[] MEASURES=[]`, `db=[tec_life] role=[tec_life_svc]`.
2. `connection` with `ro: on` and `iso: repeatable read`.
3. `gate` with `window_start "2026-12-04"`.

A day counts only with `mismatches: 0`, and as a day with π writes only with `copies_in_day > 0`. No π write is made
to fill «3 of 7».

**Every statement the database received from the good run** (PostgreSQL 18.6, `log_statement = all`, the service built
at `e2c18874`; cut at 110 characters):

```
statement: BEGIN
statement: SET TRANSACTION ISOLATION LEVEL REPEATABLE READ
execute s0: SET TRANSACTION READ ONLY
execute s1: SELECT current_database() AS db, current_user AS role, current_setting('transaction_read_only') AS ro, current
execute s2: SELECT "public"."life_audit_logs"."id", "public"."life_audit_logs"."created_at", "public"."life_audit_logs"."m
execute s3: SELECT "public"."life_goal_compare_days"."day", "public"."life_goal_compare_days"."ran_at", "public"."life_goa
statement: COMMIT
```

**Tested locally on 5 Dec, 18 runs:**

| Case | Result |
|---|---|
| Good (×2) | exit 0 |
| Other deployment · no deployment · other commit · `BACKFILL` set · `MEASURES` set · `DUAL_WRITE` not true · other database · other role · no `DATABASE_URL` · not a URL · bad percent-encoding in the database · bad percent-encoding in the role | each `STOP`, exit 2, **0 statements received by the database** |
| Nothing listening · wrong password (scram) · `SELECT` revoked on the days table | each `ERR … - no result`, exit 1; the password never printed |
| The server answers another role than the URL (a default `SET ROLE`) | `STOP … gate not read`, exit 2 |
| Row counts before and after | the same |

What these tests do not show: the production names and the deployment id are expected values, not values read from
Railway. If they differ, v3 stops.

## 6. Tested locally (1 Dec), PostgreSQL 18.6, `main` = `583f1d88`

The built service (`dist/main.js`) against a database migrated to `main` and seeded like production (8 goals, 2
people, 2 with a π target and one log row each, 6 with none). Identity was a local stub that refuses a wrong
`x-internal-key`. Both switches open.

| Case | Result |
|---|---|
| The real run | see **the positive run** below |
| The script pasted again | the dry run differs (`migrated 0, made_pi 0, made_none 0, rows_copied 0, rows_already_copied 2`) → `STOP … NO apply sent` |
| `DUAL_WRITE` unset · `ENABLED` set | `STOP: switches …` — nothing sent |
| No `RAILWAY_DEPLOYMENT_ID` · another commit (`9160f81`) · no commit | `STOP: missing …` / `STOP: commit mismatch …` — a counting listener on identity-service's port received **0** requests |
| The database down (the service answers 500) | `STOP: the dry run differs (status 500; …)` — no apply |
| Identity does not confirm ADMIN | `STOP: identity-service did not confirm … as ADMIN` — nothing sent |
| Identity unreachable | `ERR` before any backfill request |
| The service unreachable | `ERR` on the dry run; no apply |
| An answer with one **extra** key | `STOP (answer.data.surprise unexpected)` |
| An answer with one key **missing** | `STOP (answer.data.clean_read.copy_mismatch missing)` |
| `success: false` | `STOP (answer.success = false)` |
| Not JSON | `STOP (not JSON)` |

**Reading the gate (§5b, step 5):**

| Case | Result |
|---|---|
| §5b's guard: backfill open · dual-write off · no deployment id · another commit | `STOP … nothing read`, each |
| **The gate, step 5** — §5b's script against the same database | `gate` and `now` printed; every table's row count and the compare rows' fingerprint the same before and after |
| §5b's `gate` against the admin route's answer (backfill open, locally) | **identical** JSON |
| The admin compare route with `LIFE_MEASURES_BACKFILL` closed | **403** |
| The hourly comparison with only `LIFE_MEASURES_DUAL_WRITE` open | today's row written after 60 s (`mismatches 0`) |

The four answer cases used a local server that counted the requests it received: **1** each — the apply was never
sent.

**The positive run — the final script (§5), once, against the real service.** A fresh database migrated to
`583f1d88` and seeded as above; the built service (`node dist/main.js`, both switches open) behind a local proxy
that logs every request it forwards; identity-service a stub that logs every request. The log, unedited except that
the two full answer bodies (already in §4's form) are left out:

```
All migrations have been successfully applied.
BEFORE goals=8 migrated=0 measurements=0 backfill_audits=0 audits_all=0 progress=g1:3,g2:0,g3:0,g4:0,g5:1,g6:0,g7:0,g8:0
Nest application successfully started
tec-life-service listening
--- script output
deployment local-deploy commit 583f1d883ec9450d60c84791cb763176c8d43f08 replica local-r1
identity: one user, ADMIN in identity-service
DRY RUN status 201
dry run exactly as expected - sending the apply once
APPLY status 201
APPLY OK - exactly as expected
--- every request to the service (counting proxy)
proxy request 1 POST /identity/life/admin/goal-measures/backfill
proxy request 2 POST /identity/life/admin/goal-measures/backfill
--- every request to identity (stub)
identity request GET /identity/internal/users/lookup
identity request GET /identity/internal/users/by-username/yas55eR82
identity request GET /identity/internal/users/is-admin
identity request POST /identity/internal/users/resolve
resolve e27efdd3-c891-4361-8fa5-5338ada467a9 yas55eR82
AFTER  goals=8 migrated=8 measurements=2 backfill_audits=3 audits_all=3 progress=g1:3,g2:0,g3:0,g4:0,g5:1,g6:0,g7:0,g8:0
audit actions: life.goal.backfill(userA), life.goal.backfill(userB), life.goal.backfill.run(owner-user-id)
```

- `APPLY OK`; **8** goals migrated; **2** measurements; **3** audit rows (one per person, one for the run).
- **Two requests reached the service**, both the backfill: the dry run, then the apply. No other request.
- **Four reached identity-service:** the three read-only lookups the script makes, and the one `resolve` the route
  makes for the actor (cached for the second request).
- Every goal's `progress` is the same before and after.

## 7. Rollback and the undo

- **The dry run is a STOP** (§3 step 2): nothing was applied. Delete both variables at once; production returns to the
  review's §11 state.
- **The apply is a STOP, or something looks wrong after it:** delete `LIFE_MEASURES_DUAL_WRITE` (one deploy) and wait
  for the review. The apply changes no goal's π total, so the app shows the same numbers either way.
- **The undo — allowed while B-1 alone is open, on these conditions (the reviewer):**
  1. `LIFE_MEASURES_DUAL_WRITE` deleted, and its deploy finished;
  2. `LIFE_MEASURES_ENABLED` absent;
  3. no reads built or switched on (B-2 / `LIFE_MEASURES_READS` does not exist on `583f1d88`);
  4. `LIFE_MEASURES_BACKFILL` open; `{ "undo": true }` first — a dry run — and its answer reviewed;
  5. a **separate approval** before `{ "undo": true, "confirm": true }`.

  It deletes every copy carrying `legacy_progress_id` (the backfill's and dual-write's), then sets the goals back to
  NULL; the old log and the totals stay. Tested locally: the dry run answered `rows_deleted 2, goals_reset 8` and kept
  nothing; `confirm` did it, and no goal's `progress` changed.
- **After B-2 is on, the undo is not available** without a new reviewed design.

## 8. Not in this runbook

B-2, `LIFE_MEASURES_ENABLED`, making `MEASUREMENTS` grantable — each later, each its own design and approval.

## 9. Step 0, and the backup evidence (1 Dec, ~17:10–17:25 GMT+2)

**Step 0 — read-only, on deployment `ade4f294`** (owner, console):
`commit=583f1d88…` (the tested code); `DUAL_WRITE=[] BACKFILL=[] MEASURES=[]`; one `node dist/main.js` (PID 72);
`health 200`; PostgreSQL 18.6; `compare_rows 0`, `measurements 0`, `goals_migrated 0`, `backfill_audits 0`,
`compare_audits 0`, `goals 8`; **`progress_rows 2`** (no π step since the dry run, so its answer still holds);
**`last_pi_step 2026-10-10T10:42:43Z`**. The reviewer accepted it.

**What `last_pi_step` means:** no π write has been recorded since 2026-10-10, which indicates low recent use. It
does not guarantee that nobody writes at the moment of the apply: the apply is still scheduled in a low-traffic
window. For W10, the gate's «π writes on 3 of 7 days» will not happen by itself. The reviewer: only **real** use counts — no step is
recorded to pass the gate. If there is none, B-2 stays closed, as designed.

**The reviewer asked for evidence of a restorable backup before step 1.** Read-only, from the owner's screenshots and
the repositories:

| Evidence | Source | Result |
|---|---|---|
| Life's database | `tec-life-service` console: `DATABASE_URL`'s host and name only | `postgres-1e8b.railway.internal`, `tec_life` |
| Which server that is | `pg_database` on it, read-only | `postgres, railway, tec_ai, tec_life, tec_platform` — exactly the five the restore check lists for **`notification-realtime`**, the only server holding `tec_life` |
| The documented placement | tec-core-backend `583f1d88`: `tec-life-service/README.md` (line 11: «`tec_life` on the `notification-realtime` server»; line 16: «the nightly `backup-job` dumps every database on each server, `tec_life` included»); `tec-backup-job/README.md` (line 57: `BACKUP_DB_NOTIFICATION_REALTIME = ${{notification-realtime.DATABASE_URL}}`; line 64: every database on each server is dumped) | the repository states the same chain the console showed |
| The nightly backup | Railway, `backup-job` → Cron Runs | 01:23 UTC nightly; the last on **2026-12-01**, 46 s; every run shown succeeded |
| What it does | `tec-core-backend/tec-backup-job` (README, code) | every database on each of the 9 servers, one `REPEATABLE READ` snapshot with exact row counts, AES-256-GCM, on Cloudflare R2 (outside Railway); 14 daily + 8 weekly kept |
| A real restore | GitHub Actions «Backup restore check», run of **2026-11-10**, success (log read) | backup of 2026-11-10 restored into a scratch PostgreSQL 18; **`tec_life`: `ok`, 15 tables, 232 rows, no problems**. Earlier runs 10-12, 10-16, 11-03 also succeeded |

**Limits, stated:**
- The last verified restore is 3 weeks old; the nights since succeeded but were not restored.
- The next scheduled restore check (12-03) will not run: GitHub Actions is locked (billing).
- The goals' data (`life_goals`, `life_goal_progress`) has not changed since 10-10, before the verified backup.
- `backup-job` has no console between runs (a cron), so its host was not printed; the server was matched by its
  databases instead.

**The reviewer's decision on this evidence:** step 0 accepted; the link from `tec_life` to the backup accepted. **Not
sufficient for step 1.** The backup job's own rule is that a backup counts only once a restore from it has passed;
the nightly runs since 11-10 show the job runs, not that those backups restore. **Before step 1, required:**
1. a manual `backup-job` **Run now** (on the owner's approval) for a fresh backup;
2. evidence that this backup contains `tec_life`;
3. a restore of **that same backup** into a scratch PostgreSQL 18 — exact row counts, no problems — by the restore
   check's own mechanism. With GitHub Actions locked, it may run elsewhere, provided it never connects to a
   production database.

Production Apply (step 1) is **not approved**. Nothing was changed on production.

## 10. The restore check's scratch guard — merged (1 Dec)

**Why.** The reviewer chose path B for the restore test: a separate, isolated Railway project with its own scratch
PostgreSQL. A remote host needs `RESTORE_ALLOW_REMOTE=1`, which skips `scratchAllowed()`'s host check, and the check
creates databases and restores whole dumps. The reviewer required an explicit guard before any such run.

**Merged:** tec-core-backend **#564** (`c00d60e`, merge `e2c1887`), `tec-backup-job` only — `backup.ts`, the layout
and retention unchanged. Six review rounds:

| Round | The reviewer's finding | The fix |
|---|---|---|
| 1 | — (the guard: refuse a scratch server holding any table, before anything is read or created) | `scratchNotEmpty()`, first in `restoreCheck()` |
| 2 | `listDatabases()` skips `datallowconn = false` | the guard lists every non-template database itself; one it cannot open refuses |
| 3 | «empty» counted tables only | any user relation: `r`, `p`, `f`, `m`, `v`, `S` |
| 4 | `tec_restore_check_*` skipped by name, then DROPped by the restore; the `pg_` pattern unclear | nothing skipped by name; `NOT LIKE 'pg!_%' ESCAPE '!'` (the old `'pg\_%'` behaved the same — shown on the server) |
| 5 | a database of the restore's name holding a function or type passed the guard and was dropped | the restore drops **only what it created**: an existing name is refused, empty or not; `CREATE` only when free; cleanup only if `created` |
| 6 | the name checked after the download; ownership on a shared server | the name checked before the download and again before `CREATE`; the scratch server is **dedicated** to the run (README) |

**Verified locally** (GitHub Actions locked): type-check, lint, build; jest **39/39** against two throwaway
PostgreSQL 16 servers (`pg_dump` 18 could not be installed here); **12 mutations**, each failing at least one test
(M1–M11, then M10–M12 after the last change).

**Condition from the reviewer:** the scratch server is not reused for concurrent restores or by other clients without
redesigning ownership (an OID check).

**After the merge (owner's screenshots, 1 Dec ~20:02 GMT+2):** both `backup-job` **and `tec-life-service`**
redeployed on «Merge pull request #564» — Life has no watch path limited to its folder. Consequences:
- **The code Life runs did not change:** `git diff 583f1d88 e2c18874 -- tec-life-service shared package.json
  package-lock.json` is **empty**; the merge touched `tec-backup-job` only.
- **The runbook's guards stopped** (until §11): §5 and §5b required `RAILWAY_GIT_COMMIT_SHA = 583f1d88…`; Life now runs
  `e2c1887…`. They answer `STOP: commit mismatch` and send nothing — fail closed, as designed. `EXPECTED_SHA` is
  changed only in a reviewed change, never by hand on the day.
- **The read-only check of the new deployment `a05b5a99`** (owner, 20:10–20:11 GMT+2):
  `commit=e2c18874ea8c7872df0d76aadd8808862875fd43`, `deployment=a05b5a99-d194-4c66-85d9-b0dadc794f01`, replica
  `1c3a44b2-850a-4427-9ead-0a2206b06fbe`; `DUAL_WRITE=[] BACKFILL=[] MEASURES=[]`; one `node dist/main.js` (PID 72),
  its wrapper PID 14; `health 200`; `compare_rows 0`, `measurements 0`, `goals_migrated 0`, `backfill_audits 0`,
  `compare_audits 0`, `goals 8`, `progress_rows 2`; `@level:error` → «No logs found for this filter». **Unchanged.**

**Next:** tonight's backup (2026-12-02, 01:23 UTC); the restore test in the isolated project (its steps reviewed
first); then the decision on step 1. No production change; Production Apply not approved.

## 11. `EXPECTED_SHA` moved to `e2c18874` (1 Dec)

**Why.** Merging tec-core-backend #564 redeployed `tec-life-service` at `e2c18874ea8c7872df0d76aadd8808862875fd43`
(§10). §5 and §5b required `583f1d883ec9450d60c84791cb763176c8d43f08`, so both stopped with `commit mismatch`.

**Why it is safe to move.** The guard pins *the code that was tested*; that code did not change:
- `git diff 583f1d88 e2c18874 -- tec-life-service shared package.json package-lock.json` is **empty**. The merge
  changed `tec-backup-job/` only (4 files, +268 −14). `tec-life-service` takes nothing from outside its folder (its
  Dockerfile copies `package*.json`, `prisma/`, `scripts/` and its own tree; no `../shared` import).
- So the built service at `e2c18874` is the one §6 tested at `583f1d88`; §6's records keep `583f1d88` — the code the
  tests ran on.
- The read-only check of the new deployment `a05b5a99` (§10) found everything unchanged.

**The change:** `EXPECTED_SHA` in §5 and §5b, and the text that names it. Nothing else in either script changed. The
guard still stops on any other commit — including a later Life deploy — until a reviewed change moves it again.

**Tested locally** with the edited scripts: `RAILWAY_GIT_COMMIT_SHA=583f1d88…` → `STOP: commit mismatch` (apply) /
`STOP … nothing read` (gate); `=e2c18874…` → past the guard to the next step (the apply script to its identity-service read, the gate script to its database read — both pointed at nothing locally, so they ended there with `ERR`, nothing sent).

**Railway, the owner's change:** `tec-life-service` → Watch Paths `/tec-life-service/**`, so a merge elsewhere in the
repository no longer redeploys Life (and no longer moves its commit).

**Review status of §11:** merged (KB #273, `15b04d2`) on the owner's word before the reviewer's review; **reviewed
and passed on 3 Dec** (§12.4, G1). Passing the review is not an approval to run either script.

## 12. Readiness review after the restore test (3 Dec) — for the reviewer, approves nothing

> Truth State: **[Current State]** for the evidence, **[Planned State]** for the gates · Governance State:
> **[Draft]** — written for the reviewer's review of this runbook; **Production Apply (step 1) is not approved**, and
> every `LIFE_MEASURES_*` switch stays closed. Last verified: 2026-12-03.

### 12.1 §9's backup condition — met

| §9 asked | What was done | Evidence |
|---|---|---|
| 1. a fresh backup — by a manual **Run now** | **Replaced by the reviewer's decision (2 Dec):** the nightly run instead, because a same-day Run now would overwrite `daily/<date>/` and its manifest | `BACKUP_RESTORE_TEST_ISOLATED_RAILWAY_2026-12-02.md` §1 |
| 2. that backup contains `tec_life` | `daily/2026-12-02/notification-realtime/tec_life.dump.enc`, 178.23 kB, 01:28:07 UTC; `manifest.json` present; the run `failures: []` | restore document §6 |
| 3. a restore of **that same backup** into a scratch PostgreSQL 18 — exact row counts, no problems — by the restore check's own mechanism, never connected to production | `restore-check.js` on `e2c18874`, isolated Railway project, PostgreSQL 18.7: `backupDate 2026-12-02`, `ok: true`, 26/26 databases; **`tec_life` 20 tables (= the count read from production, Step B2) / 379 rows, no problems**; then the project and its token deleted | restore document §8 (Step D passed — the reviewer, with procedural exceptions in Step C) |

**What it does not prove:** that a backup taken later restores (the mechanism is proven, not every night), nor
anything about Analytics' Supabase database, which is **not backed up** (`BACKUP_DB_SUPABASE` unset — a separate
open item, not a gate here: this apply touches `tec_life` only).

### 12.2 What still stands between the runbook and step 1 — the gates

| # | Gate | State on 3 Dec |
|---|---|---|
| G1 | **The reviewer's review of §11 and of the scripts in §5 / §5b** at `EXPECTED_SHA = e2c18874…` | **Passed** (3 Dec, §12.4) — not an approval to run |
| G2 | Life runs the tested code | `tec-life-service`'s active deployment is «Merge pull request #564» = `e2c18874` (2 Dec, deployments `a05b5a99` → `ca5a2591`, the same commit; Watch Paths now `/tec-life-service/**`). The script re-checks `RAILWAY_GIT_COMMIT_SHA` at run time and stops on any other |
| G3 | Step 0 **on the day** | To be re-run then: every switch `[]`, one process, `health 200`, `goals 8`, `progress_rows 2`, every other count 0. Any other value changes §4's expected body: STOP and review |
| G4 | The backup **on the day** | **Accepted with conditions** (3 Dec, §12.4) — no new restore test if all six conditions hold |
| G5 | The way back | §7's undo (its conditions unchanged) — and, now proven, a restore of the night's `tec_life` dump |
| G6 | The 503 window | A low-traffic time; `last_pi_step` was 2026-10-10 (§9) |
| G7 | Its own approval | Step 1 and step 2 each need the reviewer's explicit word; this review gives neither |

### 12.3 After the apply — unchanged

W10's gate counts **real** π use only (§9); if there is none, B-2 stays closed. `LIFE_MEASURES_ENABLED`, B-2 and
`MEASUREMENTS` stay out of this runbook (§8).

### 12.4 The reviewer's decisions (3 Dec)

**G1 — passed.** The reviewer read §11 and the full scripts of §5 and §5b at `e2c18874`, against `LifeController`,
`IdentityClient` and `GoalCompareService` in that code:
- **§11:** moving `EXPECTED_SHA` from `583f1d88` to `e2c18874` is justified (#564 touched `tec-backup-job` only; the
  Life scope and the shared files unchanged; production runs `e2c18874`; both guards refuse any other commit) — on
  condition it is checked again on the day.
- **§5 (apply):** fail closed — secrets and environment first; `RAILWAY_GIT_COMMIT_SHA`; the three switches
  (`BACKFILL=true`, `DUAL_WRITE=true`, `ENABLED` absent); the operator's identity and ADMIN through identity-service;
  the break-glass token signed in-process, 120 s, never printed; the dry run first; the whole answer compared, keys
  and values; the apply only on an exact match.
- **§5b (the W10 gate):** the guard before any query; any other deployment or SHA refused; `DUAL_WRITE=true` with
  `BACKFILL` and `MEASURES` closed; `gate()` in a `READ ONLY` transaction, `compareNow()` in `REPEATABLE READ READ
  ONLY`; the backfill route is not reopened to read the gate.

**G4 — accepted with conditions.** No new restore test on the day of the apply, **provided all of these hold**:
1. that day's nightly backup is `SUCCESS`;
2. its log shows `failures: []`;
3. `notification-realtime/tec_life.dump.enc` exists and is not empty;
4. `manifest.json` exists;
5. its `backupDate` is the date of the backup being checked;
6. step 0 shows the goals' data unchanged: `goals = 8`, `progress_rows = 2`, `last_pi_step` still
   `2026-10-10T10:42:43Z`, every switch closed, every other count 0.

Why no new restore: the restore mechanism was proven on the 2 Dec backup, and this apply's way back is §7's undo, not
a full restore of production. **Recorded limit:** that night's backup will be a backup that **succeeded and exists —
not a restore-verified one**; the two are not to be confused. **If any of the six fails, the decision to run stops
and is reviewed again.**

**Where the gates stand:** G1 passed · G2 matches today, re-checked on the day · G3 on the day · G4 policy set ·
G5 documented · G6 a quiet time to be chosen · **G7: neither step 1 nor step 2 is approved** — each needs its own
explicit word. No `LIFE_MEASURES_*` switch is opened, nothing changes on Railway, neither script runs.

## 13. Steps 1–4 — carried out (3 Dec 2026)

> Truth State: **[Current State]** · Verification: **[Runtime Verified]** from the owner's screenshots (Railway
> Variables, Deployments, Deploy Logs, Console). Last verified: 2026-12-03.

### 13.1 The day's checks (read-only, before step 1)

| Check | Evidence | The reviewer |
|---|---|---|
| G4 — the 3 Dec backup | Cron Run 01:23 UTC, 46 s; `backup: complete date: 2026-12-03 databases: 26 bytes: 1707375 failures: []`; R2 `daily/2026-12-03/` with `manifest.json` 14.39 kB and `notification-realtime/tec_life.dump.enc` 178.23 kB | met (a backup that exists, not one restore-verified) |
| G6 — a quiet time | `tec-life-service` Metrics, last day: CPU ≈ 0, memory ≈ 100 MB, four small network peaks matching Console sessions (a clue, not proof); no π write since 2026-10-10 | met, on the evidence available |
| G2 + G3 — step 0 | 01:33 UTC (early) and **04:05 UTC** (06:05 Cairo — 20 min after the agreed 05:45; accepted by the reviewer): commit `e2c18874`, deployment `fbda73f9-27ff-49c3-90b2-3f538f2098ea`, the same PIDs 14/72 both times, `health 200`, every switch `[]`, `goals 8`, `progress_rows 2`, `last_pi_step 2026-10-10T10:42:43.499Z`, every other count 0 | met |

### 13.2 What ran

| UTC | Step | Evidence |
|---|---|---|
| ~04:42 | **Step 1** — `LIFE_MEASURES_BACKFILL=true` and `LIFE_MEASURES_DUAL_WRITE=true` added (13 service variables; `LIFE_MEASURES_ENABLED` absent); one deploy | deployment `6b5158b6-d221-4d4d-82d0-e0ec4ff75c34`, «Deployment successful» |
| 04:43:48 | `tec-life-service listening` — **the 503 window opens** | Deploy Logs |
| 04:44:48 | the first comparison: `8 mismatched goal(s) of 0 (0 rows)` and one `life.goal.compare.mismatch` audit row — **expected before the apply** (§1) | Deploy Logs; audit |
| **04:47:11** | **Step 2 — the apply, once**: `life.goal.backfill` ×2 (.300, .307) and `life.goal.backfill.run` (.311) — **the 503 window closes** (the goals no longer NULL): about **3½ minutes** | the audit log |
| 04:47 | a **second** run of §5's script (pasted twice): its dry run answered `migrated 0, made_pi 0, made_none 0, rows_copied 0, rows_already_copied 2` → `STOP … NO apply sent`. **Nothing written.** Its printed advice «Delete both switches now» was **not** followed — it assumes nothing was applied; closing `DUAL_WRITE` after the apply would have broken B-1 | Console, replica `bb804453-6979-4cc8-b31e-353d17337ac5` |
| 06:06 | **Step 3 — the counts** (read-only): `goals 8`, `goals_migrated 8`, `measurements 2`, `backfill_audits 3`, `compare_rows 1`, `compare_audits 1`, `progress_rows 2` — **exactly §4's «after»** (`compare_audits 1`: the comparison ran before the apply). Three backfill audit rows, not six: **one** apply | Console |
| ~06:14 | **Step 4** — `LIFE_MEASURES_BACKFILL` deleted (12 service variables, `LIFE_MEASURES_DUAL_WRITE` kept); one deploy | deployment `7fe3acad-3951-4956-b216-1f9151e4a9c8`, replica `0f68fa35-8170-4c17-86c6-ad77c93f84cb` |
| ~06:15 | the check after: commit `e2c18874`, `DUAL_WRITE=[true] BACKFILL=[] MEASURES=[]`, one `node dist/main.js` (PID 72; wrapper 14), `health 200`, `measurements 2`, `goals_migrated 8`, `backfill_audits 3`, `goals 8`, `progress_rows 2` | Console |

### 13.3 Procedural exceptions — recorded as they happened

1. **Step 1 deployed without the Details screenshot** of the staged changes being reviewed first.
2. **§5's script was pasted twice.** The first run applied once; the second stopped at `rows_already_copied: 2` and sent
   no apply — the script's design (the whole answer compared) held.
3. **No screenshot of the first run's `APPLY OK - exactly as expected`** is available; the apply is evidenced by the
   audit rows and the counts, not by that line.
4. **Step 4 deployed before the reviewer's answer** to the Variables screenshot; that screenshot had already shown
   `LIFE_MEASURES_DUAL_WRITE` kept and `LIFE_MEASURES_BACKFILL` removed.

### 13.4 Where it stands

- `LIFE_MEASURES_DUAL_WRITE` **open** (B-1): π writes write both logs; the hourly comparison runs.
- `LIFE_MEASURES_BACKFILL` closed; `LIFE_MEASURES_ENABLED` absent.
- **Step 5 — the gate:** §5b once a day from 4 Dec. This item records the 3 Dec read (v1): its guard required
  `RAILWAY_DEPLOYMENT_ID` to be **present**, the commit `e2c18874…` and the switches; it did not pin **which**
  deployment. Since 5 Dec, §5b is v3, which pins the deployment id and the database (§13.6).
  W10 needs 7 clean UTC days with **real** π writes on 3 of them (§9); none is recorded to pass it. If there is no real
  use, B-2 stays closed, as designed.
- Not approved: `LIFE_MEASURES_ENABLED`, B-2, `MEASUREMENTS` (§8) — each its own design and approval.

### 13.5 The first §5b read — diagnostic, not a W10 day (3 Dec, 07:02 UTC)

**Procedural exception:** run at 09:02 Cairo **before the reviewer had reviewed the script** sent for it (§5b on
`main` at `e71064e`, sha256 `20b97322…6beb7`, identical to the one tested in §6). Read-only; nothing changed. The
result below is the owner's Console screenshot, reported by this session; the reviewer did not run it.

- First line: deployment `7fe3acad-3951-4956-b216-1f9151e4a9c8` (the last known one), commit `e2c18874…`,
  `DUAL_WRITE=[true] BACKFILL=[] MEASURES=[]`.
- **`now`: `{"goals":2,"rows":2,"copies_in_day":0,"mismatches":0,"mismatched":[]}`** — B-1 consistent after the apply.
  `goals` is **2**, not 8: the comparison covers the goals measured in **π** (2 after the backfill); the 6 set to
  `NONE` have no π log and are outside it. `rows 2` = the two copied π rows.
- **`gate`:** `met false`, `window_start "2026-12-04"`, `streak_days 0`, `active_days 0`, `latest_mismatches 8`,
  `days: [{2026-12-03, goals 0, rows 0, copies_in_day 0, mismatches 8}]`. The 8 is 3 Dec's row, written **once** at
  04:44 by `runDay()` before the apply, when all 8 goals were NULL; it is not rewritten and lies before the window.

**Not counted in W10.** The first W10 day is 4 Dec UTC, read on 5 Dec. No π write is made to meet «3 of 7»: if there
is no real use, B-2 stays closed. `LIFE_MEASURES_ENABLED`, B-2 and `MEASUREMENTS` remain not approved.

### 13.6 §5b replaced by v3 — the review of the gate read (5 Dec)

- **v1**, the read used on 3 Dec (§13.5): sha256 `20b97322…6beb7`.
  - The reviewer's decision: **Changes Requested.**
  - The blocking point: the deployment id was only checked to be present, so a new deployment would have been read.
  - Also: `gate()` ran without `REPEATABLE READ`; `compareNow()` read more than W10 needs, and could print goal ids; nothing checked which database the connection reached.
- **v2** (`a88d49d0…ae114`) fixed those four points.
  - The decision: **Changes Requested** again.
  - The cause: an unexpected error ended with exit 0, and a badly encoded URL was an `ERR` instead of a `STOP`.
- **v3** (`6a2c4bf3…2317`) changes only the error path.
  - The reviewer **approved submitting it for review** in this change.
  - Approving this change does not approve running it.
- **4 Dec's read has not run.** The W10 count does not move until v3 is merged and the reviewer approves a run.

