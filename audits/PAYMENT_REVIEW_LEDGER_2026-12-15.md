# Payment review, 14–15 Dec 2026: engineering recovery ledger

**Status: [Draft], the recovery record for the payment review. Documentation only: no code, no deploy.** Written 15 Dec 2026 at the reviewer's request, after the reviewer froze new changes until past work is recorded.
Truth state: PR and commit facts [Code Verified] on GitHub and on the restored git bundles, 15 Dec 2026. Test results are as reported in each round and are **not** a proof for the final merge: they must be re-run on the final branches.

**Rule.** A local result is not approved because it passed. An item counts as recorded only when its evidence is in a reviewed PR or here.

**Recovery audit.** `PAYMENT_REVIEW_RECOVERY_AUDIT_2026-12-15.md` (15 Dec) verifies this record.

**Where the evidence is.** Reports, diffs and test logs (207 files) stay in the private review record, not in this public KB. `PAYMENT_REVIEW_EVIDENCE_INDEX_2026-12-15.md` lists each file with its round and sha256. Local commits are kept as five verified git bundles (section 2).

**Security findings.** Findings that are still open in production are listed in section 7 by id, area and severity only. Their details are held privately until the fix is merged.

## 1. Resume point (start here)

| Repo | Ref | State | Next allowed step |
|---|---|---|---|
| Tec-core-backend | `claude/payment-state-integrity` @ `54b7bc9` (base `fa748be`) | PSI Draft implementation of spec v17 + P1 fix; local | Decisions 1–8 (`PAYMENT_STATE_INTEGRITY_SPEC_v17_2026-12-15.md` §4), then a Draft PR on the owner's word |
| Tec-core-backend | `trial/591-on-psi` @ `e194951` (base `54b7bc9`) | #591 rebased on PSI, review rounds R1–R5, API error contract; local | After PSI merges it becomes #591's head (owner's word) |
| Tec-core-backend | `proposal/psi-test-only-cleanup` @ `88ac7ee` | test-only isolation; accepted as test-only, not applied | Fold into the PSI PR, or its own PR after PSI |
| Tec-core-backend | `claude/payment-owner-checks` @ `c62801f` | one local commit on #591's pushed head `4596d4d`; superseded by the trial; never to be pushed | evidence only |
| TEC-SDK | `proposal/resolve-incomplete-retry` @ `7097479` (base `b6f6d66`) | 2.0.0 proposal; version still 1.4.0 | the `async_hooks` decision first; no bump, no publish |
| tec-app (Hub) | `proposal/sdk2-compat` @ `a256867` (base `88cc3a7`) | 2 commits | only with SDK 2.0.0 |
| tec-ecommerce | `proposal/sdk2-compat` @ `e8e6d40` (base `80c4d36`) | 1 commit | only with SDK 2.0.0 |
| tec-template-base | `proposal/sdk2-compat` @ `eb4b09a` (base `834811a`) | 1 commit | only with SDK 2.0.0 |
| tec-assets, tec-commerce, tec-life | `main` | untouched | none |

Production Tec-core-backend `main` = `fa748be` (#589).

**Order after this record (reviewer):** PSI decisions → TEC-SDK fix (`async_hooks` + token store) → six-app re-run → fallback safety → #591 on merged PSI → Gateway end-to-end, migration A/B, independent review → the owner's approval to merge and deploy. No PR mixes repos.

## 2. Preservation

| Bundle | Heads | Prerequisites (on GitHub) | Restore check, 15 Dec |
|---|---|---|---|
| tec-core-backend | 9 local branches (incl. the four refs in §1) | `fa748be`, `a4c2212`, `3e40602` | `git bundle verify` okay on a fresh clone; trees equal |
| tec-sdk | `proposal/resolve-incomplete-retry` `7097479` | `b6f6d66` | okay; tree equal |
| tec-app | `proposal/sdk2-compat` `a256867` | `88cc3a7` | okay; tree equal |
| tec-ecommerce | `proposal/sdk2-compat` `e8e6d40` | `80c4d36` | okay; tree equal |
| tec-template-base | `proposal/sdk2-compat` `eb4b09a` | `834811a` | okay; tree equal |

Bundle sha256: tec-app `c807ad41…1789f`, tec-core-backend `ce1e0541…02f8c9a`, tec-ecommerce `1b432cff…5476e2e6`, tec-sdk `24c128a8…e21a2a4`, tec-template-base `6264753b…8e639a` (full values in the private `SHA256SUMS`).
Restore: clone the repo, then `git fetch <repo>.bundle 'refs/heads/*:refs/heads/*'`.
Evidence diffs checked against the restored commits: 30 of 30 match (Tec-core-backend 18, TEC-SDK 7, app patches 5).
Not preservable: the local PostgreSQL test databases.

## 3. PR state (GitHub, 15 Dec 2026)

| Repo | PR | State | Head / merge |
|---|---|---|---|
| Tec-core-backend | #588 tec-shared 1.2.0 | merged | `3e40602` |
| Tec-core-backend | #589 complete only a Pi-confirmed payment | merged | `fa748be` |
| Tec-core-backend | #590 refuse a missing Pi API key before calling Pi | merged | `a4c2212` |
| Tec-core-backend | #591 owner checks | open, Draft | `4596d4d` |
| Tec-core-backend | PSI | no PR | local `54b7bc9` |
| tec-app | #336 send the Pi access token with approve | open, Draft | `68c2fc8` |
| tec-template-base | #68 same | open, Draft | `11963a0` |
| tec-template-base | #67 frontend audit (rebased) | open, Draft | `11981c1` |
| TEC-SDK | 2.0.0 | no PR | local `7097479` |
| tec-app, tec-ecommerce, tec-template-base | SDK 2.0.0 compatibility | no PR | local |

## 4. KB state before this PR

None of the four groups below was recorded in this KB (searched 15 Dec 2026 on `main` `c646f30`). The payment-service architecture doc and the payment flow doc still describe the behaviour from before #589. They are left unchanged in this PR, which adds audit records only; they get updated in the PR that ships the PSI and #591 fixes.

## 5. Rounds

### Group 0: #589 and #590 (merged 14 Dec)

| # | Round | Commits | Outcome |
|---|---|---|---|
| 0.1–0.4 | #589 review rounds: reviewer fixes, payer binding, rounds 3–4, token redaction, error-report scrubbing | `45b9891`, `a155851`, `9461bd1`, `967ec65`, `ffdeddf` | in #589 |
| 0.5 | Testnet / Mainnet key isolation per app | in #589 | in #589 |
| 0.6 | #590: refuse a missing Pi key before calling Pi | `d679b86` → merge `a4c2212` | merged |
| 0.7 | #589 final range | `2318dc4..392606f` → merge `fa748be` | merged on the owner's word |
| 0.8 | Production Testnet run on `fa748be`: Hub and Life payments completed, each with its own app's Testnet key | — | accepted |
| 0.9 | Audit of the remaining payment routes | read-only | finding S1 → #591 |

### Group 1: PSI and #591

| # | Round | Base → head | Tests (as reported) | Decision |
|---|---|---|---|---|
| 1.1 | #591 spec v8 | `fa748be` | spec | approved spec |
| 1.2 | #591 first commit | `fa748be` → `15fae8d` | jest 659 + 2 skipped; tsc 0 | Draft PR #591 |
| 1.3 | #591 R1 | → `4596d4d` | in report | pushed (#591 head) |
| 1.4–1.5 | recovery fix + focused review with real PostgreSQL evidence | → `c62801f` | PostgreSQL 9/9 | local, never pushed |
| 1.6 | PSI spec v1 → v17, M1/M2 measurements | `fa748be` | M1/M2 PASS | v17 approved as spec only; PSI as its own PR first |
| 1.7 | PSI Draft implementation | `fa748be` → `a479ba5` | jest 605 + 41 skipped; PostgreSQL 41/41 ×2 | Draft only |
| 1.8 | PSI P1 fix | → `54b7bc9` | jest 639 + 60 skipped; PostgreSQL 60/60 ×2 | decisions 1–8 open |
| 1.9–1.10 | separate fix proposal for a failed Pi read, then review | read-only | — | rejected as a separate patch; lands through #591 |
| 1.11 | conflict review of #591 on PSI | read-only | — | plan |
| 1.12 | trial rebase of #591 on PSI | `54b7bc9` → `f6deb96` | jest 781 + 80 skipped; PostgreSQL 80/80 | for review |
| 1.13 | R1–R5 | → `dec08fe` | jest 805; PostgreSQL 97/97 | R1–R5 closed |
| 1.14 | R3 contract, resolve audit | → `14dba7d` | jest 808; PostgreSQL 97/97 | contract drafted |
| 1.15 | `SERVICE_NOT_CONFIGURED` always 500 | → `e194951` | jest 808; PostgreSQL 97/97 | adopted in the trial; changes a production answer, ships only on the owner's approval |
| 1.16 | PSI test-only isolation v1 → v2 | `54b7bc9` → `638b755` → `88ac7ee` | 60/60 ×2, 0 rows left | accepted as test-only, not applied |

### Group 2: API error contract and fallback

| # | Item | Where | State |
|---|---|---|---|
| 2.1 | R3 error classification table | trial `dec08fe` | approved |
| 2.2–2.3 | API error contract | trial `14dba7d`, `e194951`; `PAYMENT_API_ERROR_CONTRACT_DRAFT_2026-12-15.md` | draft |
| 2.4 | a failed resolve becomes a cancel in the frontends (F3) | `FRONTEND_RESOLVE_CANCEL_FALLBACK_2026-12-15.md` | open, gate for full approval |
| 2.5 | Gateway integration audit of the SDK's payment client | static | → Option A in group 3 |

### Group 3: TEC-SDK 2.0.0 and D-SDK-AH

See `TEC_SDK_2_0_0_DECISIONS_2026-12-15.md` (commits `5c71b33`, `9f47041`, `73da2c7`, `ba1d092`, `7097479`; Option A chosen by the owner) and `TEC_SDK_ASYNC_HOOKS_ARCH_REVIEW_2026-12-15.md` (D-SDK-AH: documentation only, three decisions open, no implementation diff). 2.0.0 is not approved.

### Group 4: six-app compatibility

Round 4.1 (15 Dec, owner's "نزّلهم"): tsc 6/6, tests 5/6 (one Hub date test, failing on `main` too), builds 4/6 (Hub and Ecommerce fail on `async_hooks`, same cause as D-SDK-AH), lockfiles unchanged. Details in `TEC_SDK_2_0_0_DECISIONS_2026-12-15.md` §4. Open until the SDK fix is re-tested in all six apps.

## 6. Classification

| Item | KB record | Code PR | Decision only | Local, preserved |
|---|---|---|---|---|
| #589 / #590 behaviour, Testnet run | this ledger | merged | | |
| #591 pushed head `4596d4d` | this ledger | Draft #591 | | |
| `c62801f` | this ledger | no (superseded) | | bundle |
| PSI spec v17, M1/M2 | `PAYMENT_STATE_INTEGRITY_SPEC_v17_2026-12-15.md` | | decisions 1–8 | |
| PSI `54b7bc9` (+ `88ac7ee`) | this ledger | Tec-core-backend, own Draft PR | | bundle until then |
| #591 on PSI `e194951` | this ledger | Tec-core-backend, after PSI | 500 change: owner | bundle until then |
| Failed-Pi-read proposal | this ledger | no | rejected | |
| API error contract | contract draft | ships inside #591 on PSI | | |
| Frontend fallback (F3) | fallback record | per app, later | gate | |
| SDK 2.0.0 commits | SDK decisions | TEC-SDK only, after the `async_hooks` fix | bump / publish: owner | bundle until then |
| D-SDK-AH | architecture review | one fix in TEC-SDK | three decisions | |
| App compatibility commits | SDK decisions | one PR per app, only with SDK 2.0.0 | | bundle until then |

## 7. Security findings (details held privately until fixed)

| Id | Area | Severity | Fixed by | State |
|---|---|---|---|---|
| S1 | authorization on some payment routes | High | #591 (on PSI) | open in production |
| S2 | payment recovery when a Pi read fails | High | #591 (on PSI) | open in production |
| S3 | payment state writes outside a single state layer (pre-existing) | Medium | PSI | open in production |
| S4 | payer verification roll-out | Medium | tec-app #336, template #68, then the service setting | staged, date tracked privately |
| S5 | idempotency handling of write requests | Medium | separate backend review | open |
| S6 | a session token cookie in the template app | Medium | separate app PR | open |
| S7 | error-report scrubbing depth | Low | separate PR | open |
| F1–F4 | SDK browser client and token store, frontend recovery | see the SDK review | TEC-SDK and apps | open |

Each finding is published in full here once its fix has merged and deployed.
