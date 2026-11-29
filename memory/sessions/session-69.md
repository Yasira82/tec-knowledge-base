# Session 69 — Life Intelligence starts: the Observation Contract (C0) and the budget in «Me» (A1), verified on the owner's phone (28–29 Nov 2026)

> Truth State: **[Current State]** for what is merged and deployed (§1–§3) · **[Planned State]** for §5.
> Verification: **[Code Verified]** — type-check, lint, Vitest and the Playwright e2e run locally on every PR
> (GitHub Actions does not start for this account; CodeQL was not run) · **[Runtime Verified]** for A1 — the
> owner read, added and removed a cap in production in Pi Browser on Android (29 Nov), and the Vercel
> deployment of each merge was READY with no runtime errors in the following window.
> Follows [session 68](session-68.md). Plan of record: `audits/LIFE_INTELLIGENCE_IMPLEMENTATION_PLAN_2026-11-28.md`.

## 1. What shipped — Tec-Life, merged to `main` with merge commits, one approval per PR

| PR | Merge | What |
|---|---|---|
| #135 | `adbab62` | **C0 — the Observation Contract** (`src/lib/life/observation.ts`): every observation carries its `source_records`, `period`, `method` (a key in a closed list, its definition in plain words), `evidence_count` (independent days, computed — never passed in), `evidence_status` (`insufficient` / `preliminary`, no numeric confidence), `generated_at`, `review_at` (7 days; none for Memory). The comparison groups are **derived from the records' dates** and only the method's own groups are accepted; the minimum is fixed at **5 valid days per group** |
| #137 | `92bafd7` | The budget and cash-flow BFF call a reading complete only when it is: payment history is complete only when `pagination.hasNext === false`; a skipped row → 502; seller payouts are always `partial` at the 200-row read cap (commerce orders by `created_at`, the month counts by `sent_at`); timestamps strict ISO 8601 |
| #138 | `05080dc` | The budget BFF reads the caps strictly (`readCaps`): a malformed list is an unread budget (502), never an empty one. identity sends `String(Prisma.Decimal)`, which prints `"1e-8"` for a tiny cap — read exactly by `plainDecimal` |
| #136 | `ae450e4` | **A1 — the budget in «أنا / Me»**, between «رحلتي» and «الخصوصية». Existing route and data only. What it shows is read strictly (`budget-view.ts`): one item of the wrong shape → unread with a retry, never «no caps»; a spend, bar, «left», «over» or «spent with no cap» only when the month was read completely; «over the cap by Nπ» in words, computed from the exact decimals; the cap sent as the exact decimal typed. 12 languages |
| #139 | `1c843c8` | Display fixes the owner found on the phone: «spent with no cap» was one RTL sentence and the browser joined Latin names into one block — **amounts showed beside the wrong apps** (Connection showed Assets' 12π). Each app and amount is now its own direction-isolated chip (`<bdi>`). Pace and the Pro goal insights (reused from the current design) now show Arabic digits on Arabic screens — in both designs |

## 2. Production state (29 Nov)

- `life.tecosystem.app` = `dpl_E7uHafaS6WdRxJCG1Aavc44hMQqB` (`1c843c8`, #139). Rollback chain:
  `dpl_5UWmcgjXzsp1KpS3sF2uFRrHoitt` (#136) ← `dpl_FXBYnHVAN78EXrEUqJvD8rxmUtfb` (#138) ←
  `dpl_gSxJaqL3Pk1UWffQd9yKs9oV2EdT` (#137) ← `dpl_AWr81FhqAmgj4CptVnYw1WXLsSTx` (#135) ←
  `dpl_cuiiGgyTegWcL3JxXpb6vCcVwxCf` (#134).
- The redesign is still switched on for the owner only (session 68 §2).
- **A1 checked by the owner in Pi Browser (Android), 29 Nov:** the budget read completely (the «spent with no
  cap» line appears only then); a cap added for Ecommerce (65 of 250π, «باقي ١٨٥π», the bar a quarter full from
  the right) and for Assets (12 of 180π, «باقي ١٦٨π»); a cap removed with ×; Arabic digits throughout. After
  #139: each app beside its own amount; Pace and the insights in Arabic digits.

## 3. Decisions by the owner

- C2's rule (owner, 28 Nov): `after` = an answered day immediately after a day a summary was kept; `other` =
  every other answered day; «done» is the outcome compared; groups come from the source dates, never passed in.
  Recorded in KB #242 (open).
- #139: the two display fixes in one PR.

## 4. Residual risks (known, not fixed)

- A seller with 200 or more payouts in the read always sees «in» as partial.
- If commerce changes its timestamp format, payouts read as unreadable (fail closed, by design).
- `CAP_CATEGORY` checks the slug's shape only, not that the app exists; an invalid `updated_at` is ignored.
- Still Western digits on Arabic screens: the admin readings and the Life Pro card (reused components).

## 5. Left open

1. **A2 — cash flow in «مرآتي › شهر»**: next in the order, **not approved** — needs its own approval.
2. KB #242 (C2's group rule in the plan) — open, awaiting a merge decision.
3. GitHub Actions does not start; CodeQL has not run on #135–#139.
4. `check-verification-freshness` fails on `main` already: C-13 and C-14 were last verified 2026-09-24.
5. Tec-Life #128 stays unmerged (unchanged).
