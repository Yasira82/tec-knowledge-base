# TEC-SDK architecture review: `async_hooks` in the browser entry

**Status: [Draft], documentation only, pending decision.** Written 15 Dec 2026 for the payment review (see `PAYMENT_REVIEW_LEDGER_2026-12-15.md`, document D-SDK-AH). No SDK code was changed for this review, nothing was published, and 2.0.0 is not approved.
Truth state: [Code Verified] on the TEC-SDK proposal branch (local, head `7097479`, base `b6f6d66`) and on the published 1.2.2, 1.3.0 and 1.4.0 tarballs, 15 Dec 2026. Nothing here is Runtime Verified.

This is the same root cause as the Hub and Ecommerce `next build` failures in the six-app compatibility round (ledger round 4.1). It is **one fix in TEC-SDK**, and that round stays open until the fix is re-tested in all six apps.

## 1. Root cause (verified)

- `src/core/token-store.ts:14` — `import { AsyncLocalStorage } from 'async_hooks';`
- `src/core/token-store.ts:66` — `export const requestScopedStore = new AsyncLocalStorage<…>();`
  This runs **at module load**, so it is a real side effect even though `package.json` says
  `"sideEffects": false`. Tree-shaking cannot remove the import; webpack must resolve
  `async_hooks` for the client bundle and fails (`Module not found: Can't resolve 'async_hooks'`).
- `tsup.config.ts` has one entry (`src/index.ts`), and `src/index.ts:79` re-exports
  `RequestScopedTokenStore, requestScopedStore`. So every consumer, browser included, pulls the
  module in through `BaseClient` → `createTokenStore` (`src/api/baseClient.ts:8,73`).

### History
- Introduced in commit `4bd38b7` (2026-04-11, "Refactor ServerTokenStore for per-request isolation").
- Published versions: 1.2.2 (2026-04-03) has **no** `async_hooks` in dist; first published in
  **1.3.0** (2026-06-20); present in 1.3.1 and 1.4.0. The 2.0.0 proposal did not touch it.

## 2. Who actually uses the Node-only part

Search of all six apps' `src/` (tests excluded): **no app** imports `RequestScopedTokenStore`,
`requestScopedStore`, `ServerTokenStore`, `BrowserTokenStore` or `createTokenStore`, and no app
passes a `tokenStore` to `TecSdk`. `tec-core-backend` does not depend on the SDK at all.
So the request-scoped store has **zero consumers today**. Every app gets the default
`createTokenStore()`, which never used `AsyncLocalStorage` (browser → `localStorage`,
server → per-instance `Map`).

Note: the file header says "Server → AsyncLocalStorage per-request Map (via ServerTokenStore)".
That is wrong — `ServerTokenStore` is a plain `Map`. Only `RequestScopedTokenStore` uses ALS.

## 3. Options

### A. Subpath entry for Node-only code (recommended)
- Move `RequestScopedTokenStore` + `requestScopedStore` to `src/core/token-store.node.ts`.
  `token-store.ts` keeps `TokenStore`, `BrowserTokenStore`, `ServerTokenStore`, `createTokenStore`
  and imports nothing from Node.
- New entry `src/node.ts` = `export * from './index'` + the request-scoped exports.
- `tsup` entries: `index`, `node`. Package `exports`:
  - `"."` → browser-safe build (import/require, per-condition types as in R6).
  - `"./node"` → `{ "node": { import, require, types } }` only — no `browser`/`default`, so a
    client import of `@yasser172/tec-sdk/node` fails loudly at build time instead of silently.
- Breaking: `requestScopedStore` / `RequestScopedTokenStore` leave the root export. Acceptable in a
  major (2.0.0) and has no consumers (section 2).
- Pros: one set of types per entry; TypeScript resolves it with no `customConditions`; the
  dependency on `async_hooks` is explicit in the import path; easy to test.
- Cons: one more subpath to document.

### B. Same root, export conditions (`"browser"` vs `"node"`)
- Two builds behind `"."`; `"browser"` build omits the request-scoped exports.
- Cons: the two builds have **different public surfaces under one name**; TypeScript does not
  apply the `browser` condition by default, so types and runtime can disagree; Next.js picks
  conditions per layer (client / server / edge), so the same import gives different exports in
  server components vs client components — hard to reason about on a payment path.
- Viable only if the reviewer requires one import path; then the request-scoped exports should be
  stubs that throw in the browser build so types stay identical.

### C. Lazy / guarded import of `async_hooks` inside the class
- e.g. `globalThis.AsyncLocalStorage` or a runtime `require`. Bundlers still see or polyfill it,
  behaviour depends on the runtime, and it hides the dependency. **Not recommended.**

### D. App-side `resolve.fallback: { async_hooks: false }`
- Rejected (reviewer agrees): hides the problem; any code path that reached ALS in the browser
  would get `undefined` instead of an error.

## 4. Token Store impact of option A

| Item | Change | Effect on apps |
|---|---|---|
| `createTokenStore()` default | none | none — same behaviour as today |
| `BrowserTokenStore` (localStorage) | none | none |
| `ServerTokenStore` (per-instance Map) | none | none |
| `RequestScopedTokenStore` / `requestScopedStore` | moved to `@yasser172/tec-sdk/node` | none (no consumers) |
| `sideEffects: false` | becomes accurate (root entry no longer has a load-time side effect) | none |

Related findings raised with this review (kept short here; full details are held in the private review record until they are fixed):

| Id | Area | Severity | State |
|---|---|---|---|
| F1 | Hub: the browser SDK client has no usable gateway URL or auth, so its recovery step cannot succeed | Medium | open, fallback-safety round |
| F2 | Ecommerce: the browser SDK call may be refused by the app's CSRF guard (static reading, not run) | Low | open, fallback-safety round |
| F3 | Frontends turn a failed payment recovery into a cancel | High | open, see `FRONTEND_RESOLVE_CANCEL_FALLBACK_2026-12-15.md` |
| F4 | The default browser token store keeps a bearer token in `localStorage` (since 1.3.0), which conflicts with the HttpOnly-cookie rule; no app writes it today | Medium | open, decide together with the token-store change |

## 5. Proposed verification for the SDK build fix (when approved)
1. Unit: existing 212 tests + tests for `token-store.node.ts`.
2. Static guard in CI/test: `dist/index.mjs` and `dist/index.js` contain no `async_hooks`.
3. Bundle guard: esbuild `platform: 'browser'` bundle of `dist/index.mjs` succeeds.
4. Types: the 5-consumer tarball check (R6 script) for `"."` and `"./node"`; a browser-only
   consumer importing `./node` must fail.
5. Apps: `next build` in Hub and Ecommerce with the packed tarball; the other four again.
6. Lockfiles/`package.json` unchanged; nothing pushed or published.

## 6. Decisions needed
1. Option A (subpath `./node`) or B (conditions on `"."`)?
2. Name of the subpath: `./node` or `./server`?
3. Keep `RequestScopedTokenStore` at all? It has no consumers; removing it in 2.0.0 is also possible
   and would delete `async_hooks` from the SDK entirely (simplest fix).

## 7. Reviewer position (15 Dec 2026)

- Prefer option A (`./node`); option B not preferred; C and D rejected. `resolve.fallback` is not used to hide the problem.
- Lean towards deleting `RequestScopedTokenStore` in 2.0.0 if no external consumer needs it; otherwise move it to `./node`.
- The root browser entry must not import `async_hooks` in any option.
- The fix is not finished before the package checks and the six-app re-run (section 5) pass.
