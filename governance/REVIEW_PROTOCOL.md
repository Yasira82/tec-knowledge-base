# TEC Review Protocol

> **Truth State:** [Current State] — it describes how changes are reviewed and merged today.
> **Governance State:** [Governance Approved] — written 10 December 2026; rev. 5 on 11 December. The owner approved
> rev. 4 by merging KB #311 and rev. 5 by merging KB #315 (§2), and set this label on 11 December.
> Rev. 4 is in force since the owner merged it (KB #311, `9bdaee7`, 11 December). Rev. 5 names who holds each
> role (§2) and is in force since the owner merged it (KB #315, `db6910a`, 11 December).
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

Three parties work on TEC. Each holds one role, set by the owner on 11 December 2026.

| Role | Who | Does | Does not |
|---|---|---|---|
| **Owner** | The owner of these repositories | Decides. Gives the only merge, deploy and production-change approval. Passes reviews between the reviewer and the author. | — |
| **Author — planning and execution** | **Claude** (Anthropic's Claude Code sessions) | Plans the work. Writes the change: code, documents, tests and evidence. Opens the PR, fixes what the review finds, and merges only on the owner's explicit word. Says when a review is wrong, with evidence (§8). | Merge, deploy, or change production settings on its own judgement. Approve its own work. |
| **Reviewer — review and planning** | **GPT** (OpenAI's ChatGPT, through the owner) | Reviews content and evidence on a stated head SHA. Returns "approved on content" or "changes requested". Plans with the owner: what to build next, and in what order. | Write or push changes to a PR's branch: a needed change goes back to the author. Approve a merge. Content approval is **not** merge approval. |

- **A verdict given in conversation is not a GitHub review.** When a record cites one, it says it came through the
  owner and that GitHub shows no review (as in session-69 §58).
- **Either side can be wrong.** The author answers a finding it thinks is wrong with evidence, and the reviewer does
  the same with the author's claims. The owner decides what stands (§8).
- **Work done before this split stays as it is.** The reviewer wrote and pushed the HOS drafts on KB #309 and #310's
  branches (9 – 11 December); fixes to them are now the author's, on the author's own branches.

Approval does not carry over. "Merge #307" approves #307 at its reviewed head, and nothing else.

## 3. Review rules (RP-1 – RP-5)

These rules use their own prefix, **RP**, because C-47 §10 already names its evidence rules E1 – E3, with other
meanings. RP-4 applies C-47's E1 to reviews rather than restating it.

**RP-1: Pin the review and the merge to a SHA.**
- A review names the full head SHA it reviewed.
- A new push after a review means a new review of the new SHA.
- **How the merge is pinned, and only this way:** through GitHub's merge API with the reviewed SHA,

  ```
  PUT /repos/{owner}/{repo}/pulls/{number}/merge   with  sha=<the reviewed head SHA>
  ```

  GitHub refuses that request (409, "Head branch was modified") when the PR's head is no longer that SHA, so a
  moved head is not merged. **This is the only way a merge is SHA-pinned.**
- **The merge button in GitHub's web UI does not pin a SHA, and a manual check does not make it pinned:** the head
  can move between the check and the click. A merge made there does **not** meet RP-1. It is an **unpinned
  exception**, handled in this order:
  1. **Record it in the PR at once,** with three SHAs kept apart: the **reviewed** head, the **merged** head, and
     the merge commit.
  2. **If the merged head differs from the reviewed one,** the merge is **not approved**, whatever it contains,
     until step 3 is done. The diff between the two heads is reviewed **at once**, before anything else is merged
     to that branch.
  3. **If the diff holds nothing beyond what was approved** (for example, only a merge of `main` that was itself
     reviewed), the record says so and the merge stands. **If it holds anything not approved,** the owner decides between a revert of the merge commit and a
     fix in a new PR. Each is its own approval, and until one ships, `main` is recorded as holding unreviewed
     content. A post-merge review never stands in for the review the content needed before it entered `main`.
- **After every merge, pinned or not,** the merging author compares `main` with what was **actually merged**: the
  files the PR changed, at the **merged** head, against the same paths on `main` (RP-5). The record names the
  reviewed head and the merged head separately. For a pinned merge they are the same SHA, and that equality is
  the evidence.

| Repository | Merge method |
|---|---|
| KB | merge commit |
| Code repos | squash |

**RP-2: Say where a check ran.**
- "Tests pass" is incomplete. Write "tests pass **locally** on `<sha>`" or "CI green on `<sha>`".
- A local run is evidence, but it is not CI. Never present one as the other.
- When CI cannot run (for example, GitHub Actions is billing-locked), say so in the PR.
- A PR whose rule requires CI waits for CI, however good the local run is.

**RP-3: Tests are not production. Before the merge, assess. After the deploy, verify.**
- **Before the merge,** the review states the **expected** production effect:
  - what changes for users;
  - what the change touches in production (data, settings, deploy order);
  - how it is rolled back.

  This is an assessment, not a verification.
- **After the deploy,** a change is **Runtime Verified** only when production shows it: a log line, a response or
  a stored row, with the deployment ID and the time.
- Merged is not deployed (some apps are limited by Vercel's daily build quota), and deployed is not verified.

**RP-4: Unknown stays unknown.** This is C-47 §10 E1 applied to reviews.
- A check that was not run is reported as **not run**, never as passed.
- Missing evidence is never filled with an estimate that reads like a fact.
- When a figure *is* an estimate, say how it was estimated.

**RP-5: Check `main`, not the PR text.**
- A PR body can be stale, and a merge can race a push.
- Before you state what shipped, read what `main` contains.
- "Mergeable" on GitHub means "no textual conflict". It does not mean the branch contains the latest `main`. When
  the base has moved, the PR is updated from `main` and re-checked before the merge.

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

Until then, RP-1's SHA pinning is the proof. An extra service would add keys, a database
and an attack surface without making that proof stronger.
