# How should an app's session be renewed? — a decision for the owner (C-123)

> **Names.** C1, C3, C5 and C6 below are the refresh rotation design's changes. The design
> itself writes each **with a hyphen between the C and the number**
> (`tec-auth-service/docs/REFRESH_ROTATION_DESIGN.md` §5.3 — search there with the hyphen).
> They are written without it here only because this KB reads a C, a hyphen and a number as a
> C-doc reference. They are not KB C-docs; nothing was renamed in the design.

**Status: [Draft] — the owner chose Option B as the direction on 13 Dec 2026 (§3); nothing is built, and this document is not approved by that choice. Rev. 3.6** (13 Dec 2026). Rev. 3.6: Option B's title names the architectural difference (no refresh token in the apps); the expiry-order sentence limited to what the lifetimes show. Rev. 3.5: the production token lifetimes, read on Railway by the owner — the access token lives 7 days, longer than the 24-hour cookies, so rev. 3.4's gap does not occur in production; a 7-day access token recorded as an open security point. Rev. 3.4: in the visit table, «already counted today» applies only when the person is named; a Pi sign-in is kept apart from a visit Pi credits. Rev. 3.3: rev. 3.2's «a Hub entry counts neither» was wrong, and the owner caught it. The Hub opens apps standalone, with no referrer — the apps grid, Founding 100, the campaign and the Quest — so those visits count. Only an entry that carries the Hub as referrer does not. Rev. 3.2: the expected result of each visit count, per case, from the code. Rev. 3.1: the reviewer's notes on rev. 3 — Ecommerce marked unproven; the two visit counts separated; C5's claim narrowed to the scope searched. Rev. 3: the owner's decision and requirements (§3); the direct-visit path in Option B; facts brought to 13 Dec (C5's helpers have no caller; the Hub's #334 in production from 13 Dec). Rev. 1: the reviewer's four notes applied, and a correction — Life does NOT store a refresh token (rev. 0 said it did). Rev. 2: three exceptions, not four, in Option B's cost; Option B's security stated with the exceptions; «24 hours» tied to the session cookies, not to the token's production lifetime. Written 13 Dec 2026, from the refresh rotation work
(tec-core-backend `REFRESH_ROTATION_DESIGN.md`, C5 pilot, Tec-Commerce #101). Nothing in
any app changes before the owner decides. Truth state of every fact below: [Code Verified]
on `main` of each repo, 13 Dec 2026, unless marked otherwise. Nothing here is Runtime
Verified.

## 1. What is true today

**Three different lifetimes — kept apart:**

| What | Lifetime | Where it is set |
|---|---|---|
| The **access token** (signed) | `JWT_EXPIRES_IN`: default 24 h; **in production `604800` = 7 days** | auth-service |
| The **session cookies** `tec_access_token`, `tec_user`, `tec_csrf` | 24 h (`Max-Age`) | each app's `sso-callback` (template-made apps) or `pi-login` (Commerce, Assets, Ecommerce) |
| The **refresh token** (signed) | `JWT_REFRESH_EXPIRES_IN`: default 7 days; **in production `7d`**. Every rotation signs a new one for the full lifetime again | auth-service |

[Runtime Verified: the production values were read on Railway (auth-service › Variables) by the owner on 13 Dec 2026, by screenshot. auth-service reads exactly these two names (`auth.service.ts`, `parseExpiry`); the `TOKEN_EXPIRY` variable on the same service is not read by it.]
| The **refresh cookie** `tec_refresh_token`, where an app stores one | Commerce 7 days, Assets 7 days, Ecommerce **24 h** | each of those apps' `pi-login` |

**Where an app gets a refresh token — mostly nowhere.**

| How the person arrived | Refresh token stored in the app? | Evidence |
|---|---|---|
| From the Hub (SSO handoff) | **No.** The Hub's one-time token carries `accessToken` and `user` only | Tec-App `api/auth/sso/route.ts` (`new SignJWT({ accessToken, user })`) |
| Self sign-in, template-made apps (`pi-login` → own `sso-callback`) | **No.** `pi-login` puts `refreshToken` in the one-time token, but `sso-callback` never writes it | template `pi-login/route.ts:65-68`; `sso-callback/route.ts:208-210` writes three cookies |
| Self sign-in, **Commerce · Assets · Ecommerce** (their own `pi-login`) | **Yes**, `tec_refresh_token` HttpOnly (see the lifetimes above) | each app's `pi-login/route.ts` |

**The count, from a search of every app's `main` for a write of `tec_refresh_token`
(13 Dec 2026):**
- **20 apps never store a refresh token** — Alert, Analytics, Connection, Dx, Elite, Epic,
  Estate, Explorer, Fundx, Insure, Legend, Life, Nexus, Nx, Titan, Vip, Zone, system,
  Brookfield, NBF — and neither does the template. (Of these, 17 carry the template's
  refresh route byte for byte; Analytics, Explorer and Life carry variants of it.)
- **3 apps store one** — Commerce, Assets, Ecommerce.
- The Hub is not counted: it is the renewer (Tec-App #334, in production from 13 Dec — before that the Hub's
  production was pinned to an older build; `memory/sessions/session-69.md` §65).

So in those 20 apps **the session ends when the session cookies expire — 24 hours after the
sign-in (their `Max-Age`). The access token outlives them: 7 days in production. Then the person signs in
again** — through the Hub or the app's own Pi sign-in.

**The refresh route those 20 apps carry cannot work in any case.** It sends the ACCESS token
in `Authorization`; auth-service reads the refresh token from `Authorization` only
(`auth.controller.ts:33-41`), so it refuses (401 «Invalid or expired refresh token» / «Not a
refresh token»). Shown with auth-service's real code on test tokens, 13 Dec 2026. Only
`refreshAccessToken()` in `pi-auth.ts` calls it, and nothing calls that.

**Commerce is the exception, and is being fixed on its own** (Tec-Commerce #101, `a76481f`
→ `8f19474`): it stores a refresh token, its page calls the route on every 401, and the
route sent the token where auth-service does not read it. That fix does not depend on this
decision. Assets and Ecommerce store a refresh token too, but nothing calls their refresh
routes today (only the unused `refreshAccessToken()`); each gets its own fix after
Commerce's review.

## 2. The decision

### Option A — each app renews its own session

The app stores the refresh token at sign-in and renews through its own refresh route.

What it needs:
1. **A refresh token the app can store — from every entry.** A self sign-in has one. A
   Hub handoff does not: the Hub would have to put a refresh token in the one-time SSO
   token (a change to the SSO contract — C-123, every app, an ADR), or the app would have
   to obtain its own (e.g. a server-to-server exchange of the SSO token for a pair — the
   exchange-code design already open for P1-2).
2. **The cookie:** `tec_refresh_token`, HttpOnly, Secure, SameSite=None, Partitioned,
   Path=/, host-only (no Domain — it must never be readable by another app's subdomain).
   `Max-Age` no longer than the token's signed lifetime.
3. **Lifetime and rotation:** single-use; the rotated pair written on every path that
   spends it (the Hub's C1); a 30-day overall cap (the rotation design; not built);
   concurrent spends handled in auth-service (#583's claim, not built).
4. **Sign-out:** the app's logout route clears the cookie with the attributes it was
   created with (Commerce #101 does this now), AND asks auth-service to revoke the token —
   auth-service has no revoke on logout today, so a copied token keeps working until it
   expires.
5. **Failure handling:** 401 only ends the session; anything temporary is 503 + Retry-After,
   nothing cleared (C6, as the Hub and Commerce do).
6. **Every app, the same way:** the template's `sso-callback`, `refresh` and `logout`
   routes, carried by `template-sync` (shared files), with a marker the fleet check reads.

| | |
|---|---|
| Security | A long-lived credential now lives in ~20 more cookie jars. Each must be HttpOnly and host-only, rotated, revocable. Until auth-service revokes on logout and caps the session, a stolen token is good for up to its lifetime, renewed on every use |
| Experience | No sign-in every time the session cookies expire (24 hours) while the person keeps using the app |
| Cost | Template + ~20 app PRs; a Hub SSO change or the exchange-code design for Hub entries; auth-service revoke-on-logout and the 30-day cap become prerequisites, not follow-ups |
| Upkeep | Every app is now a session holder to keep correct: rotation, clearing, failures |

### Option B — apps hold no refresh token; the Hub stays the only renewer

No refresh token in the apps (bar the three temporary exceptions, item 4). When the session cookies expire — 24 hours after the sign-in; the access token itself lives 7 days in production — the person signs in again, by the way they came:
- **opened from its own link, or from the Hub standalone** (the grid, Founding 100, the campaign, the Quest: a
  new tab with no referrer — §3): the app signs itself in again with Pi (`self-sign-in` → its own `pi-login` →
  its own `sso-callback`; C-123 §3). No trip to the Hub. The template guards it to one attempt per tab in 10
  minutes, so a refused cookie cannot loop. [Code Verified: the template and the 20 fleet apps carry
  `src/lib/pi/self-sign-in.ts`; Commerce and Assets carry it too. Ecommerce has its own Pi sign-in but no
  automatic one — to be checked.]
- **entered with the Hub as referrer** (sent to the Hub and back in the same tab — the tab is Hub-owned): back to
  the Hub. The handoff needs no Pi prompt when the Hub's own session is alive, since the Hub renews itself
  (#334). Such a visit is not counted for the app (§3).

What it needs:
1. **Remove the refresh path from the apps**, so nothing pretends to renew: the template's
   `api/auth/refresh` route and `refreshAccessToken()` / `fetchWithAuth()` (kept only where a
   refresh token is stored: Commerce, Assets, Ecommerce — see below). **Two conditions
   before any removal:** (a) a search of each app's `main` shows no other caller of the route
   or the helpers (today: only `refreshAccessToken()` itself, and the template's
   `resolve-incomplete`, which sends the token as a Cookie and so never refreshes — C3);
   (b) the expiry journey below passes.
2. **Self sign-in stops passing `refreshToken`** into the one-time token (the template's
   `pi-login`), since nothing stores it.
3. **The expiry journey, proven — not assumed from the code.** For an app opened from its own link or from the Hub
   standalone: when the session expires, the app signs itself in again with Pi, once, and the person stays in
   the app. For an app entered with the Hub as referrer: the person goes from the app to the Hub and back to the
   app, signed in, once.
   Tested as a journey, for each way it can end:
   - the Hub's session is alive → back in the app, signed in, no Pi prompt;
   - the Hub's session is gone → one Pi sign-in, then back in the app;
   - the sign-in is refused or cancelled → the person stays on a sign-in screen they can act
     on — **never a redirect loop** between the app and the Hub;
   - a Hub blip (503) → a retry, not a sign-out.

   The template's `SignInGate` / `self-sign-in` aim at this already («sign in once, never
   loop»); the journey must be shown end to end, in Pi Browser as well as a desktop
   browser, before Option B is counted as delivered.
4. **The three apps that store a refresh token** (Commerce, Assets, Ecommerce) are
   **temporary exceptions, not approved ones.** Storing a token does not earn the exception.
   Each keeps renewing itself only once it is proven, separately, for:
   - the refresh itself (the token sent where auth-service reads it);
   - the rotation (the new refresh token written; the old one never used again);
   - the sign-out (the cookie cleared with its creation attributes);
   - refused (401) vs temporary (503) answers.

   Commerce is being proven in #101. Until auth-service revokes on logout, each of them
   carries that gap (a copied token keeps working after a sign-out). An app that cannot be
   proven stops storing the token instead.

| | |
|---|---|
| Security | Far fewer long-lived credentials: none in the 20 apps. The Hub holds one, and so do the three temporary exceptions (Commerce, Assets, Ecommerce) until each is proven or stops storing it (item 4). Smaller attack surface than Option A, not none |
| Experience | A sign-in again at most once a day per app, quick when the Hub session is alive |
| Cost | Small: removals in the template and its apps; the three exceptions decided one by one |
| Upkeep | One renewer (the Hub) to keep correct |

## 3. Decision (owner, 13 Dec 2026) — Option B as the direction

The owner chose **Option B** as the direction, after the reviewer (GPT) and Claude both recommended it. This
records the direction. It does not approve this document, and it builds nothing: each change below is its own
PR, reviewed, merged only on the owner's word.

**The owner's requirements, which every change under this decision must keep:**
1. **An app opens from its own link,** and signs itself in.
2. **An app opens from the Hub** (SSO).
3. **The visit is counted.** These are two different counts, and each is tested on its own:
   - **Pi's count.** Pi counts a Pi sign-in inside the app; the domain claim reads it. The template signs a
     visitor in at most **once a day per device** (`src/lib/pi/counted-once.ts`), but a visitor with no session
     always signs in, since that is also how they log in.
   - **The platform's count.** `ArrivalReport` (`src/components/pioneer/ArrivalReport.tsx`) tells the platform
     that a pioneer reached the app, **once per browsing session**.

   [Code Verified: the template's `main` `92808e4`, 13 Dec 2026.] Loading the Pi SDK alone proves neither count.

**Acceptance tests** (the reviewer's list). They run in Pi Browser, and they must pass before a change is
counted as delivered:
- opening the app directly, and signing in;
- opening the app from the Hub: the grid, Founding 100, the campaign, the Quest (standalone, signed in by the
  one-time link);
- the session expiring after a direct visit, or a standalone visit from the Hub → a Pi sign-in again, in the
  app;
- the session expiring after a Hub-referrer entry → back to the Hub, and back to the app;
- **Pi's count, and the platform's count, checked separately,** against these expected results. Each one is what
  the code does today, on the template's `main` `92808e4`, in Pi Browser. [Code Verified: `PiWarmup.tsx`,
  `pi-session.ts`, `counted-once.ts`, `ArrivalReport.tsx`.]

  **How an app is entered from the Hub.** The Hub opens an app that has its own domain **standalone**: in a new
  tab, with `rel="noopener noreferrer"`, and with a one-time sign-in link to the app's own `sso-callback`
  (C-123 §12). This holds for the apps grid (`HubAppsGrid.tsx`, `Launch`), for Founding 100 (`PioneersClient.tsx`),
  and for the campaign and the Quest (`PickMissions.tsx`, `campaign/page.tsx`). [Code Verified: Tec-App `main`
  `88cc3a7`.] With no Hub referrer, the app does not mark the tab Hub-owned. It signs in with Pi itself, and the
  visit is the app's. A **Hub-referrer entry** is different: the app reaches the Hub (for example, to sign in
  through it) and comes back in the same tab. That tab is marked Hub-owned (`sso-callback`, `layout.tsx`;
  ADR-007).

  Two terms, kept apart:
  - **«Named»** means that `/api/auth/me` returns a user. That route checks that the session cookies
    (`tec_access_token`, `tec_user`) are **present**; it does not check that the token is still valid.
    [Code Verified: the template's `me/route.ts`, `counted-once.ts` (`currentUsername` reads `/api/auth/me`;
    `wasCounted` is false for an unnamed visitor).]
  - **«Pi sign-in in this app»** means that `Pi.authenticate` runs and succeeds here: something the code does.
    **«A visit Pi credits»** is Pi's decision, and it is not visible from the code. Pi's domain claim counts
    unique KYC'd pioneers who signed in with Pi in the app; whether a second sign-in by the same person on the
    same day changes anything is Pi's rule. That is to be confirmed from Pi Browser or Pi's own data, not
    assumed.

  | Case | Pi sign-in in this app | The platform's count (`ArrivalReport`) |
  |---|---|---|
  | **Direct open** (its own link), the person not signed in here today on this device | **Yes.** The warm-up runs `Pi.authenticate`, and the day is remembered | **Yes**, after that sign-in |
  | **Opened from the Hub, standalone** (the grid, Founding 100, the campaign, the Quest), the same condition | **Yes**, as a direct open | **Yes** |
  | **Either of the above, the person *named* and already signed in here today** on this device | **No.** The handshake is skipped (`wasCounted`) | **Yes.** `announceCountedVisit()` reports it without a handshake |
  | **Either of the above, *not named*** (no session cookies), even if signed in here earlier today | **Yes.** An unnamed visitor always signs in; that is also how they log in | **Yes** |
  | **Hub-referrer entry** (the app sent to the Hub and back, same tab) | **No.** A Hub-owned Pi session is never authenticated in (ADR-007) | **No.** It reports only after a Pi sign-in in this app (F3, #47) |
  | **Sign-in again after an expiry**, when the app signs itself in (`self-sign-in`, which runs when `/api/auth/me` does not name the person) | **Yes**, a sign-in runs. **Whether Pi credits another visit** that day, when the person was already signed in earlier, **is not shown by the code** | **Yes**, unless one was already sent from this tab in the last 10 minutes |
  | **Sign-in again after an expiry**, when the app sends the person to the Hub and back | **No**, as for a Hub-referrer entry | **No** |

  **The case the table had flagged, settled for production.** «Named» checks that the cookies are present, not
  that the token is valid. That would matter if the access token expired while the session cookies were still
  present. In production, the session cookies expire after **24 hours**, while the access token's configured lifetime is
  **7 days**. This removes the specific expiry-order gap described above, assuming the token has not otherwise
  become invalid (for example, a changed signing secret). A change to either lifetime reopens this; the expiry
  acceptance test keeps the case.

  **An open security point, not decided here.** A 7-day access token is a bearer credential for a week: one
  that is copied keeps working for up to 7 days, and a sign-out does not revoke it (§4). It also weakens what
  refresh rotation adds, because the access token alone lasts as long as the refresh token. Shortening it is a
  separate decision, with its own design. **Do not change it as a quick fix:** with a short access token, any
  path that cannot renew would end sessions early.

  **No double count:** at most one arrival per tab per 10 minutes, which the backend upserts; and at most one
  remembered Pi sign-in per device per day once the person is named. Whether Pi counts a second handshake of the
  same person on the same day is Pi's rule, and it is not visible from the code.

  **What follows for Option B.** Requirement 3 holds for every way the Hub opens an app today. A visit is lost
  only when an app sends the person to the Hub and back in the same tab. So when a session expires in an app
  that was opened standalone, the app should sign itself in again with Pi (`self-sign-in`), not send the person
  to the Hub: that is the path that keeps the visit counted;
- no sign-in loop; the one-attempt-per-10-minutes guard works;
- no refresh token stored in an app (bar the temporary exceptions, §2 B 4);
- **Ecommerce, unproven.** It has its own Pi sign-in, but no automatic `self-sign-in`. It does not pass the
  direct-visit expiry test just because it has a Pi sign-in. Before any change for Ecommerce under this
  decision, decide one of two: it takes the template's `self-sign-in`, or its own path is specified and tested
  against the same requirements;
- **No Silent Failure:** a page whose essential data failed to load never shows an empty or «loaded» state.
  It shows a clear error with an action: «try again» for a temporary failure; «sign in» (or back to the Hub)
  for an ended session.

**Not decided by this choice:**
- **The temporary exceptions stay temporary.** Commerce, Assets and Ecommerce do not keep a refresh token
  permanently without a separate decision (§2 B 4).
- Commerce #101 stays open. It is not closed, and its route is not removed, until its callers are reviewed.
- Each removal in §2 B 1 – 2 keeps its two conditions, (a) and (b).
- **C5's helpers: no caller was found within the scope searched.** That scope was `refreshAccessToken()` /
  `fetchWithAuth()` in the template, the 20 fleet apps, the Hub, Commerce, Assets and Ecommerce, plus any
  import of tec-auth's copy from those trees (session-69 §65, with the commits searched). It is checked again
  at the time of any removal.
  - **tec-auth is a separate case.** Inside the package (`main` `fb447fc`), `fetchWithAuth()` calls
    `refreshAccessToken()`, and both are exported from `src/index.ts` as the package's public API. Removing
    them there is a breaking change, so it needs a major version and its own proof that no consumer depends on
    them. It is not removed under this decision alone.
- **Commerce's page design** (it fails silently after a refused refresh today) is the next document, written
  under this decision.

## 3a. Recommendation (Claude) — kept as written before the decision

**Option B as the direction — not yet a decision**, with Commerce, Assets and Ecommerce as
temporary exceptions, each proven before it is kept (§2, Option B, 4). Reasons:
- It matches what the apps actually do today — this is a removal of dead code, not a new
  behaviour.
- Option A's prerequisites (revoke on logout, the 30-day cap, concurrent spends) are not
  built; shipping a refresh token into ~20 more apps before them widens the exposure the
  rotation design exists to close.
- Option A stays open: once the rotation work is in production and the exchange-code
  design is done, it can be revisited with those guarantees in place.

## 4. Not decided here — and not done by approving this document

Approving this document builds none of the following; each stays separate work in
auth-service, tracked on its own:
- revoke on logout;
- the access token's lifetime: 7 days in production (§3, the open security point);
- the 30-day overall session cap;
- concurrent spends of one refresh token (#583's claim).

Also not decided here:

- Whether the Hub should ever hand a refresh token to an app (an SSO contract change —
  needs an ADR).
- The 30-day cap and revoke-on-logout (auth-service; the rotation design).
- The `tec_user` account id after auth-service moves a session (Commerce #101 records it).
