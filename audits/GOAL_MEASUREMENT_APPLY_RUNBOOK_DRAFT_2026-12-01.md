# Goal measurement — the apply runbook (DRAFT, 1 Dec 2026)

> Truth State: **[Planned State]** · Governance State: **[Draft]** — written for the owner's reviewer; **nothing here
> is approved to run.** · Verification: **[Code Verified]** locally (§6) on PostgreSQL 18.6, production's version.
> Follows `GOAL_MEASUREMENT_PRE_SWITCH_REVIEW_2026-12-01.md` (the review), §3, §3b, §10 and §11.

**Waits on:** the reviewer's acceptance of the review's §10 — `201` in place of `200`, and the in-process admin token.
This draft uses both.

## 1. What the apply does, and what it costs

- **The apply:** the backfill with `{ "apply": true }`, once. It sets each of the 8 goals to `PI` (2) or `NONE` (6),
  copies the 2 π log rows into `life_goal_measurements`, and writes 3 audit rows: one `life.goal.backfill` per person
  changed (2), and one `life.goal.backfill.run`.
- **Why `LIFE_MEASURES_DUAL_WRITE` opens with it** (review §3, order (b)): once goals carry a measure, π writes must
  write both logs, or the next K4 check finds the copies out of step.
- **The cost — the 503 window** (review §3): with dual-write open, a π tap or a π target change on a goal still NULL
  answers 503. All 8 goals are NULL until the apply. The window runs from the new container taking traffic to the
  apply's answer.
- **The comparison's first row:** its first run is about 60 s after the start. If it runs before the apply, today's
  row records `mismatches = 8` and a `life.goal.compare.mismatch` audit row; after it, `mismatches = 0`. Either is the
  comparison working. The W10 window starts the day after the apply.

## 2. Two decisions for the reviewer

**D1 — one redeploy for both switches (proposed).** Set `LIFE_MEASURES_BACKFILL=true` and
`LIFE_MEASURES_DUAL_WRITE=true` together, one deploy, then the dry run and the apply seconds apart.
- **Why:** while dual-write is open and the goals are NULL, every π write answers 503. So nothing can change the π
  data between the dry run and the apply: the dry run's answer still holds when the apply is sent.
- **Against the alternative** (BACKFILL alone, a dry run, then DUAL_WRITE with a second redeploy, then the apply): two
  redeploys, and a gap in which a tap can change what the dry run saw.

**D2 — one script: the dry run, then the apply only if the dry run is exact (proposed).** The script compares every
field of the dry run with §4's table. **Only on an exact match** does it send `{ "apply": true }`, once. On any
difference it prints `STOP` and sends nothing more.
- **Why:** it keeps the window to seconds, and it takes the reading of the dry run out of the hands of a person
  reading a phone screen under time pressure.
- **What it gives up:** no human looks at the dry run before the apply. The comparison is strict, to every field, so
  this is the same rule as review §8 («any other value is a STOP»), applied by code.

If the reviewer prefers a person between the two, the script splits in two, and the window grows by that reading.

## 3. The steps (each its own approval)

**Step 0 — on the day, before anything (owner, read-only).**
- A quiet time of day.
- The counts command (review §9 step 2): every count 0, `goals 8`, every switch `[]`.
- GitHub Actions is still locked; this runbook changes no code, so the local-CI rule is not triggered.

**Step 1 — both switches, one deploy (owner, Railway UI).**
- Variables: add `LIFE_MEASURES_BACKFILL = true` and `LIFE_MEASURES_DUAL_WRITE = true`. `LIFE_MEASURES_ENABLED` stays
  absent. Deploy once.
- Watch the Deploy Logs. **As soon as `tec-life-service listening` appears, go to step 2.**

**Step 2 — the script (owner, console; needs its own approval). The 503 window is open now.**
- Open the console **after** the new deployment is ACTIVE; its replica must be the new one.
- Paste §5's script once. It checks the switches and the replica itself before sending anything.

**Step 3 — the check after (owner, console, read-only).** The counts command again. Expected (§4).

**Step 4 — close `LIFE_MEASURES_BACKFILL` (owner, Railway UI).** Delete the variable; one more deploy.
`LIFE_MEASURES_DUAL_WRITE` **stays open**: it is B-1, and the W10 gate counts its days.

**Step 5 — the next day and after:** the compare route, read-only, each day; the gate (7 clean UTC days, π writes on 3).

## 4. Expected answers

**The dry run (exactly as on 1 Dec, review §10), and then the apply (the same, with `apply: true`):**

| Field | Value |
|---|---|
| `status` | `201` |
| `apply` | `false` (dry run) · `true` (apply) |
| `undo` · `apply_refused` · `open_deletion` | `false` · `null` · `false` |
| `replica` | the console's `RAILWAY_REPLICA_ID` |
| `clean_read` | `{ clean: true, non_exact: 0, log_mismatch: 0, copy_mismatch: 0 }` |
| `people` · `migrated` | `2` · `2` |
| `made_pi` · `made_none` | `2` · `6` |
| `rows_copied` · `rows_already_copied` | `2` · `0` |
| the six lists | `[]` |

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

The token is the review's §10 method: signed in the process with the container's `JWT_SECRET`, 120 s, the owner's
exact `pi_uid` (read from identity-service on 1 Dec). It is never printed.

```bash
node <<'EOF'
(async () => {
  const PI_UID = 'e27efdd3-c891-4361-8fa5-5338ada467a9';
  const missing = ['JWT_SECRET', 'INTERNAL_SECRET', 'PORT', 'RAILWAY_REPLICA_ID'].filter((k) => !process.env[k]);
  if (missing.length) { console.log('STOP: missing ' + missing.join(', ') + ' - nothing sent'); return; }
  if (process.env.LIFE_MEASURES_BACKFILL !== 'true' || process.env.LIFE_MEASURES_DUAL_WRITE !== 'true' || process.env.LIFE_MEASURES_ENABLED) {
    console.log('STOP: switches must be BACKFILL=true, DUAL_WRITE=true, ENABLED unset - nothing sent'); return;
  }
  const jwt = require('jsonwebtoken');
  const url = `http://localhost:${process.env.PORT}/identity/life/admin/goal-measures/backfill`;
  const call = async (body) => {
    const token = jwt.sign({ role: 'admin', pi_uid: PI_UID, pi_username: 'yas55eR82' }, process.env.JWT_SECRET, { algorithm: 'HS256', expiresIn: 120 });
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'content-type': 'application/json', 'x-internal-key': process.env.INTERNAL_SECRET, authorization: `Bearer ${token}` },
      body: JSON.stringify(body),
      signal: AbortSignal.timeout(60_000),
    });
    const j = await res.json().catch(() => ({}));
    return { status: res.status, d: j.data ?? {}, err: res.ok ? null : (j.error ?? j.message ?? j) };
  };
  const keys = ['apply', 'undo', 'apply_refused', 'replica', 'open_deletion', 'clean_read', 'people', 'migrated', 'made_pi',
    'made_none', 'rows_copied', 'rows_already_copied', 'target_resynced', 'not_clean', 'left_null', 'listed', 'refused', 'skipped'];
  const show = (name, r) => { console.log(name, 'status', r.status); console.log(JSON.stringify(Object.fromEntries(keys.map((k) => [k, r.d[k]])))); if (r.err) console.log('error', JSON.stringify(r.err)); };
  const problems = (r, apply) => {
    const p = [];
    const d = r.d, c = d.clean_read ?? {};
    if (r.status !== 201) p.push('status ' + r.status);
    if (d.apply !== apply) p.push('apply ' + d.apply);
    if (d.undo !== false) p.push('undo ' + d.undo);
    if (d.apply_refused !== null) p.push('apply_refused ' + d.apply_refused);
    if (d.open_deletion !== false) p.push('open_deletion ' + d.open_deletion);
    if (d.replica !== process.env.RAILWAY_REPLICA_ID) p.push('replica ' + d.replica);
    if (!(c.clean === true && c.non_exact === 0 && c.log_mismatch === 0 && c.copy_mismatch === 0)) p.push('clean_read ' + JSON.stringify(c));
    for (const [k, v] of [['people', 2], ['migrated', 2], ['made_pi', 2], ['made_none', 6], ['rows_copied', 2], ['rows_already_copied', 0]]) if (d[k] !== v) p.push(k + ' ' + d[k]);
    for (const k of ['target_resynced', 'not_clean', 'left_null', 'listed', 'refused', 'skipped']) if (!Array.isArray(d[k]) || d[k].length) p.push(k + ' ' + JSON.stringify(d[k]));
    return p;
  };
  const dry = await call({});
  show('DRY RUN', dry);
  const pd = problems(dry, false);
  if (pd.length) { console.log('STOP: the dry run differs (' + pd.join('; ') + ') - NO apply sent'); return; }
  console.log('dry run as expected - sending the apply once');
  const ap = await call({ apply: true });
  show('APPLY', ap);
  const pa = problems(ap, true);
  console.log(pa.length ? 'STOP: the apply answer differs (' + pa.join('; ') + ') - do NOT send anything again; report' : 'APPLY OK - as expected');
})().catch((e) => console.error('ERR', e.message, '- do NOT send anything again; report'));
EOF
```

**No retry anywhere.** A dry run that throws (a timeout, a refused connection) ends the script before the apply. An
apply that throws may still have finished on the server: the message says not to send anything again, and step 3's
read-only counts say what happened. A second apply would be harmless (B2: idempotent, `rows_already_copied`) but it
still needs the owner's word.

## 6. Tested locally (1 Dec), PostgreSQL 18.6, `main` = `583f1d88`

The built service (`dist/main.js`) ran against an empty database migrated to `main`, seeded like production: 8 goals
for 2 people, 2 with a π target and one log row each, 6 with no target and no log. Identity was a local stub. Both
switches open, as step 1 sets them.
- **The script:** the dry run answered §4's table, `status 201`; the apply was sent once and answered the same with
  `apply: true`; it printed `APPLY OK`.
- **The counts after:** `goals_migrated 8`, `measurements 2`, `backfill_audits 3`.
- **A second run of the script:** the dry run now answered `migrated 0, made_pi 0, made_none 0, rows_copied 0,
  rows_already_copied 2`; it printed `STOP … NO apply sent`. A repeated paste cannot apply twice.
- **The guards:** without `RAILWAY_REPLICA_ID` it printed `STOP: missing …` and sent nothing.
- **The comparison,** 60 s after the start: one row for the day, `mismatches 0`, no mismatch audit (the apply came
  first).
- **The undo, for §7:** `{undo:true}` answered `rows_deleted 2, goals_reset 8` and kept nothing; with `confirm` it
  removed both copies and reset the 8 goals to NULL; every goal's `progress` unchanged.

## 7. Rollback

- **The dry run is a STOP:** nothing was applied. Delete both variables (one deploy); production is back in the
  review's §11 state, and the 503 window ends with that deploy.
- **The apply's answer is a STOP, or something looks wrong after it:** delete `LIFE_MEASURES_DUAL_WRITE` (one deploy)
  and wait for the review. The apply does not change any goal's π total, so the app shows the same numbers either way.
- **To undo the apply:** with `LIFE_MEASURES_DUAL_WRITE` **closed** first (one deploy) and `LIFE_MEASURES_BACKFILL`
  open, `{ "undo": true }` (a dry run), then `{ "undo": true, "confirm": true }`. It deletes every copy (the
  backfill's and dual-write's: both carry `legacy_progress_id`), then sets the goals back to NULL. The old log and
  the totals stay.
- **An open question for the reviewer:** the backfill design (§5) limits the undo to «before Backend B». Reads
  (`LIFE_MEASURES_READS`, B-2) are not built, so nothing reads the copies yet — the undo has no effect on any person.
  Does the reviewer accept that the undo stays available while B-1 alone is open?

## 8. Not in this runbook

B-2, `LIFE_MEASURES_ENABLED`, making `MEASUREMENTS` grantable — each later, each its own design and approval.
