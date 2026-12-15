# TEC-SDK 2.0.0: decisions and compatibility record

**Status: [Draft], proposal only. 2.0.0 is not approved, not bumped and not published.** Written 15 Dec 2026 for the payment review (ledger group 3 and round 4.1).
Truth state: [Code Verified] on the local TEC-SDK branch `proposal/resolve-incomplete-retry` (base `b6f6d66` = the 1.4.0 line, head `7097479`) and on the six app repos' `main`, 15 Dec 2026. Published latest on npm: 1.4.0.

## 1. Commits on the proposal branch (local; restorable from the private git bundle)

| Commit | Change | Review state |
|---|---|---|
| `5c71b33` | `resolveIncomplete` posts `pi_payment_id` to `/api/payment/resolve-incomplete` and returns `{ action }` | accepted (R4) |
| `9f47041` | `resolveIncomplete` retries only a 503 with `Retry-After` ≤ 5 s, once; a 429 is never retried | accepted (R5) |
| `73da2c7` | per-condition `types` in `package.json` `exports` (ESM gets `index.d.mts`, CJS gets `index.d.ts`) | accepted, closed (R6) |
| `ba1d092` | **Option A:** removes `createPayment`, `approvePayment`, `completePayment`, `cancelPayment`, `getPayment`, `listUserPayments` and the `Payment` / `PaymentSchema` / `TecPayment` types | accepted |
| `7097479` | README examples for `resolveIncomplete` as valid TypeScript | accepted |

Tests at `ba1d092`: jest 19/19 suites, 212/212; `tsc --noEmit` 0 errors.

## 2. Why 2.0.0 (SemVer)

| Change | Breaking? |
|---|---|
| `resolveIncomplete` returns `{ action }` instead of `Payment` (`result.status` no longer exists) | yes, for TypeScript callers |
| the six legacy methods removed | yes |
| `resolveIncomplete` now reaches the real route; the old call could not succeed | behaviour fix |
| retry only on 503 + `Retry-After` | behaviour change, fewer calls |
| `TecSdkError` gains optional `code` and `retryAfterMs`; new exports `parseRetryAfter`, `ServerDirectedRetryOptions` | no |

## 3. The six methods: remove (A) or rewrite (B)

A static audit found that the six `PaymentClient` methods call paths the Gateway does not serve, and that no app calls them in production (each app calls the Gateway from its own BFF routes). One dead caller existed in the Hub (`getPaymentStatus`).
- **Decision: Option A, remove them in 2.0.0.** Owner's word "اشيلهم", 15 Dec 2026, 09:29 Cairo; reviewer-recommended.
- Correct server-side methods may return later as an additive change (2.1.0), in their own round, after the backend idempotency review.

## 4. Six-app compatibility round (15 Dec 2026, owner's "نزّلهم")

Method: `npm ci --ignore-scripts` on each app's own lockfile, then the packed proposal tarball installed with `--no-save`. Lockfiles and `package.json` byte-identical before and after in all six.

| App | Base | tsc | tests | `next build` | App commits needed |
|---|---|---|---|---|---|
| Hub (tec-app) | `88cc3a7` | pass | 3337/3338 (one date test fails on `main` too, outside the SDK) | **fail: `async_hooks`** | `c9abdc8` (remove dead `getPaymentStatus`), `a256867` (`result.action`) |
| Ecommerce | `80c4d36` | pass | 248/248 | **fail: `async_hooks`** | `e8e6d40` (`result.action`) |
| Template | `834811a` | pass | 227/227 | pass | `eb4b09a` (`result.action`) |
| Assets | `a27e2b3` | pass | 328/328 | pass (needs `NEXT_PUBLIC_PI_SANDBOX=false`, its own guard) | none |
| Commerce | `9fe7c94` | pass | 498/498 | pass | none |
| Life | `f72ff9e` | pass | 1790/1790 | pass | none |

- The `async_hooks` failure also happens with the published 1.4.0, and not with 1.2.2: it is not caused by 2.0.0. See `TEC_SDK_ASYNC_HOOKS_ARCH_REVIEW_2026-12-15.md`.
- The `result.action` app changes are accepted only together with the SDK bump, never on their own.
- No production call of the six removed methods was found in any app.

## 5. Gates before 2.0.0 (reviewer)

1. The `async_hooks` decision and SDK build fix (one fix, in TEC-SDK).
2. Hub and Ecommerce rebuilt; then all six apps again (tsc, tests, `next build`).
3. Fallback safety in the apps (`FRONTEND_RESOLVE_CANCEL_FALLBACK_2026-12-15.md`).
4. Final compatibility gate, Gateway end-to-end check, independent review.
5. Bump and publish: the owner's decision. No app receives 2.0.0 on its own.

Open, Low: the package's `.d.ts` needs `@types/node` in consumers.
