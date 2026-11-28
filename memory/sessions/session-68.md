# Session 68 — Life's redesign: four tabs merged behind a server-side switch; the study toward Life Intelligence (28 Nov 2026)

> Truth State: **[Current State]** for what is merged and deployed (§1–§3) · **[Planned State] / [Draft]** for
> the direction in §4–§6 — the owner approved a mockup only, not code.
> Verification: **[Code Verified]** — type-check, lint, Vitest and the Playwright e2e run locally on every PR
> (GitHub Actions does not start for this account; CodeQL was not run). Production: Vercel deployment READY,
> no runtime errors in the following window, and the owner's own phone screenshots (Pi Browser, Android).
> Follows [session 67](session-67.md).

## 1. What shipped — Tec-Life, merged to `main` with merge commits, one approval per PR

| PR | Merge | What |
|---|---|---|
| #127 | `4542117` | Accessibility first: zoom allowed, every control 44×44, fields 16 px, tabs by keyboard |
| #129 | `94b54d7` | **Foundation** — `/app` chooses the design on the server (`src/lib/server/design-flag.ts`): the redesign only when the switch is on, the session token verifies (HS256, `JWT_SECRET`) and its `pi_username` is on the list; **any doubt is the current design** (P6). No URL parameter, cookie or localStorage can choose it |
| #130 | `dc45ee7` | **اليوم / Today** — greeting, the coach, today's step (answered for today), the closest goal |
| #131 | `bc9c432` | **أهدافي / My goals** — one amount parser for π (any script's digits, «٫»; a comma refused, never guessed; ≤ 8 decimals and 15 significant digits; the target's own limit 1,000,000,000 = the BFF's), a focus-trapping sheet |
| #132 | `3acadd5` | **أنا / Me** — who I am, skills, journey counts (a count that cannot be read is never 0), privacy with the deletion confirmed only after the server answers |
| #133 | `f3c51c8` | **مرآتي / My mirror** (Phase 1) — what happened (Life's own trajectory, journey, step answers), what I learned (only past the evidence gate: ≥ 5 dated records, ≥ 3 days, ≥ 14-day span), what's next. **No AI reading, no Analytics** |
| #134 | `0a00a38` | Digits follow the screen's language (Arabic-Indic on Arabic, unchanged elsewhere; a person's own words never changed); the «New design preview» badge removed |

Races found in review and closed with a request-sequence ref (only the newest read may write): MeView counts,
`useSkills.reload`, the privacy `count()`. Tests settle on a signalled response, not on fixed timeouts.

## 2. Production state (28 Nov)

- Deployment `dpl_cuiiGgyTegWcL3JxXpb6vCcVwxCf` (`0a00a38`) is the production `life.tecosystem.app`.
  Rollback targets: `dpl_HvXFGfuBcP1QmhD73xdNiQAT7CYR` (#133), `dpl_Gxg6WugKsWnRmdC6PYeGk8XCQQgL` (#127 only).
- The switch is set by env on Vercel: `LIFE_REDESIGN_ENABLED=true`, `LIFE_REDESIGN_USERS=<the owner's Pi name>`,
  `JWT_SECRET` present. **Only the owner sees the redesign; everyone else has the current design.** An env change
  needs a redeploy (Edge Config would not, but is out of scope by the owner's decision).
- The owner checked all four tabs on their phone with their real data. Found and fixed: mixed digits (#134), the
  preview badge (#134). Checked, not a defect: the log-out button is clear of the tab bar at the page end.
- The admin readings and the Life Pro card are components reused from the current design: their digits are
  still Western (not in #134's scope).
- Production path of the mirror's numbers: the gateway sends `/identity/life/*` to tec-life-service when
  `LIFE_SERVICE_URL` is set (it is, per the owner's Railway screenshots); deployed tec-life-service `e64ab24e`,
  gateway `85ecfdf7`.

## 3. Decisions by the owner (28 Nov)

- «مرآتي» keeps its name in Phase 1; **«Life Intelligence»** is the Phase 2 name.
- Digits: Arabic with Arabic, English with English.
- No rollout by percentage: **one design** — the current one is to be removed, but **not before** the transition
  review (§6).
- Four tabs stay (Today · My goals · My mirror · Me); **no fifth tab**.
- The principle: **«لا نخبر المستخدم كيف يعيش؛ نساعده على فهم ما تكشفه سجلات حياته، وما الذي يستطيع استنتاجه منها فعلاً.»**

## 4. The study — what the current design has that the redesign lacks

| Current design | Data from | Decision |
|---|---|---|
| Budget (monthly cap per app, spent against it) | caps: tec-life-service · spent: payment-service history | **Move** — into Me (Phase 1A; first proposed inside My goals, moved to Me by the owner the same day — §7) |
| Cash flow (in / out / net per month) | in: commerce `payouts/mine` · out: payment history | **Move** — into My mirror (1A) |
| Activity tab (last 25 events) and "recent activity" on Home | Analytics | No tab of its own; becomes an input of idea 3 (Phase 2) |
| Focus ring with "reached in N days" | trajectory | Already in My goals (the reused Pace panel) |
| Home tiles, the Hub-style band with ★ Pro, invite card, settings | — | Replaced by My mirror / already in Me |

Verified in code (28 Nov): `GET/PUT/DELETE budget` exist in tec-life-service; payment `/history` takes
`status/from/to/limit/sort`; commerce `payouts/mine` exists. Limits found: **a cap belongs to an app, not to a
goal** — linking a cap to a goal needs a backend change; **step answers are returned for 14 days only**
(`STEP_DAYS_BACK`); **logged progress has no per-day date** in the trajectory read.

## 5. Toward Life Intelligence — the owner's order

| Phase | Content | Owner's conditions |
|---|---|---|
| **1A** | Budget in Me, cash flow in My mirror › Month (final placement — §7) | Check the payment and spending data and how it links before calling it frontend-only |
| **1B** | «كلامك يرجعلك» — the person's own words (their «I'm becoming…», what they said helped), with date and source | Optional; the original words; summaries' privacy respected; no AI |
| **1C** | «إيه اللي بينفع معاك» — what goes with the days the step was done | Association, never causation; a **minimum per compared group**, not only the evidence gate; every number shows its records |
| **2** | A one-week experiment · TEC activity linked to goals · a short weekly review | Experiment = start, end, measures, adherence, no causal claim · a sale/payment is never progress automatically — the person confirms and says what it means · the review short, optional, from existing data |
| **3** | AI on top of the evidence layer, never instead of it | Every conclusion opens to its records; without enough evidence it says it does not know |

## 6. Before the current design is removed (owner's conditions)

Budget and cash flow moved without losing a function · no data or old operation lost · the redesign tested on
Android and Pi Browser · all 12 languages and RTL/LTR · the current design stays available until the transition
review passes.

## 7. The mockup (approved scope: design only)

Canvas: <https://claude.ai/artifact/U1Fn7FjCWbihajm79ToZdK> (private to the owner). Four phone screens:
1A My goals — my money · 1A My mirror — cash flow (no net while a side is unread) · 1B Today — your words return
(after two «not yet» in a row; off by default, switched on in Me › Privacy) · 1C My mirror — what goes with your
step days (3 of 4 after a conversation with the coach vs 1 of 5 on other days; «this does not mean the
conversation is the cause»; a group under 4 answered days shows no result).

**Later the same day — Mockup 2 and the final decisions.** The owner moved the budget to **Me** (My goals
shows no money limit until the person links one to a goal), approved Mockup 2 (four tabs: one Friction point
on Today · a state per goal · My mirror with what happened, Life Memory and one weekly preliminary discovery ·
Me with the budget and the switches), the Observation Contract, 5 valid days per group, no numeric confidence,
cash flow under Month only, obstacles collapsed in Memory, no «not now» in the first version, and the execution
order C0 → A1 → A2 → B1 → C1 → backend batch 1 → B2 · C2. **Code is not approved.** The full plan is one file,
`audits/LIFE_INTELLIGENCE_IMPLEMENTATION_PLAN_2026-11-28.md` (KB #241, Draft), which supersedes the 1A–1C
details above where they differ.

## 8. Left open

1. The owner's answers on the mockup: words-return off by default? · 4 answered days as the per-group minimum? ·
   the cap↔goal link deferred to a backend phase? · cash flow under «Month» only (the data is monthly)?
2. No code for 1A–1C until the mockup is approved.
3. GitHub Actions does not start (account-wide `startup_failure`); CodeQL has not run on #129–#134.
4. Digits in the reused components (admin readings, Life Pro card) — a separate small PR if wanted.
5. Tec-Life #128 stays unmerged (unchanged from earlier sessions).
