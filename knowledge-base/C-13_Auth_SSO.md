# C-13 — AUTH & SSO ARCHITECTURE
## Pi Login → JWT → Cookies → Cross-App SSO

> **Truth State:** `[Current State]`
> **Governance State:** `[Governance Approved]`
> **Verification:** `[Code Verified]`
> Last verified against code: 2026-11-30 (tec-app `main` 3aeabd8, Tec-Zone `main` f662c4c,
> tec-template-base `main` 27ef05a, tec-core-backend `main` 447138e, tec-auth 1.2.0 1723a85).
> **Law:** the cookie attributes and the login/landing mechanics are governed by **C-123**
> (Runtime Verified). Where this document and C-123 differ, C-123 wins.

---

## 1. AUTH FLOW (Hub self-login)

```
Pi Browser
  1. Pi.authenticate(['username','payments'], onIncomplete)      (via PiRuntime / PAL)
       └─ may never answer when Pi's app context belongs to another app — C-123 §9
  2. POST /api/auth/pi-login (BFF) ──► gateway ──► auth-service: verify via Pi /v2/me
       ↳ response: user + ONE-TIME ssoToken
       ↳ cookies are also set here, but NEVER relied upon (C-123 LAW 1: XHR Set-Cookie)
  3. TOP-LEVEL navigation → GET /api/auth/sso-callback?token=…&redirect=…
  4. sso-callback verifies (issuer tec.pi, audience allowlist, jti replay-guard)
       → returns a 200 HTML landing page — the session cookies ride THIS response
         (C-123 LAW 2: cookies on a 3xx are dropped)
  5. Landing script: GET /api/auth/me → 200 → location.replace(redirect)
```

The session is four cookies (C-123 §2 — LOCKED):

| Cookie | httpOnly | TTL |
|---|---|---|
| `tec_access_token` | false | 24h |
| `tec_refresh_token` | **true** | 7d |
| `tec_user` | false | 24h |
| `tec_csrf` | false | 24h |

All four: `Secure; SameSite=None; Partitioned; Path=/` — never `lax` (C-123 LAW 3).
A refresh re-issues `tec_access_token` **together with** `tec_user` and `tec_csrf` —
renewing the token alone produced a half session a day after sign-in (fixed fleet-wide
2026-09-24). The apps (template, Zone) copy both values, never invent them. **The Hub
differs:** its refresh issues a **new** random `tec_csrf`, and copies `tec_user` except for
one field — after auth-service moves a session from a duplicate account to the Pioneer's
oldest one (tec-core-backend #395/#396), the cookie carries that account's `id`.

---

## 2. SSO FLOW (Cross-App)

```
User on <app>.tecosystem.app without a whole session (token AND tec_user — §4)
  │
  ▼
middleware → the app's landing → ssoRedirect → hub.tecosystem.app/api/auth/sso
                                                 ?target=https://<app>.tecosystem.app/app
  │
  ├─ Hub HAS a session:
  │    SignJWT({ accessToken, user }) HS256, aud = the target's allowed origin, jti, exp 5m
  │    → 307 to <app>/api/auth/sso-callback?token=…&redirect=<path>
  │    → 200 HTML landing (cookies on the 200) → /api/auth/me → the app
  │
  └─ Hub has NO session in this context (Pi Browser contexts have separate jars — C-123 §7):
       → 307 to hub.tecosystem.app/?returnTo=<target>
         (only when target is an allowed app ORIGIN — isAllowedAppUrl, never a prefix)
       → "Sign in with Pi" → pi-login → back through /api/auth/sso?target=<returnTo>
         (re-validated there) → the app the user was going to   [tec-app #253]
```

Invalid or non-allowlisted `target` → `400 invalid_target` with the rejected value named.

---

## 3. COOKIE SCOPE

```
COOKIE_DOMAIN = .tecosystem.app   (env, per deployment)

cookieDomainFor(host, configured):
  host is COOKIE_DOMAIN or a subdomain of it → Domain=.tecosystem.app
  otherwise (e.g. a *.vercel.app preview)     → host-only (no Domain attribute)
```

A `Domain` the host is not under is rejected silently by the browser, which is why the
fallback is host-only rather than "always set it". All apps share `JWT_SECRET` and
`JWT_REFRESH_SECRET` with the auth service; SSO is needed only when the app's own
cookies are absent.

---

## 4. SESSION CHECK — a session is BOTH cookies

**The apps have no page guard in `middleware.ts`, on purpose** (template and Zone since
2026-09-26 — C-123 §7, §9, §11). A guard sent a session-less visit away — to `/`, then into
the Hub's SSO — and a visit opened standalone with Pi bound to the app never came back.
Instead:
- `/app` shows the door, `SignInGate`, before any screen when there is no session
  (C-123 §10); a visit from the Hub goes straight through;
- every BFF route re-checks the session server-side (P6).

A session is **`tec_access_token` AND `tec_user`**, as `/api/auth/me` defines it. In the apps
it answers `401` with a `reason`: `no_token` · `no_user` · `bad_user` (never token data), and
Settings shows that word when it says "Not signed in".

**The Hub** keeps a page guard in `middleware.ts`: a protected route without
`tec_access_token` is redirected to `/?redirect=<path>` (it checks the token only). Its
`/api/auth/me` answers `401` without a `reason`.

---

## 5. JWT VERIFICATION

```typescript
// Backend and BFF
jwt.verify(token, process.env.JWT_SECRET, {
  algorithms: ['HS256']  // ✅ ALWAYS specify algorithms
});

// ❌ NEVER
jwt.decode(token)  // Policy CI blocks this
```

---

## 6. @yasser172/tec-auth PACKAGE (v1.2.0)

Exports the client helpers every app uses — `usePiAuth`, `ssoRedirect` / `buildSsoUrl`,
`loginWithPi`, `refreshAccessToken`, `fetchWithAuth`, `logout` — and a
`createAuthMiddleware` under `@yasser172/tec-auth/middleware`.

**No app currently uses `createAuthMiddleware`.** Each app carries its own `middleware.ts`
from `tec-template-base` (CSRF §7; no page guard — §4). Change the guard there, per app, or
move the fleet onto the package in one coordinated change — not half of each.

---

## 7. CSRF PROTECTION — middleware only

```
A state-changing request (POST/PUT/PATCH/DELETE) on a CSRF-protected path is trusted when:
  1. double-submit: tec_csrf cookie === x-csrf-token header (timing-safe), OR
  2. first-party:   Origin host === Host, or Origin host ends with .tecosystem.app
Otherwise → 403.
```

- Enforced in **`middleware.ts` and nowhere else** (C-12 §11). A route handler must never
  compare cookie to header itself — that 403'd legitimate Mode-2 payments in Pi Browser.
- Payment routes are **not** exempt; the first-party rule is what lets them through.

---

## 10. REDIS BLACKLIST

```typescript
// auth.service.ts — a used refresh token is refused, then blacklisted for the rest of its life
if (await redis.get(`blacklist:${refreshToken}`)) throw new UnauthorizedException('Refresh token already used');
const ttl = payload.exp - Math.floor(Date.now() / 1000);
if (ttl > 0) await redis.setex(`blacklist:${refreshToken}`, ttl, '1');

// main.ts — startup guard, UNCONDITIONAL (not production-only; C-47 §12)
if (!process.env.REDIS_URL) { logger.fatal('FATAL: REDIS_URL must be configured …'); process.exit(1); }
```

Access tokens are blacklisted on logout the same way (`blacklist:<token>`), and the auth
middleware refuses a blacklisted token.
