# Payment service: API error contract (draft)

**Status: [Draft], for review.** Written 15 Dec 2026 in the payment review (ledger group 2). It describes the contract of the trial branch that rebases #591 (owner checks) on Payment State Integrity (local head `e194951`). **It applies only once that work merges; it does not describe what production (`fa748be`) answers today.**
Truth state: [Code Verified] on the local trial branch, 15 Dec 2026. Nothing here is Runtime Verified.
Open: the `SERVICE_NOT_CONFIGURED` 500 change alters a production answer and ships only with the owner's explicit approval.

Every error body has the same shape:

```json
{ "success": false, "error": { "code": "STRING", "message": "human text" } }
```

Rules for consumers (BFF routes, frontends, the SDK):

1. **Branch on `error.code`, not on the HTTP status.** Two codes can share a status (502 is used by five codes), and one code is never reused for a different meaning. `message` is for people and may change.
2. **Retry only when the answer is 503 with `Retry-After`.** Wait at least that many seconds. No other answer from these endpoints gets better by retrying it.
3. **An error never means the payment changed.** On every error below, the payment row and the Pi payment are exactly as they were, except where the table says otherwise.
4. **A payment that belongs to someone else is answered exactly like a missing one** (`404 NOT_FOUND`). The refusal is written to the audit log as `caller_not_owner`, with the operation and the caller's user id only.

## POST /payments/resolve-incomplete

Gateway path: `/api/payment/resolve-incomplete`. Body: `{ "pi_payment_id": string }`, optional `pi_access_token` (needed only to release a Pi payment that has no row here).

### Answers before Pi is called

| HTTP | code | When | Retry |
|---|---|---|---|
| 400 | `VALIDATION_ERROR` | `pi_payment_id` missing or invalid | no |
| 500 | `SERVICE_NOT_CONFIGURED` | the service has no Pi key at all | no, no `Retry-After` |
| 404 | `NOT_FOUND` | the linked row belongs to another user (audited, action `resolve`) | no |
| 409 | `TERMINAL_STATE` | the linked row is already completed, failed or cancelled | no |
| 409 | `COMPLETION_IN_PROGRESS` | a `/complete` holds the claim on the row; reconcile settles it | no |

### Reading the payment from Pi failed (R3 classification)

Nothing is written and nothing is cancelled in any of these.

| Class | Cause | HTTP | code | Retry-After |
|---|---|---|---|---|
| transient | timeout, network failure, circuit open, Pi 5xx, Pi 408 | 503 | `PI_UNAVAILABLE` | 60 |
| rate_limit | Pi 429 | 503 | `PI_RATE_LIMITED` (new) | 60 |
| config | this service has no Pi key for the payment's network | 500 | `SERVICE_NOT_CONFIGURED` | none |
| auth | Pi 401 / 403: Pi refused this service's key | 502 | `PI_AUTH_FAILED` (new) | none |
| pi_answer | any other Pi answer, `payment_not_found` included | 502 | `PI_API_ERROR` | none |
| unknown | anything else | 502 | `PI_API_ERROR` | none |

`PI_AUTH_FAILED` is a 502, not a 401, on purpose: a 401 tells the BFF the user's own session expired, and it would refresh the user's token and retry for a problem that is ours.

### Pi answered

| HTTP | code / action | When |
|---|---|---|
| 502 | `PI_API_ERROR` | Pi answered about a different payment, or a verified/completed payment has no txid |
| 502 | `PI_UNKNOWN_FLAGS` | Pi's five status flags are not all real booleans; nothing changed |
| 200 | `action: completed` | Case A: verified on Pi, completed here, one `payment.completed.v1` |
| 200 | `action: already_completed` | Case B: completed on Pi (or by a concurrent request); no second event |
| 200 | `action: cancelled_on_pi` | Case C: cancelled here first, then on Pi; or an unlinked payment released for its proven payer |
| 200 | `action: no_action_needed` | unlinked payment already completed or cancelled on Pi |
| 409 | `INVALID_STATUS` | the row moved before the claim or the write; Pi was not asked to complete |
| 409 | `COMPLETION_IN_PROGRESS` | the claim was taken while Pi was read |
| 500 | `COMPLETE_FAILED` | Case A: Pi `/complete` failed; reconcile settles it |
| 404 | `NOT_FOUND` | Case A with no linked row: not completed on Pi blind |
| 409 | `PI_DIRECTION_INVALID` | unlinked payment is a payout (`app_to_user`) |
| 409 | `PAYMENT_NOT_LINKED` | unlinked payment already approved by a TEC service; left for review |

### Unlinked payment: proving the payer

| HTTP | code | When | Retry |
|---|---|---|---|
| 409 | `PI_PAYER_UNVERIFIED` | no `pi_access_token` sent | no: sign in with Pi again |
| 403 | `PI_PAYER_MISMATCH` (`reason`: `pi_uid_not_payer` / `pi_username_not_account`) | the token's Pioneer did not make this payment | no |
| 401 | `PI_SIGNIN_EXPIRED` | Pi says the token expired | no: sign in with Pi again |
| 403 | `PI_SIGNIN_REJECTED` | Pi refused the token | no |
| 503 | `PI_UNAVAILABLE` | Pi `/v2/me` unreachable, timed out or 5xx | yes, after `Retry-After` |
| 502 | `PI_ME_FAILED` | any other `/v2/me` failure | no |

Pi is never asked to cancel unless the payer is proven.

### Anything else

| HTTP | code |
|---|---|
| 500 | `INTERNAL_ERROR` |

## Cancel and fail (POST /payments/cancel, /payments/fail)

| HTTP | code | When |
|---|---|---|
| 404 | `NOT_FOUND` | missing, or another user's payment (audited, action `cancel` / `fail`) |
| 409 | `COMPLETION_IN_PROGRESS` | a `/complete` holds the claim |
| 409 | `INVALID_STATUS` | the state machine does not allow it, or the row changed concurrently |

## Codes that are new with this work

`PI_RATE_LIMITED`, `PI_AUTH_FAILED`, `PI_UNKNOWN_FLAGS` and `COMPLETION_IN_PROGRESS`.

## SERVICE_NOT_CONFIGURED (reviewer decision, Dec 15)

`SERVICE_NOT_CONFIGURED` is always **500 with no `Retry-After`** and is never retried automatically: the service has no Pi key at all, or no key for the payment's network. Both are configuration errors that waiting cannot fix. This holds on approve, complete and resolve-incomplete.

This changes what production returns today (approve, complete and the first check of resolve-incomplete answer 503). It ships only with the owner's explicit approval.
