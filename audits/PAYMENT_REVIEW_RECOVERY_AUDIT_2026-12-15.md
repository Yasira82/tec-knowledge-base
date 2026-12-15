# Payment review, 15 Dec 2026: final recovery audit (summary)

**Status: [Draft], audit summary. Documentation only.** This is the public summary of the final recovery audit of the payment-review recovery package (`PAYMENT_REVIEW_LEDGER_2026-12-15.md`, `PAYMENT_REVIEW_EVIDENCE_INDEX_2026-12-15.md`). The full audit is kept in the private review record.
Truth state: [Code Verified], 15 Dec 2026, on GitHub, on the restored git bundles and on the private evidence files.

**What this audit approves.** The reviewer accepted it as a successful **recovery** review: the work done so far is recorded and can be restored. It is **not** an approval of any code change. No fix is approved, merged or deployed because of it.

## 1. Verified

| Check | Result |
|---|---|
| Evidence index | 207 of 207 files present, none extra; 0 size or sha256 mismatches. Six mutation-run copies kept outside that folder are now indexed separately (6 of 6 match). |
| Ledger rounds with evidence | 39 of 39 (round 3.7 is the async_hooks review, labelled `3.7 / D-SDK-AH / 4.2`). |
| Git bundles | sha256 5 of 5; restored 5 of 5 from fresh clones in a Git environment with no user or system configuration. |
| Diffs against commits | All 44 diff and patch files: 41 match a commit range exactly, 2 are deliberate excerpts of one, 1 is a rejected proposal that was never applied. Matching is per file by `git patch-id --stable`. |
| Unrecorded local work | 20 local repositories and worktrees scanned, reflogs included. Only 3 commits are outside the bundles, all pre-amend versions whose replacements are bundled. No modified tracked files. |
| GitHub state | Production `main` of the payment backend is still the #589 merge. No PR in this review has merged since the ledger was written. |
| KB preflight | 24 of 24 locally (GitHub Actions jobs on this PR did not start; the same happens on `main`). |

## 2. Not verified

- Real-PostgreSQL results: the local databases were not kept; results exist only as report text and logs. They do **not** prove the final branches and must be re-run before each merge.
- Test counts per round: as reported, not re-run by this read-only audit.
- Production behaviour beyond the Testnet run of 14 Dec 2026.

## 3. Missing evidence

| Item | Owner of the next step |
|---|---|
| PostgreSQL re-runs on the final PSI branch and on #591 rebased on merged PSI | engineering, before each merge |
| Deployment evidence from Railway for the payment service and the gateway | owner |
| Confirmation that no TEC-SDK pull request touches this work | owner |

## 4. Open decisions

19 decisions remain (D1–D19): PSI behaviour (D1–D8), one production error-code change (D9), the TEC-SDK entry and token-store design (D10–D13), frontend fallback (D14), the SDK release (D15), a migration recovery step (D16), a question to Pi (D17), the payer-check rollout (D18), and approval of this PR (D19). The map of who decides each is in the private record.

## 5. Order of the remaining work

1. Payment State Integrity (own PR), after D1–D8 and PostgreSQL re-runs.
2. TEC-SDK `async_hooks` fix and 2.0.0, after D10–D13; no publish before D15.
3. Six-app re-run against the fixed SDK.
4. Frontend fallback, one PR per app, after D14.
5. #591 rebased on the merged PSI; D9 before deploy.
6. App migrations to SDK 2.0.0, one PR per app, with the SDK release.
7. Separate reviews: backend idempotency, a token cookie in the template app, error-report scrubbing depth, SDK type packaging, one failing date test in the Hub.
8. KB follow-up after the fixes merge: payment architecture and flow docs, and the full details of the privately held findings.

No PR mixes repositories, and no step is taken without the owner's word.
