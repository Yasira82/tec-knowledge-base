# Frontend payment recovery: a failed resolve must not become a cancel

**Status: [Draft], finding only. No frontend code was changed.** Written 15 Dec 2026 for the payment review (ledger item 2.4, finding F3). Severity: High (a temporary failure can cancel a payment the user meant to make). It is a condition for approving the full payment integration, not a PR on its own.
Truth state: [Code Verified] on each app's `main`, 15 Dec 2026. Nothing here is Runtime Verified.

## What happens

When Pi reports an incomplete payment at sign-in, some apps run a three-step chain in the browser: (1) the app's own resolve route, (2) the SDK's `resolveIncomplete`, (3) a cancel. A temporary failure in step 1 (Pi timeout, 503, network) can therefore end in step 3.

| App | Chain |
|---|---|
| Hub (tec-app) | resolve → SDK → cancel; step 2 cannot succeed from the browser today (finding F1), so step 3 is the real path after a failure |
| Template | same chain, but the file is not in any client import graph (dead code) |
| Ecommerce | resolve → SDK, no cancel step; step 2 may be refused by the app's CSRF guard (F2, static reading) |
| Commerce, Assets | step 2 is a local stub; the cancel is never reached |
| Life | one best-effort resolve, no fallback |

## Direction (to be reviewed; nothing built)

- A failed resolve leaves the payment as it is. Only an explicit backend answer may lead to a cancel.
- Recovery runs server-side (BFF to Gateway), not from browser SDK calls.
- The consumer rules in `PAYMENT_API_ERROR_CONTRACT_DRAFT_2026-12-15.md` apply: branch on `error.code`, retry only a 503 with `Retry-After`, an error never means the payment changed.
- Each app gets its own PR, reviewed separately; the Hub change goes with SDK 2.0.0.
