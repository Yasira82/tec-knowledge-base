# Payment State Integrity (PSI): spec v17 record

**Status: [Draft]. Spec v17 approved by the reviewer as a spec only; the Draft implementation is local and not approved for merge, deploy or any Railway change.** Written 15 Dec 2026 for the payment review (ledger group 1).
This is a record of the approved design, its evidence and its open decisions. The full spec text (110 KB, `spec-payment-state-integrity-v17.md`, sha256 `a478b65ad74d4c8b407ba79335d78f32a37eab13f18ca987df6f4311161adb65`) and the M1/M2 report (sha256 `7cbf64d71a0c12d86a3710bbba10d73c119920495645336d9bb878e0bd87dc24`) are kept in the private review record: they describe production code paths in detail and are published here only once the work has merged.
Truth state: [Code Verified] on Tec-core-backend `main` `fa748be` and the local branch `claude/payment-state-integrity` (`54b7bc9`), 15 Dec 2026. Nothing here is Runtime Verified.

## 1. Purpose and scope

PSI makes every write to a payment's state go through one state layer, so that a payment can only move along the state machine, a completion is claimed durably before Pi is asked to complete it, and a payment that ends in a terminal state on Pi but not here is detected and raised as an alert.
- Service: tec-payment-service only. Base: `fa748be`.
- Out of scope: owner checks (stay in #591), `pi-api.ts`, `package.json` / `package-lock.json`, the payer-check mode, the apps, A2U.
- Order (owner's decision, 15 Dec 2026, 01:28 Cairo): PSI is its own PR and merges first; #591 is then rebased on it and re-tested.

## 2. Design (sections of the spec)

| Section | Content |
|---|---|
| A1 Durable completion claim | six new `payments` columns (claim id, since, txid, attempts, recovery hold, hold since); a CHECK added `NOT VALID` then validated; a claim taken before Pi `/complete`; a lease for stale claims |
| R Reconcile integrity | reconcile finalizes only through the state layer; conditional writes; no change means skipped |
| One state layer | new `src/services/payment-state.ts`; every controller and reconcile path uses it |
| A3 Terminal-state detection | a queue of Pi checks, leasing with atomic failure counting, a backfill audit with a fenced finish |
| Alerts | `payment_alerts` table with durable delivery to Sentry, gauges and counters |
| Admin | one read-only `GET /admin/payment-holds` (admin only); any admin close is a later, separate PR |

Migrations: A (`20261215000000_payment_state_integrity`: columns, CHECK `NOT VALID`, tables `payment_pi_checks`, `payment_alerts`, `payment_maintenance_state`) and B (`..._validate`: `VALIDATE CONSTRAINT` only).

## 3. Evidence

| Evidence | Result |
|---|---|
| M1 migration timing and locks, on the real production row count (2,137) and on 1,000,000 rows | PASS (reviewer, ~03:50Z) |
| M2 failure and recovery on fresh copies | PASS |
| Draft `a479ba5`: jest 605 + 41 skipped; real PostgreSQL 41/41 on two fresh DBs; `tsc` 0; `prisma migrate diff` no difference; existing data (5,000 rows) unchanged by the migrations | recorded |
| P1 fix `54b7bc9` (Pi's status flags read strictly; an unknown shape changes nothing): jest 639 + 60 skipped; real PostgreSQL 60/60 on two fresh DBs; `tsc` 0 | recorded |
| PSI test-only isolation v2 (`88ac7ee`, no TRUNCATE, per-run identity) | 60/60 twice on the same DB, 0 rows left; accepted as test-only, not applied |

The test databases were not kept. Every result must be re-run on the final branch before merge.

## 4. Open decisions (owner and reviewer)

1. Case A with no local payment: 404, no `/complete`.
2. Local cancel before the Pi cancel.
3. Local `created` with Pi completed: `INVALID_STATUS`.
4. An unknown answer in the terminal-state check: no hold.
5. Missing txid or direction: `identity_mismatch`.
6. Time zone: UTC assumption.
7. Recovery with unknown Pi flags: 502 `PI_UNKNOWN_FLAGS`.
8. Reconcile with unknown Pi flags: skipped, retried next run, logged; should repeated unknown reads raise a durable alert?

Also open: a failed migration needs a manual `prisma migrate resolve` on Railway, which is the owner's call; asking Pi in writing about a repeated `/complete` and whether a cancellation is final (owner's call).
