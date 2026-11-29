# C-106 — LIFE INSTITUTIONAL CHARTER
## TEC Economic Infrastructure Design Partnership — v1.0

**Truth State:** [Future Vision]
**Governance State:** [Draft]
**Verification State:** [Assumed]
**Authority Scope:** [Domain]
**Decision Status:** [Exploratory]

---
## Deployment Status (2026-07-31)

> **Truth State:** `[Current State]` for the deployed app + live payment · `[Future Vision]` for the full runtime below
> **Verification:** `[Runtime Verified]` — deployed on Mainnet, real Pi payment live (SSoT: `architecture/app-fleet.yaml` → `live-verified`)

**Life is deployed on Mainnet** with Hub SSO and dual-mode (ADR-007) Pi payment live:
- **Domain:** `life.tecosystem.app` · **Pi App ID:** `life-app-c468e9eb5bf115fa` · **APP_SOURCE:** `life`
- **Payment:** real Pi subscription — Mode 1 (Hub) + Mode 2 (standalone); `PI_API_KEY_LIFE` set on payment-service.
- **Hub SSO:** enabled (in `/api/auth/sso` ALLOWED_TARGETS + Hub domain registry).
- **Growth:** referral loop wired (C-133).

**Still `[Future Vision]`:** the advanced runtime described below (V2+ / the charter's later phases) — vision, not yet built.

---


## Verification Audit — NO CHANGE REQUIRED (2026-09-02)

> Truth State: **[Current State]** · Verification: **[Code Verified]** — audit only, no code
> changed. Session 50.

Life was audited alongside Connection, Explorer, Commerce, Ecommerce and Assets while five
dead verification badges were being fixed across the fleet.

**Life has no verification concept, and correctly so.** It is the System of Record for a
person's own context — goals, preferences, activity, trajectory. There is no *entity* to
verify: a goal is not a claim about the world that a reviewer could confirm or refuse, and
the identity behind it is already established by Hub SSO before any Life row exists.

Recorded here because a negative finding is still a finding: the next audit should not have
to re-derive that Life's lack of a Zone integration is a boundary, not a gap.

## 1. MISSION

Model each user's personal economic context — goals, skills, activities, spending, and trajectory — to create the foundational data layer that makes the entire TEC ecosystem personal and relevant.

---

## 2. INSTITUTIONAL ROLE

```
System of Record — Personal Economic Context Infrastructure
```

Life is the **memory** of the TEC economic identity. Without Life, TEC AI has no personal context, Connection has no relationship baseline, and Ecommerce has no personalization signal.

---

## 3. ECONOMIC PURPOSE

Raise retention and personal intelligence inside the system.

- Without Life: every user's experience is generic → churn
- With Life: TEC knows every user → relevant experience → retention
- Economically: 1 retained user = more lifetime Pi transactions than 5 churned users

---

## 4. AUTHORITY BOUNDARY

### Owns
- User goals and aspirations (self-declared)
- Skills inventory (self-declared + activity-inferred)
- Activity timeline (spending, trading, creating)
- Preferences and settings
- Personal trajectory (where user is headed)
- Intent signals (what user is trying to do now)

### Does NOT Own
- Payment history truth (owned by tec-payment-service)
- Asset ownership (owned by tec-asset-service)
- Identity verification (owned by tec-auth-service)
- Relationship graph (owned by Connection — C-107)
- Economic recommendations (owned by TEC AI — C-104)

### Interface Points
```
OUTBOUND:
  Personal context API  → TEC AI (C-104) — consent required
  Activity signals      → Analytics (C-105)
  User intent signals   → Nexus (C-109) for coordination

INBOUND:
  tec_user cookie      → identity anchor
  payment.completed.v1 → activity timeline (from analytics)
  order.created.v1     → spending history
  User self-declaration → goals, skills, preferences
```

---

## 5. TECHNICAL ARCHITECTURE

```
Planned Stack:
  Next.js 15 App Router + TypeScript strict
  @yasser172/tec-ui (shared design system)
  tec-identity-service (4004) — user profile storage
  tec-analytics-service (4007) — activity signals
  Redis — intent signal cache (TTL: 30min)

Data Architecture:
  Hot data (active goals, current intent): Redis
  Warm data (recent activity, preferences): tec-identity-service DB
  Cold data (historical timeline): tec-analytics-service archive

Consistency:
  Self-declared data: strong (user controls it)
  Activity-inferred data: eventual (from event stream)
  Intent signals: Redis with TTL (recalculated on context load)

Privacy Model:
  Life data is sovereign — user controls what TEC AI sees
  Explicit consent per data category before AI consumption
  Right to delete: purge all Life data while keeping payment records
  (payment records owned by payment-service — Life cannot delete those)
```

---

## 6. SECURITY MODEL

```
Data Sovereignty:
  Users OWN their Life data — TEC platform hosts, not owns
  Consent granularity: category-level (goals YES, skills NO, etc.)
  No Life data shared with external parties

Access Control:
  User: full read + write on own Life
  TEC AI: read-only, consent-gated, purpose-limited
  Analytics: aggregate signals only (anonymized)
  Other users: NO access (completely private)

P6 Fail Closed:
  Missing consent → TEC AI gets no Life context
  Expired consent → context revoked immediately
  Unknown actor → deny Life data access
```

---

## 7. REVENUE MODEL

**Indirect (Retention + Personalization)**

| Channel | Mechanism | Value |
|---------|-----------|-------|
| Retention | Personal experience → lower churn | Platform-level |
| Personalization | Better recommendations → more transactions | Platform-level |
| Premium Planning | Life coaching + goal tracking features | PRO subscription |
| Life Analytics | Personal economic reports | PRO subscription |

Life does not charge per feature — its economic value flows through retention and the intelligence it provides to TEC AI.

---

## 8. KEY METRICS

```
Profile Completion Rate:   Target ≥ 70% of active users
Context Load Latency:      < 200ms (Redis hot path)
Consent Coverage:          Track % of users granting AI access
Retention Impact:          Compare 30d retention: Life users vs non-Life
Data Sovereignty Actions:  Track delete requests, consent changes
Activity Timeline Lag:     < 5min (from event to Life timeline)
```

---

## 9. ECOSYSTEM CONTRIBUTION

- **Personalization Foundation** — makes Ecommerce, Commerce, and Hub relevant per user
- **TEC AI Context** — primary personal context source for reasoning
- **Trajectory Intelligence** — enables proactive suggestions (not reactive)
- **Retention Engine** — personal investment in TEC increases switching cost

---

## 10. FUTURE EVOLUTION

```
Phase 1 (MVP — post Phase 0):
  → Spending timeline (Pi transactions over time)
  → Budget tracking (user-set Pi budget categories)
  → Cash flow view (income vs spending)

Phase 2:
  → Goal setting + progress tracking
  → Skills inventory + marketplace matching
  → Life coaching (TEC AI integration)

Phase 3:
  → Personal Economic Operating System
  → Cross-app life context (all TEC apps contribute to Life)
  → Economic trajectory planning (5-year Pi wealth building)
```

### 10a. Personal Continuity — a direction for the Pi community (owner, 2026-10-04)

**Truth State:** [Future Vision] · **Governance State:** [Draft] — the owner's direction; not
scheduled · **Verification:** [Documentation Verified]

**The question.** *"If my phone were lost today — or I were gone — what would be lost with it?"*
It comes from the owner's Continuity Network drafts (Detect · Assess · Preserve · Transfer ·
Reconnect) and was first asked of TEC itself (`audits/SINGLE_POINTS_OF_FAILURE_2026-10-04.md`).
On Pi the answer is unusually harsh: a lost passphrase is lost Pi, permanently, and no one asks
a Pioneer beforehand whether they are covered.

**Why it matters beyond TEC.** The owner's rule for growth: the apps must serve the **Pi
community**, not only each other. Personal continuity is a need every Pioneer has whether or not
they use any other TEC app.

**Where it lives.** Life holds the **personal view**; it does not become a new engine or a new
app. Each step stays with the runtime that already owns it:

| Step | Personal (Life's view) | Owned by |
|---|---|---|
| Detect / Assess | A self-declared checklist — passphrase backed up offline? 2FA on the email? someone trusted who knows what to do? Shown as "3 of 5 covered" — never a score, never a rank | Life (self-declared, strong consistency) |
| Preserve | Skills and knowledge in a transferable form | Life (skills ladder, §11b) |
| Transfer | An EXPERT skill can surface as mentorship | NX (C-112) |
| Reconnect | A trusted person and what they should do — no secrets in it | Insure's beneficiary + recovery surfaces (C-129) |
| Organisational continuity | "Only one person understands this system" | Titan — not Life |

**Non-negotiable (P6).**
- **TEC never asks for, displays, stores or transmits a passphrase — not whole, not in part,
  not "for verification".** Every answer is yes / no / not sure. A screen that asks a Pioneer
  to type a passphrase is the scam's own screen, whoever builds it.
- The checklist is private Life data under §5: sovereign, consent-gated, never read by another
  app or TEC AI without the category grant (absence is a no).
- No "continuity score" and no comparison between Pioneers (the same rule as C-133's growth
  layer: no Pioneer level, rank or quality score).

**What decides whether it is built.** Not this section. A one-tap question was planned for the
Round 3 MVP — *"If your phone were lost today, would your Pi be safe?"* (yes / no / not sure).
On 2026-10-05 the owner replaced it with a per-app suggestion, so no measurement is running for
it (`audits/ROUND_3_DISCOVERY_DECISION_2026-10-04.md` §4). Until a later round asks it, this
section stays a vision.

---

## 11. ENGINEERING UPDATES REQUIRED

**P0 (Pre-Launch Requirement):**
```
[P0-1] Privacy Architecture First
  Before any Life data is stored, define:
  - Consent schema (category-level, timestamped)
  - Deletion guarantees (what gets deleted vs archived)
  - Data classification (what is personal vs aggregate)
  Do not launch Life without legal/privacy review.

[P0-2] Identity Anchor Protocol
  Life data tied to tec_user.piUsername (permanent Pi identity)
  Not tied to internal TEC user ID (which could change)
  This ensures Life survives identity migrations.
```

**P1:**
```
[P1-1] Event Stream Consumer
  Life needs to consume: payment.completed.v1, order.created.v1
  from Redis Streams to build activity timeline automatically.
  (Without this, Life is purely self-declared — low adoption)

[P1-2] Consent Gateway
  Middleware layer that checks consent before any Life data leaves
  the service. NEVER bypass for TEC AI or any other consumer.
```

---

## 11a. IMPLEMENTATION STATUS (Session 18 — July 2026)

**Truth State:** [Planned State] · **Verification:** [Code Verified] — built and merged,
not yet deployed / Runtime Verified. (The charter header stays [Future Vision] until Life
is live at `life.tecosystem.app`.)

```
Phase 0 — app customized from tec-template-base (tec-life repo):
  ✅ Identity: APP_SOURCE 'life' · sso-callback audiences → life.tecosystem.app ·
     privacy/terms → TEC Life · NEW-A (no gateway URL in client bundle) ·
     hub-entry-aware Pi init (C-12 §3 / ADR-007). Domain life.tecosystem.app.
  ✅ Pi App ID REGISTERED: life-app-c468e9eb5bf115fa (C-01) · Vercel vars set.
  ✅ C-123 login: SSO callback migrated to the 200 HTML landing + verified entry
     (/api/auth/me) + none/secure/Partitioned cookies + hub-entry flag (LAW 2/3, §3).

FEATURE slice 1 — Goals & Preferences (self-declared → STRONG consistency):
  ✅ Store: tec-identity-service — LifeGoal (title/description/status/target_date) +
     LifePreference (key/value, unique per user+key). @Controller('identity/life') →
     served by the existing /api/identity/* gateway route (no gateway change).
  ✅ Isolation (P6 / §6): owner = the verified session identity resolved via
     findOrCreateUser from the JWT's Pi uid (P0-2 identity anchor — Pi identity, not a
     mutable internal id); never a query/body param. Ownership enforced in the WHERE
     clause (non-owner → 0 rows → 404). 8 service tests.
  ✅ Frontend: /api/bff/life/{goals,goals/[id],preferences} → gateway; interactive
     Goals (add/done/delete) + Preferences (focus, language) in /app.

FEATURE slice 2 — Activity timeline (eventual):
  ✅ /app "Activity" presents the caller's OWN recent events (payment/order/join)
     newest-first, read from Analytics (GET /analytics/me/activity, strict own-scope,
     fails closed on internal key) via /api/bff/life/activity. C-106 §4 realised: activity
     signals come FROM Analytics — Life PRESENTS, never stores/re-derives transaction truth.
     ARCHITECTURE NOTE — [P1-1] "event-stream consumer INSIDE Life" was NOT needed:
     Analytics already consumes payment.completed.v1 / order.created.v1 and stores them
     per-user, so Life reads that own-scope signal instead of duplicating the stream
     (no new consumer, no re-derivation — the cleaner path).

Pending (this slice → live):
  □ Deploy tec-identity-service (db push adds life_goals + life_preferences) BEFORE the
     frontend, then wire life.tecosystem.app on Vercel (API_GATEWAY_URL, INTERNAL_SECRET,
     SSO_SECRET). Backend-first per the release chain.
  □ P0-1 privacy: consent schema + [P1-2] consent gateway are NOT built. Not yet needed —
     Life data is self-declared and is NOT exposed to any other app (esp. TEC AI) yet.
     Required BEFORE any OUTBOUND Life-context API (C-106 §4 Interface Points) is opened.
     → CLOSED in Session 47 (§11b). Left as written: the reasoning is why it was
       deferred, and the deferral held exactly as far as it claimed to.
```

---

## 11b. IMPLEMENTATION STATUS (Session 47 — September 2026)

**Truth State:** [Current State] · **Verification:** [Code Verified] — merged; the parts
needing a device or a prod read are named as such below.

> **§4 is complete: six of six owned capabilities are built.** Life was the smallest
> module in `tec-identity-service` carrying the largest charter — three capabilities and
> both privacy P0s were unbuilt when the audit (`audits/LIFE_AUDIT_2026-09-03.md`) was
> written that morning.

### The six capabilities

| # | Capability | State |
|---|------------|-------|
| 1 | Goals and aspirations | ✅ CRUD · π target · progress log · Pro insights. **The server no longer closes a goal by itself** — see "fact versus judgement" below. |
| 2 | Preferences | ✅ key/value per user |
| 3 | Activity timeline | ✅ read live from Analytics — Life stores nothing (P1-1 satisfied differently, see 11a) |
| 4 | **Skills inventory** | ✅ **self-declared half.** `LifeSkill` + a LADDER (LEARNING→EXPERT), `source` on every row. The `ACTIVITY_INFERRED` half is deliberately unbuilt: inferring a skill means reading activity Analytics owns and applying a rule about what it implies — Life computing something it does not own (§4). |
| 5 | **Personal trajectory** | ✅ `LifeGoalProgress` (append-only) + `GET /identity/life/trajectory` — pace per week, active days, per-goal ETAs |
| 6 | **Intent signals** | ✅ Redis, 30-min TTL, recorded from Life's own writes · `GET /identity/life/intent` |

### Privacy — both P0s closed

- **P0-1 consent** — `LifeConsent { user_id, category, granted, updated_at }` over
  `LifeDataCategory` (GOALS · SKILLS · PREFERENCES · ACTIVITY · TRAJECTORY · INTENT).
  Category-level and timestamped, as the charter specifies. **Absence is a NO**: there is
  no row until someone grants something, so a category added later is denied for everyone
  with no backfill — which INTENT then demonstrated in the same session.
- **§5 right to delete** — `DELETE /identity/life/data` purges goals (with their progress
  log), skills, preferences, the consent grants, and the Redis intent window, in one
  transaction. The `User` row and every payment record stay: Life does not own them and
  may not remove them (§4).
- Consent changes and purges write an `AuditLog` row (§8 data-sovereignty actions). The
  purge audit survives the purge and carries counts with no content.

### P0-2 identity anchor — a defect found and closed

The anchor was honoured in the normal case and **shared a row** in one edge case. Three
controllers resolved a token with no Pi claims as
`piUserId = decoded.sub` (a value that DIFFERS per person) and
`username = 'unknown'` (the SAME literal for everyone). `findOrCreateUser` looks up by
`pi_user_id` first and by `username` second — so the first such caller created a row
named `unknown` and every later one matched it, and was handed that person's goals,
follow graph and profile. **Invariant #3.**

Both fallbacks are gone (a missing claim is a 401, P6), plus a guard inside
`findOrCreateUser` that rejects blank and placeholder usernames before touching the
database. **Reachability, honestly:** the `register()` path that creates a Pi-less account
exists in `tec-auth-service`, but sign-in is "Sign in with Pi" only — such an account
could not reach these routes. The defect was **latent, not exploited**.

### Three design decisions worth carrying forward

- **Fact versus judgement — the server states the first and never the second.** Progress
  reaching the target used to **auto-complete** the goal. Reaching 100π is a fact the app
  measured and may assert; *"this goal is done"* is a judgement, and §4 puts self-declared
  data under the user's control. Someone who hits their number and decides the goal was
  too small is not finished — and the server had already moved them into a **terminal
  state** nothing in Life reopens. The screen now shows **"Reached"** the moment the number
  lands, with "Mark done" beside it. The user closes it.


- **A projection refuses more often than it answers.** `trajectory.projectable` is false
  unless there are ≥ 2 entries on ≥ 2 different calendar days. A pace from too little data
  is not a small error — it is a confident sentence with a date in it, and the date is the
  part a person acts on.
- **The intent TTL is a privacy guarantee, not a cache.** Everything else Life owns is
  durable on purpose; what someone is doing *right now* is the most sensitive thing in the
  app and the least useful an hour later, so it lives somewhere that forgets by itself.
  Postgres keeps it "until something deletes it", which is not a privacy property.
  There is deliberately no durable copy: losing Redis loses the signals, and the
  alternative is a permanent record of every move.

### The outbound personal context — built, and defined by its refusals

`GET /identity/life/context/:username` (§4 Interface Points) is the door TEC AI, Connection
and Ecommerce were always meant to knock on. It is the **first thing in Life that hands one
person's data to something that is not that person**, so what it will not do is the design:

| Refusal | Why |
|---|---|
| Consent gates every category; nothing granted → `context: {}` | The gate shipped a session before the reader. This is the call it was built for. |
| A denied category is **not** an empty one — the consent map travels with the payload | A reader handed `goals: []` cannot tell "no goals" from "not allowed", and will cache whichever it guessed. |
| A table is never read for a category that was not granted | Consent applied after the read is a permission check with the data already in memory. |
| Trajectory is served as a **pace**, never the entry log | "Where is this person headed" does not need every step they logged. Serving more than the question needs is how a consented read becomes an export. |
| **ACTIVITY is never served, even when granted** | Life does not own it (§4). Handing a reader Life's copy of someone else's truth is the copy nobody keeps correct. It is absent from the payload and from the audit's served-list — while the grant itself is still reported honestly. |
| Every read is audited, **including one that served nothing** | An attempt is a fact. The row carries the reader and the categories and **no content**: the data is already in this database, and copying it into the log creates a second store with different retention and no consent gate. |

**ServiceActor only** — `x-internal-key`, constant-time, fails closed (C-47's
service-to-service exception). It is the one Life route where the subject is a parameter
rather than the session, which is exactly why it is the one route with an internal-key
gate in front of it.

### What is NOT claimed

**The door exists; nobody is at it.** There is no TEC AI reader, no Connection reader and
no Ecommerce reader — the API has **zero consumers**. Nothing is `[Runtime Verified]`: the
Pace panel in particular needs progress logged on **two different calendar days** before it
projects at all, by design, and has not yet been seen doing so on a device.

**PRs:** tec-core-backend #267 (anchor + skills) · #268 (trajectory) · #269 (consent ·
purge · intent) · #270 (silent Add · auto-close removed) · #271 (personal context) ·
Tec-Life #44 (theme + 12 locales + skills) · #46 (Home + Pace) · #47 (Privacy) ·
#48 · #49 · #50 (design passes). **Ops:** `prisma db push` for `life_goal_progress` and
`life_consents`.

### L1 — the budget (October 2026): Phase 1 begins, on the same boundary

**Truth State:** [Current State] · **Verification:** [Code Verified] — tec-core-backend #388
(merged 2026-10-06) · Tec-Life #75 (open). Last verified in code: 2026-10-06.

§10 Phase 1 named a spending timeline, a budget by category and a cash flow; none existed until
now, and it is the one slice that serves a Pioneer who uses no other TEC app. Built the way §4
demands: **Life owns the caps** — `LifeBudget`, one per (owner, category, UTC month), the category
an app slug (the only classification a payment carries, its `source`) or `other`, the amount
DECIMAL(20,8) — and **nothing else**. What was spent is payment-service's; what was received is
commerce-service's; the Life BFF reads both with the person's own session and puts them beside the
cap, the Activity-timeline rule. An amount that could not be read is said, never shown as 0, and
there is no net while a side is unknown (C-47 §10 E1). `BUDGET` is a consent category added the
way INTENT was — no row for anyone, denied until granted — and the context door serves this
month's caps when granted, never a payment line. The right to delete covers the caps. The first
reader that could use them (TEC AI) is not yet widened to them; see
`audits/LIFE_TEC_AI_EXPANSION_2026-10-06.md`.


### M1 — the mentor (October 2026): a plan with its steps, a weekly check-in, a monthly review

**Truth State:** [Current State] · **Governance State:** [Governance Approved] — the owner's
decision, 2026-10-08 ("a guide who builds the person, in everything") and 2026-10-09 (steps 2
and 3). **Verification:** [Code Verified] — steps: Tec-App #297 · Tec-Life #77; check-in:
tec-core-backend #391 · Tec-Life #78; monthly review: tec-core-backend #392 · Tec-Life #79; all
merged. Last verified in code: 2026-10-10.

The owner asked for TEC AI (C-104) to be a mentor for the whole person — money, work, skills,
learning, health habits, discipline, relationships, character — and not only for TEC's apps. Life
is where that mentoring lands, and its §4 boundary does not move:

- **A plan arrives with its steps; Life saves nothing until Add.** The assistant's
  `[[go:life:goal?title=…&steps=a;b;c]]` (C-104 §10.1) opens the Add form with the goal and up to
  five steps, each removable. The steps are kept **inside** the goal — its `description`, as
  `- [ ] step` lines — not as goals of their own, so a five-step plan neither fills the free
  plan's active-goal cap nor buries the goal it serves. Ticking a step rewrites the description
  with the person's own session. No schema change.
- **The weekly check-in is a permission, not a data share.** `CHECKIN` joins the consent
  categories the way INTENT and BUDGET did — no row for anyone, so off until switched on. When
  on, identity-service files at most **one** TEC Alert a week (C-111 presents it) about an active
  goal with no tick, edit or logged step for seven days, naming the next unticked step, in the
  person's Life language. One per ISO week however many goals are quiet; an alert already read
  stays read. Nothing is sent to anyone else.
- **The monthly review rides the same switch.** In the first seven days of a month, one Alert
  about the month just ended: goals finished, goals added, π logged and the days it was logged
  on. Only what Life can vouch for is counted — a ticked step carries no date, so ticks are not;
  a DONE goal edited later counts in the later month, and the copy says "finished", never "on
  time". A month with nothing done and nothing open sends nothing.
- **The mentor's limits are part of the charter, not a prompt detail.** It is not a doctor,
  psychologist, lawyer or financial adviser: for a symptom, a condition, medication, a legal
  problem or an investment it gives general guidance and names the professional to see. It
  gives no diets, medication or doses. When a person speaks of harming themselves or someone
  else, or of being in danger, it stops coaching and points to emergency help and someone they
  trust. It respects their values and faith and never moralises. These live in the assistant's
  prompt, which a model follows but does not guarantee — the reason every write still waits for
  the person's own tap in Life.

**What is NOT claimed.** The model is not proven to keep those limits in every reply; nothing
measures it yet.

---

## 11c. THE REDESIGN AND THE ROAD TO LIFE INTELLIGENCE (Session 68 — November 2026)

> Truth State: **[Current State]** for the redesign on `main`, the Observation Contract (C0), the budget in Me and
> the cash flow in My mirror (1A: A1, A2), Life Memory (B1) and Life Friction (C1) · **[Planned State]** for the rest
> of 1B–3 below.
> Governance State: **[Governance Approved]** for the order and the principle (owner, 2026-11-28) · each step's
> code approved on its own (C0, A1, A2, B1 and C1 so far).
> Verification: **[Code Verified]** — Tec-Life #127 · #129–#144, tests run locally (GitHub Actions does not start) ·
> **[Runtime Verified]** for A1, A2 and C1 on the owner's phone (29 Nov).
> Last verified (code): 2026-11-29.
> Record: `memory/sessions/session-68.md` · `memory/sessions/session-69.md`.

**The principle (owner):** Life does not tell a person how to live; it helps them understand what their own
records show, and what they can actually conclude from them.

**Now.** `/app` renders either the current design or the redesign (four tabs: Today · My goals · My mirror ·
Me), chosen on the server: the redesign only when `LIFE_REDESIGN_ENABLED` is on, the session token verifies and
its Pi name is on `LIFE_REDESIGN_USERS`; any doubt is the current design (P6). On 28 Nov only the owner is on it.
My mirror reads Life's own trajectory, journey and step answers only — no Analytics, no AI — and reads nothing
into the records before the evidence gate (≥ 5 dated records, ≥ 3 days, ≥ 14-day span).

**One design, four tabs.** The current design is removed only after: the budget and cash flow move over without
losing a function; no data or operation is lost; Android + Pi Browser, the 12 languages and RTL/LTR pass; and a
transition review. Until then it stays available.

| Phase | Content | Boundary kept (§4) |
|---|---|---|
| 1A | The L1 budget in Me (owner's final placement, 28 Nov) — **built (A1, Tec-Life #136–#139)**; cash flow in My mirror › Month — **built (A2, Tec-Life #140)**; My goals shows no money limit until the person links one to a goal | Caps are Life's; spent and received are presented from payment-service and commerce, never stored. A cap belongs to an app — linking it to a goal needs a backend change |
| 1B | The person's own words returned at a hard moment, with date and source | Optional, off by default (proposed); the original words; only while the journey is kept; no generation |
| 1C | What goes with the days the step was done | Association, never cause; a minimum per compared group; every number opens to its records. Step answers exist for 14 days only; logged progress has no per-day date |
| 2 | A one-week experiment · TEC activity linked to a goal · a short weekly review | No causal claim; a sale or payment counts toward a goal only when the person confirms it and says what it means |
| 3 | Life Intelligence — AI over the evidence, never instead of it | Every conclusion opens to its records; without enough evidence it says it does not know; consent per category (§5) |

**Built after 1A (29 Nov).** **B1 — Life Memory** (Tec-Life #143), read-only in My mirror: goals started, the
person's own words from kept summaries, measures before and after, «I'm becoming…» — each with its date and source;
read only while the journey is kept; nothing stored. **C1 — Life Friction** (Tec-Life #144), frontend only: an active
goal with no steps, steps none ticked, the same step «not yet» three days running, a «before» value with no «after».
At most one point on Today, one state per goal, never an «on track» label (an absence is not evidence); «how do we
know» shows the record and opens its source. Each point is recomputed from the records on every load — that is its
review; `review_at` is per computation, and no first-seen date is kept (owner, 29 Nov).

## 12. INTEGRATION MAP

```
This charter (C-106) depends on:
  C-100 HUB       → SSO identity anchor
  C-105 ANALYTICS → activity signals from event stream
  C-110 SYSTEM    → consent governance policies

Other charters depend on this one for:
  C-104 TEC AI    → personal context (consent-gated)
                    ← proposes a goal (C-104 §10.1): /app?goal=… pre-fills Life's Add form;
                      Life saves nothing until the person taps Add; `&steps=` brings up to
                      five steps, kept inside the goal (§11b M1)
  C-111 ALERT     ← CHECKIN granted: one alert a week about a quiet goal, one review a month
  C-107 CONNECTION → relationship baseline (activity overlap)
  C-103 ECOMMERCE → personalized product recommendations
  C-101 COMMERCE  → merchant context (if merchant has Life profile)
```
