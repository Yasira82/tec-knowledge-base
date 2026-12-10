# TEC Review Protocol

> **Truth State:** [Current State] — it describes how changes are reviewed and merged today.
> **Governance State:** [Draft] — written 10 December 2026; in force once the owner merges it.
> **Verification:** [Documentation Verified] — every rule below has been applied to real PRs
> (for example tec-core-backend #576 and #577, and KB #307).
> **Scope:** every change to every TEC repository: code, KB documents, and production settings.
> **Relation to other rules:** C-47 (the Kernel Spec) and C-75 (release governance) stay the
> authority. This page says how a review **shows** that a change meets them. It adds no new authority.

---

## 1. Why a page and not a system

A review has to show three things:

- the change that was reviewed;
- the evidence that it works;
- who approved it.

Git already proves the first. A commit SHA is the hash of the content, so a reviewed SHA
cannot change after the review. The protocol below makes the other two explicit.

We have no signed attestations, no trust-root service and no review bot, and that is
deliberate. When to reconsider is in §9.

## 2. Roles

| Role | Does | Does not |
|---|---|---|
| **Owner** | Decides. Gives the only merge, deploy and production-change approval. | — |
| **Reviewer** | Reviews content and evidence. Returns "approved on content" or "changes requested". | Approve a merge. Content approval is **not** merge approval. |
| **Author** (a person or an AI session) | Writes the change and the evidence. Opens the PR. Merges only on the owner's explicit word. | Merge, deploy, or change production settings on its own judgement. |

Approval does not carry over. "Merge #307" approves #307 at its reviewed head, and nothing else.

## 3. Evidence rules

**E1: Pin everything to a SHA.**
- A review names the head SHA it reviewed.
- The merge is pinned to that SHA. If the head moved, the merge fails instead of merging unreviewed code.
- A new push after a review means a new review of the new SHA.

| Repository | Merge method |
|---|---|
| KB | merge commit |
| Code repos | squash |

**E2: Say where a check ran.**
- "Tests pass" is incomplete. Write "tests pass **locally** on `<sha>`" or "CI green on `<sha>`".
- A local run is evidence, but it is not CI. Never present one as the other.
- When CI cannot run (for example, GitHub Actions is billing-locked), say so in the PR.
- A PR whose rule requires CI waits for CI, however good the local run is.

**E3: Tests are not production.**
- A change is **Runtime Verified** only when production shows it. That means a log line, a
  response or a stored row, together with the deployment ID and the time.
- Merged is not deployed (some apps are limited by Vercel's daily build quota), and deployed is
  not verified.
- Read the production effect of a change before it merges, not after.

**E4: Unknown stays unknown.**
- A check that was not run is reported as **not run**, never as passed.
- Missing evidence is never filled with an estimate that reads like a fact.
- When a figure *is* an estimate, say how it was estimated.

**E5: Check `main`, not the PR text.**
- A PR body can be stale, and a merge can race a push.
- Before you state what shipped, read what `main` contains.

## 4. What a review report contains

1. **Verdict**: approved on content · changes requested · not ready.
2. **Head SHA** reviewed.
3. **Checks**: each command that was run, where it ran (local or CI), and its result.
4. **Findings**, ranked:
   - **P0**: blocks the merge (security, privacy, data loss, a broken invariant);
   - **P1**: must be fixed or explicitly accepted by the owner;
   - **P2**: an improvement.

   Each finding names a file and line, or a document and section.
5. **Production impact**: what changes for users and for production. Rollback is part of it.
6. **Not checked**: what the review did not cover, and why.

## 5. Gates before a merge

- The repository's own release gate passes. For the KB that is `bash scripts/preflight.sh`,
  with every gate passing. For a code repo it is the tests, type-check and lint named in its `CLAUDE.md`.
- The reviewer has returned "approved on content" on the head SHA.
- The owner has given the merge word for this PR.
- Any item the owner has put on hold stays out, even when its code is ready.

## 6. Secrets and personal data

- Secrets never go into chat, PR text, commit messages, the KB, logs or screenshots. That means
  tokens, keys, passwords, connection strings and internal hostnames.
- Name a variable, never its value. Never print any part of a key.
- No production test uses real sensitive data. A test error is not thrown in production
  without the owner's approval.
- This repository is public. Anything written here is published.

## 7. Material outside review

Some documents are excluded from review workflows by the owner's decision. An excluded
document is not:

- read;
- quoted;
- indexed;
- passed to a model as context.

This applies under any file name and to any copy of its content.

| Excluded | Recorded in |
|---|---|
| HOS-003 | The owner's decision, recorded in the HOS review drafts (KB #309 · #310) |

## 8. When the reviewer and the author disagree

- The reviewer's "not ready" stands until the reviewer changes it, or the owner overrules it in writing.
- An author who thinks a finding is wrong answers with evidence: a test, a log line or a code reference.
- A disagreement is never settled by merging.

## 9. When to build more than this page

Signed source attestations, provenance services or automated review agents are an
architecture decision. Each one needs an ADR in C-64.

Consider one only when at least one of these is true:

- an AI agent or tool gets write, merge or deploy access to a production repository;
- reviewers from outside the core team review TEC code;
- an auditor, partner or regulator asks for signed proof of what was reviewed.

Until then, §3's SHA pinning is the proof. An extra service would add keys, a database
and an attack surface without making that proof stronger.
