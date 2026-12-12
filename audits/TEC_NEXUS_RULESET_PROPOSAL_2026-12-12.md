# Tec-Nexus — ruleset proposal (rev. 4, 12 Dec 2026) — the fleet's ruleset template

> **Truth State:** [Current State] for the design only — this is the approved design and the fleet's reference template, applied on 12 December 2026 to Tec-Nexus and 27 other repositories (session-69 §62). The text below is rev. 4 as approved, unchanged: it was written before the change, so **§1 describes Tec-Nexus as it was before 12 December's change**, and the steps speak in the future tense. **The state after the change is recorded in session-69 §62**, not here.
> **Governance State:** [Governance Approved] — approved by the owner in conversation on 12 December 2026 («اعتمدت Rev.4، واقرأ Production Branch من Vercel»), after four GPT review rounds (session-69 §62). §7's open item — whether a Repository admin bypass entry is kept — was settled when the owner removed it at Tec-Nexus step 5; every ruleset made since has none.
> **Verification:** Direct GitHub API reads after each change on 12 December 2026 — the ruleset's settings and the rules in force on `main` (session-69 §62). No merge was made under the new rules on that day, so a merge itself is not yet verified.
> **Rev. 4** answers the review of rev. 3: R7.1 the read of the rules in force identifies each rule's source, with no assumption that it is empty; R5.1 the example of an expected block corrected.
> **Rev. 3** answered the review of rev. 2: R4 every open PR checked after enabling, each recorded; R5 a blocked PR handled by its cause, not by disabling at once; R6 the deployments rule worded to its evidence; R7 the rules in force on `main` read separately from the ruleset's settings.
> **Rev. 2** answered the review of rev. 1: R1 signed commits removed from the first step (unsigned agent commits on the PR branch may block the merge even under squash); R2 no bypass actor at all — the emergency path is disabling the ruleset; R3 unattributed-changes approval off (no effect with 0 approvals); thread resolution kept; the open PRs reviewed before enabling.
> **Evidence:** the owner's screenshots of 12 Dec (Settings → Branches, the ruleset page, Collaborators and teams); API reads of 12 Dec (the ruleset, the default branch's commits, the branches, open and merged PRs). Phase A for this repository: A1 no classic protection · A2 **Unknown** (Rule insights not reached; no data is not "no bypass") · A3 apps named, the two Copilot IDs' order inferred · A4 the owner is the only person with access · A5 not applicable (public) · A7 branches `main`, `claude/*`, `dependabot/*`; Vercel's production branch Unknown.

## 1. What is there now

**Ruleset `main`** (id `18529219`): **Disabled** — since 5 Jul 2026 at the latest (its last update); it enforces nothing. Targets Default **and** All branches (12 today). 11 rules. Bypass: 9 actors, all «Always allow» — roles Maintain, Write, Repository admin (no member holds Maintain or Write: «0 collaborators … Only you can contribute»), and apps Vercel, Dependabot, Copilot code review, Copilot cloud agent, Cursor, Claude.

**How `main` is changed today (API, merged PRs):**
- #54 – #60 (15 – 27 Nov): **squash** — one commit each, committed by GitHub, signature **verified**.
- #47 – #52 (to 11 Nov): **merge commits** — they brought the branch's commits onto `main`; those commits show `unknown_key` (not verified).
- Agents' branch commits (`claude/*`) are not verified (`unknown_key`).
- 4 open PRs: #61, #53 (`claude/*`), #55, #26 (Dependabot).

## 2. The two paths

### Path A — delete the ruleset

| | |
|---|---|
| Effect | None on enforcement — it enforces nothing today. `main` stays without any rule. |
| Kept as a record? | Its configuration is already recorded (inspection rev. 2; these screenshots). A disabled ruleset is not needed as a record. |
| Gain | Removes a configuration that reads like protection and is not. |
| Cost | `main` stays unprotected: deletable, force-pushable, writable without a PR. |

### Path B — edit the ruleset, then enable it

| | |
|---|---|
| Effect | `main` gets rules that are enforced. |
| Gain | Protection that exists, not only on paper. |
| Cost | Any rule that cannot be met blocks every merge — or forces a bypass on each one (the KB before 11 Dec). Each rule must be one that can be met **today**. |

## 3. The 11 rules — what each would do if enabled, and the proposal

| Rule (now) | Can it be met today? | Proposed |
|---|---|---|
| Restrict deletions | yes — protective only | **keep** |
| Block force pushes | yes — protective only | **keep** |
| Require a pull request (0 approvals; code-owner on; last-push on; thread resolution on; unattributed-changes on; stale dismissal on; methods merge·squash·rebase) | the PR itself: yes. 0 approvals → last-push and unattributed-changes approval have no effect. No CODEOWNERS file → code-owner effect not established | **keep**, with: code-owner **off**; last-push **off**; unattributed-changes approval **off** (no effect with 0 approvals; revisit if an approval is ever required); thread resolution **on** (a PR is not merged with an unresolved review conversation); allowed methods **squash only** |
| Require linear history | yes, with squash (the practice since #54) | **keep** |
| Require signed commits | **Not shown.** The squash commits on `main` are signed by GitHub (verified on #54 – #60), but that proves only the commit that lands. GitHub's documentation (cited in the review) says the PR branch's commits are checked too, and agents' branch commits are unverified (`unknown_key`) — so a squash merge may still be blocked | **remove for now**; return only once every source of commits on a PR branch is shown to meet it |
| Restrict updates | **no** for anyone outside the bypass: GitHub lets only bypass actors update `main`, and merging a PR updates it. It would force a bypass on every merge (it blocked KB #314) | **remove** |
| Require deployments to succeed (environments: none) | the list names no environment, so it does not show that any deployment is required; its effect with an empty list is Unknown | **remove for now** — until a deployment environment is named and checked |
| Require code scanning results (CodeQL) | **no** while GitHub Actions jobs do not start (billing) | **remove now**; return when billing returns and CodeQL runs |
| Require code quality results | Unknown — depends on an analysis that is not shown to run | **remove now**; same condition |
| Restrict code coverage | Unknown — needs uploaded coverage; none is shown | **remove now** |
| Automatically request Copilot code review | requests a review; needs Copilot access and AI credits; whether it can block is not shown | **remove** — a review comes from the protocol (REVIEW_PROTOCOL §2), not from this rule |

**Targets:** Default branch only (`main`). A7 found no other long-lived branch; Vercel's production branch is the open item — **if it is not `main`, it is added as a target before enabling.**

**Effect on agents' branches:** with `main` as the only target, `claude/*` and `dependabot/*` carry no rule. Agents push to their branches without a bypass; only the squash commit reaches `main`. (With signed commits removed for now, their unsigned commits do not block the merge.)

## 4. Bypass

| | `always` | `pull_request` | `exempt` |
|---|---|---|---|
| What it does | bypass on a PR and outside one (direct push) | bypass only when merging a PR | rules not applied to the actor |
| Audit | bypass event | bypass event | no bypass audit entry |
| Here | wide | narrower | silent; not proposed |

**Proposed: no bypass actor at all.** Remove all nine: Maintain, Write, Repository admin, and the six apps.
- **The owner is the only contributor.** A Repository admin entry — in either mode — lets the owner bypass the rules when merging a PR (GitHub's documentation, cited in the review). With the admin on the list, the rules would bind no one who merges. Without it, every merge — the owner's included — must meet the rules.
- **The emergency path is the ruleset itself:** as the repository's owner, the admin can disable or edit the ruleset at any time. That leaves a record (the ruleset's version history and its `updated_at`), where a bypass during a merge would not need a change at all. (The ruleset history endpoint exists for repositories; read for the KB's ruleset on 12 Dec, it answered 403 to this session's integration, so the owner reads it in the UI.)
- Maintain and Write have no member; keeping them grants bypass to whoever is added later.
- No app needs a bypass with `main` as the only target: agents push to their own branches; Dependabot opens PRs; Vercel deploys and does not push.
- **If the owner keeps the Repository admin entry instead,** the record states that it is an optional exception the owner can use on every merge, not an independent protection.

## 5. Risks of enabling

| Risk | Mitigation |
|---|---|
| A rule kept turns out to block | Only rules shown satisfiable are kept (§3). After enabling, every open PR's mergeability is read; **no blocked PR is merged**; a blocked PR is handled by its cause (§6 step 8) |
| No bypass for anyone | Intended: the kept rules can all be met by a normal squash merge of a PR. If a configuration error makes one unmeetable, the ruleset is disabled if needed — never bypassed |
| Squash-only changes the merge habit | It is already the habit since #54 |
| Open PRs #53, #61 (agents) or #26, #55 (Dependabot) | Reviewed before enabling (§6 step 6): whether each is still wanted, and that nothing in it relies on a merge commit. Their merge, if any, goes by squash; their branches are not targeted |
| Vercel's production branch is not `main` | Settle it first (A7) — reading Vercel needs the owner's separate approval, or the owner reads it |
| A2 Unknown | Not a blocker for this proposal: the ruleset enforced nothing since July at the latest; A2 would only tell the past |

## 6. Recommendation

**Path B**, in this order — each step its own approval, each followed by a read:
1. Settle Vercel's production branch (A7).
2. Edit, still **Disabled**: targets `main` only; remove Restrict updates, deployments, code scanning, code quality, code coverage, Copilot review.
3. Remove signed commits, for now.
4. PR rule: code-owner off, last-push off, unattributed-changes off, thread resolution on, squash only. Keep deletions, force pushes, linear history.
5. Bypass list: empty.
6. Two reads, each recorded on its own:
   - **the ruleset's settings** — `GET /repos/yasira82/tec-nexus/rulesets/18529219`, compared field by field with this proposal;
   - **the rules in force on `main`** — `GET /repos/yasira82/tec-nexus/rules/branches/main`: every active rule that applies, whatever its source; a disabled or evaluate-mode ruleset contributes none. Each rule in the answer names its source (`ruleset_source_type`, `ruleset_source`, `ruleset_id`), and is recorded with it.
     - **Before enabling:** ruleset `18529219` contributes no rule. Any rule that does appear comes from another source; it is identified and reviewed before step 7. (On 12 Dec the answer was empty — not assumed to stay so.)
     - **After enabling:** every rule of the design appears, sourced from ruleset `18529219`.
     - **Not accepted:** an unexpected rule, or a missing required one. Either stops the next step until it is explained.

   And review the open PRs #61, #53, #55, #26: whether each is still wanted, and that none relies on a merge commit.
7. **Enable** — only on the owner's separate approval. Then repeat the second read of step 6, against the «After enabling» terms.
8. Read the mergeability of **every** PR still open, and record each one. A blocked PR is never merged; it is handled by its cause:
   - **an expected block** (an unresolved review conversation; a merge conflict): resolve it, then read again. A branch that is merely behind `main` is not by itself a block here — no rule in this design requires an up-to-date branch;
   - **an unexpected block** (a rule that should be met is not, a configuration error): no merge; disable the ruleset if needed; record the cause; revise the proposal before enabling again.

**Why not Path A:** deleting removes a misleading configuration but leaves `main` with nothing. Path B removes the misleading part (rules that cannot be met) and keeps what protects.

## 7. Not decided here

- Whether the owner keeps a Repository admin bypass entry (§4) — recommended: no.
- Whether this becomes the template for the other 12 repositories without a ruleset — a separate decision per repository.
