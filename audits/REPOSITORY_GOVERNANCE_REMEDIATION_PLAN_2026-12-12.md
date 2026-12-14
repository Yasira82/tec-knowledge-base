# Repository governance — remediation plan (draft rev. 4, 12 Dec 2026)

> **Truth State:** [Planned State] — nothing here is done.
> **Governance State:** [Draft] — reviewed by GPT and approved on content, scoped (session-69 §61); not an authorization to change anything.
> **Verification:** [Documentation Verified], scoped: the "Current State" column restates `audits/REPOSITORY_RULESETS_INSPECTION_2026-12-12.md` (rev. 2) (approved on content, scoped), and §1's A7 restates a branch listing read on 12 Dec. The proposals are not verified.
> **Status, 12 Dec 2026:** applied to 28 repositories with the template of `audits/TEC_NEXUS_RULESET_PROPOSAL_2026-12-12.md` (rev. 4); for 24 of them under the owner's decision to proceed faster than §3.1's order. tec-core-backend: interim decision (A5). The record is session-69 §62; this plan's text is unchanged.
> **Who acts:** every change is made by the owner in GitHub's settings, one approval per step and per repository. Claude only reads and records. GPT reviews.
> **Rev. 4** answers the review of rev. 3: the PR rule's guarantee narrowed to actors not using a bypass; `exempt` described by what GitHub documents; the P2 wording kept to «Possible».
> **Rev. 3** answered the review of rev. 2: the `exempt` bypass mode added; A5 in the execution gate; every applicable rule in the Blockers column; what a 0-approval PR rule does and does not enforce; last-push and code-owner review in separate rows.
> **Rev. 2** answered the review of rev. 1: 15 confirmed vs core-backend unknown; role IDs, not names; A7 (branch inventory) before any target change; A2 over all 13 rulesets with its time range; A6 from Rule insights and mergeability together; CODEOWNERS and signatures stated as unknown; `always` vs `pull_request` compared.

## 0. How facts are marked

| Mark | Means |
|---|---|
| **Confirmed** | Read from GitHub's API in the inspection (rev. 2) or the branch listing. |
| **Possible** | Configured in a way that may block or expose, not shown to have done so. |
| **Unknown** | Not readable by this integration, or not checked. Absence of evidence is recorded as Unknown, never as "none". |

**Roles are given by ID** (`Role ID 2`, `4`, `5`). The names Maintain, Write and Admin were seen only in the KB's ruleset screenshots; in every other repository the **role mapping is Unknown** until checked (A4).

## 1. What must be known before any change (Phase A — read only)

| # | Unknown | Why it matters | How to settle it | Who |
|---|---|---|---|---|
| A1 | Classic branch protection, all 27 | It may already protect some repositories, or add requirements | Settings → Branches, one screenshot per repository (the API answered 403) | Owner |
| A2 | Rule evaluations and bypasses | Decides whether past merges skipped requirements | Settings → Rules → **Rule insights**, for **all 13 repositories with a ruleset** (the 11 active and tec-nexus, tec-zone), recording: the time range shown, ruleset, actor, result (pass / fail / bypass), the rule that failed or was bypassed, the branch. No data shown → **Unknown**, not "no bypass" | Owner reads; Claude records |
| A3 | Apps `946600`, `1143301`, `330661` | They hold `always` bypass | The ruleset's bypass list in the UI shows names; or Settings → Integrations | Owner |
| A4 | Role ID → role name, per repository; the owner's effective role and recovery path | tec-auth lists Role ID 4 and not 5; a role cannot be removed before this is known | Each ruleset's page in the UI (names the roles); Settings → Collaborators (the owner's role) | Owner |
| A5 | tec-core-backend | Payment and auth backend; rulesets unavailable on the current plan; protection status Unknown | Settings → Branches screenshot; the plan decision (Pro, or accept) | Owner |
| A6 | Which rules actually block | Removing a rule that never blocked is churn; keeping one that always blocks forces bypass | **(1) Rule insights** (A2): rules recorded as failing. **(2) Mergeability** of an existing open PR, read only, as supporting evidence. No suitable open PR → **Not testable** (no PR is opened to test). `mergeable` alone is not proof that every rule can be met | Owner (1); Claude (2) |
| A7 | Branches that need protection | Narrowing targets to the default branch must not drop a branch that needs it | Done in part — see below; to finish: which branches deploy (Vercel's production branch per project) and whether any human-named branch is long-lived | Claude read; owner confirms |

**A7, read 12 Dec (branch listing, all 27):**
- No branch named `release/*`, `staging`, `production`, `develop` or similar in any repository. The default branch is `main` everywhere.
- Every other branch is an agent's (`claude/*`, `copilot/*`, `cursor/*`, `codex/*`, `dependabot/*`) or a human-named working branch:
  - tec-app: `feat/pioneer-funnel-copy`, `feature/phase3-pi-payment`, `fix/pi-payment-flow`, `fix/pi-sdk-loading`, `sprint3-sdk-cleanup`, `Yasser1728-patch-1`, `Yasser1728-patch-2`;
  - tec-core-backend: `feature/phase1-and-2-infrastructure-refresh`, `feature/phase1-and-2-setup-gateway`, `fix/engineering-review-fixes`, `fix/life-coach-persistence-claims`, `fix/remove-railway-fallbacks`, `fix/remove-railway-fallbacks-v2`, `setup-docker-compose`, `Yasira82-patch-1`;
  - tec-assets `Yasira82-patch-1`; tec-ecommerce `fix/payment-approve-503`; tec-ui `fix/ci-next-public`, `fix/ci-policy-check`; tec-life `fix/life-journey-read-after-write`, `fix/life-proposal-confirmed-persistence`.
- **Unknown:** which branch each Vercel project deploys to production, and whether any of the human-named branches is in use. Only after the owner confirms is "protect `main` only" a finding rather than an assumption.

Nothing in §3 is proposed for execution in a repository before all applicable Phase A items (A1 – A7) are answered for that repository.

## 2. Risks, by priority

| P | Risk | Kind | Evidence |
|---|---|---|---|
| **P1** | **Wide `always` bypass.** Claude's app on 10 of 11 active lists and both disabled ones; Vercel, Cursor, Codex, Dependabot and unresolved apps on several; Role IDs 2 and 4 on several. `always` allows bypass outside a PR too. This shows the configuration, not its use, nor that each app holds write access | Confirmed (configuration); use Unknown (A2) | inspection §2 |
| **P1** | **15 repositories confirmed without an active ruleset** (13 with none, tec-nexus and tec-zone disabled). Their effective protection is Unknown until A1 | Confirmed (rulesets); protection Unknown | inspection §1, §4 |
| **P1** | **tec-core-backend: protection status Unknown** — payments and auth | Unknown | inspection §1, §5 |
| **P2** | **Requirements that may require bypass for merges while the configured checks cannot be satisfied** (CodeQL while billing is locked; signatures; `update`) — the KB's pattern before 11 Dec | Possible | inspection §3; KB §60 |
| **P2** | **tec-ecommerce has no `pull_request` rule**; direct updates are still limited by `update` to bypass actors | Confirmed (configuration); direct updates Unknown | inspection §5 |
| **P3** | **Rules on `~ALL`** — every branch — so the apps' branch pushes may depend on their bypass | Possible | inspection §3 |
| **P3** | `require_last_push_approval: true` with 0 approvals — **no effect currently**, per GitHub's documentation | Confirmed (configuration and documented effect) | inspection §3 |
| **P3** | `require_code_owner_review: true` (9 repositories). No CODEOWNERS file was found in the three standard locations; that is not enough to say the setting has no effect — **its effect is not established** | Confirmed (configuration); effect Unknown | inspection §3 |

## 3. Proposed changes — for review, not for execution

### 3.1 The order, per repository

1. **A7 finished** for the repository: the branches that need protection named.
2. **Targets** set to those branches (the default branch, plus any A7 names) — not to `~DEFAULT_BRANCH` by default.
3. **Read:** every named branch still protected; `rules/branches/<branch>` for each.
4. **Rules** that A6 shows blocking normal completion: removed, one at a time.
5. **Bypass** narrowed — only after A4 shows the owner's role, its ID in that repository and a recovery path.
6. **Read:** one PR's mergeability (where testable), and that each agent still pushes to its own branch.

Targets come before bypass because, while a ruleset applies to `~ALL`, its `update`, signature and linear-history rules apply to the agents' working branches; removing an agent from the bypass first may stop it pushing to its own branch. One repository at a time, each step its own approval and its own read. The KB's sequence (§60) is a reference, not a template.

### 3.2 The target state proposed (to be argued per repository)

| Item | Proposed | Condition |
|---|---|---|
| Targets | the branches A7 names | after A7 |
| `deletion`, `non_fast_forward` | keep | — |
| `pull_request`, 0 approvals | keep (add in tec-ecommerce, §3.3) | see «What a 0-approval PR rule enforces» below |
| `required_linear_history` | per the repository's merge convention (RP-1: squash in code repos) | — |
| `code_scanning`, `code_quality`, `copilot_code_review` | **no removal** unless A6 shows they block; restore when billing returns | A6 |
| `required_signatures` | the owner's decision per repository. The KB #310 commit set was reported as unsigned; fleet-wide signature behaviour is unverified | A6 |
| `update` | **no removal** unless A6 shows its effect | A6 |
| `required_deployments` (empty list) | **no removal** until the effect of an empty list is understood | A6 |
| Bypass | **the repository's Admin role** (its ID confirmed by A4), and nothing else — mode to be decided, below | A4 |

**What a 0-approval PR rule enforces:**
- For actors not using an applicable bypass permission, GitHub **requires** changes to reach the protected branch through a PR. Actors with `always` bypass may still bypass the PR requirement and update the branch directly.
- GitHub **does not enforce** any reviewer's approval: the required count is 0.
- GPT's review in conversation is a separate governance step (REVIEW_PROTOCOL §2). It is **not** a GitHub review, and GitHub does not check it.
- The owner decides the merge.

So the PR rule guarantees a PR record for changes that do not use bypass; it does not guarantee that every actor uses a PR or that an independent review occurs.

**Bypass mode — `always`, `pull_request` or `exempt`:**

| | `always` | `pull_request` | `exempt` |
|---|---|---|---|
| What it does | bypass on a PR **and** outside one (a direct push to a protected branch) | bypass only when merging a PR | the rules are **not applied** to the actor at all |
| Audit | a bypass event is recorded | a bypass event is recorded | **no bypass is recorded** |
| Assessment | wide | narrower | silent exemption from enforcement |
| For | an emergency path that does not need a PR | every change still leaves a PR on record (C-47 Invariant 4) | — |
| Against | a direct push leaves no PR | if PRs themselves cannot be merged, there is no other path | no bypass audit entry is created; the rules are silently skipped for that actor. Rule insights cannot be relied upon to show these actions as bypass events |

Not chosen here: the owner decides per repository. None is the default, and `exempt` is **not proposed** for any actor; it is listed so that the choice is made knowing it exists. (Every actor read on 12 Dec is `always`; no `exempt` actor was seen.)

### 3.3 The matrix

Each row is its own decision, review and read, even where the proposal is the same.

| Repo | Current State (Confirmed) | Blockers (Possible) | Bypass Exposure (Confirmed config) | Branch Protection | Proposed Changes | Risk of the change | Owner Approval |
|---|---|---|---|---|---|---|---|
| tec-app | active; `~ALL`; code-owner review off | CodeQL · signatures · `update` · `code_quality` · `required_deployments` (empty) — each Not shown (A6) | 3: Role ID 5; Vercel; Claude | Unknown (A1); 7 human-named branches (A7) | §3.1 | agents' branch pushes (P3) | each step |
| tec-commerce | active; `~ALL` | as tec-app | 4: Role IDs 2, 5; Vercel; Claude | Unknown | §3.1 | same | each step |
| tec-assets | active; `~ALL` | as tec-app | 4: as tec-commerce | Unknown | §3.1 | same | each step |
| tec-connection | active; `~ALL` | as tec-app | 4: as tec-commerce | Unknown | §3.1 | same | each step |
| tec-life | active; `~ALL` | as tec-app | 4: as tec-commerce | Unknown | §3.1, plus a check of its deploy path and tests before and after | **production, the most active repository** | each step |
| tec-ecommerce | active; `~ALL`; **no `pull_request`** | CodeQL · signatures · `update` · `code_quality` · `required_deployments` (empty) — each Not shown (A6) | 4: as tec-commerce | Unknown | first: whether a direct-update or deploy path relies on no PR rule (A2, A7); then add `pull_request`; then §3.1 | breaking an existing direct path | each step |
| tec-ui | active; `~ALL`; Copilot review | as tec-app, + `copilot_code_review` — each Not shown (A6) | **8**: Role IDs 2, 4, 5; Vercel; Codex; Claude; `946600`; `1143301` | Unknown | A3 first; its publish path and consumers named; then §3.1 | **shared package** — a broken publish path reaches every app | each step |
| tec-sdk | active; `~ALL`; Copilot review | as tec-ui | 5: Role IDs 4, 5; Claude; `946600`; `1143301` | Unknown | same as tec-ui | same as tec-ui | each step |
| tec-auth | active; `~ALL`; Copilot review | as tec-ui | 6: **Role ID 4, not 5**; Vercel; Cursor; Claude; `946600`; `1143301` | Unknown | **A4 first**: no role removed before the owner's role and recovery path are confirmed; then §3.1 | losing the owner's emergency path | each step |
| tec-template-base | active; `~ALL`; Copilot review | as tec-ui | 5: Role ID 5; Vercel; Dependabot; `946600`; `1143301` (no Claude) | Unknown | §3.1 | Dependabot PRs; the fleet-drift workflow | each step |
| tec-analytics- | active; `~ALL`; Copilot review | as tec-ui | **10**: Role IDs 2, 4, 5; Vercel; Dependabot; Cursor; Claude; `946600`; `1143301`; `330661` | Unknown | A3 first; §3.1 | as above | each step |
| tec-nexus | **disabled** (since an unknown date) | — | 9 (inactive) | Unknown | A2 for its active period; then decide: delete, or replace and enable | enabling adds requirements where there were none | one decision |
| tec-zone | **disabled** (since an unknown date) | — | 9 (inactive) | Unknown | same as tec-nexus | same | one decision |
| tec-core-backend | private; rulesets unavailable (plan) | Unknown | Unknown | **Unknown (A5)** — not to be treated as unprotected | A5 first; no design until its access and plan are settled | payments and auth — highest blast radius | separate decision |
| tec-fundx · tec-system · tec-estate · tec-explorer · tec-alert · tec-dx · tec-nx · tec-titan · tec-vip · tec-elite · tec-insure · tec-epic · tec-legend (13) | no ruleset returned; `rules/branches/main` = `[]` | none from rulesets | none from rulesets | Unknown (A1) | after A1, if none: the §3.2 ruleset, from one template | a new PR requirement where someone may push to `main` today | **one per repository** — a shared template, never one decision for the 13 |

## 4. Recording

- Each change: the ruleset's `updated_at` observed before and after, the rules and bypass list read after, `rules/branches/<branch>` for each protected branch, and one PR's mergeability where testable — with §60's limits (an observed `updated_at` is not a per-item change time).
- One session record per batch; no C-number; this file stays Draft until the owner accepts it; even then, each step needs its own approval.

## 5. Follow-ups outside this plan

- **KB `memory/sessions/session-69.md` §60** says code-owner review «cannot be given» because PRs come from the owner's account. The KB has `.github/CODEOWNERS`; who owns which paths was not checked. The correction states it as **not verified** — it does not claim the opposite. To be made with the record of KB #319's merge.
- The checker's word boundary (§59, B1) and GitHub billing remain the owner's decisions; billing decides when CodeQL rules can return.

## 6. Requested from the reviewer

1. Whether §1 (A1 – A7) is now complete.
2. The order in §3.1.
3. §3.2, item by item, and the bypass-mode comparison.
4. The matrix rows.
