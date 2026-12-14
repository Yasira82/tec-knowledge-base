# Repository rulesets — read-only inspection, 12 Dec 2026 (rev. 2)

> **Truth State:** [Current State] — GitHub's repository settings as its API returned them on 12 December 2026.
> **Governance State:** [Draft] — reviewed by GPT and approved on content, scoped (session-69 §61); not an approval of any change.
> **Verification:** Direct GitHub API reads — scope limited to the endpoints listed under Method, on 12 December 2026. No runtime behavior or execution was tested. Everything marked Unknown or Not shown is not verified.
> **Status:** DRAFT — findings; nothing was changed: no ruleset, no branch protection, no merge, no bypass.
**Rev. 2** answers the review of rev. 1 (source of each ruleset; last-push with 0 approvals; `code_scanning` tools; `bypass_mode`; configured vs shown to block; merge methods), and adds the classic-protection attempt and the CODEOWNERS check.

**Method** (12 Dec 2026, UTC, through the GitHub integration of Claude's session; raw JSON kept in Claude's session):
- `GET /repos/yasira82/<repo>/rulesets?includes_parents=true`, then `GET …/rulesets/<id>`;
- `GET /repos/yasira82/<repo>/rules/branches/<default>` — the rules GitHub reports as applying to the default branch;
- `GET /repos/yasira82/<repo>` (merge methods) and `GET …/branches/<default>` (its `protected` field);
- `GET …/branches/<default>/protection` (classic branch protection);
- `GET …/contents/{.github/CODEOWNERS, CODEOWNERS, docs/CODEOWNERS}`.

**Scope:** the 27 repositories other than `tec-knowledge-base` in this session's GitHub scope. The KB's ruleset is in `memory/sessions/session-69.md` §60.

## 1. Classification — applicable rulesets returned by GitHub

| Class | Count | Repositories |
|---|---|---|
| Ruleset `active` | 11 | tec-app · tec-commerce · tec-assets · tec-ecommerce · tec-ui · tec-auth · tec-sdk · tec-template-base · tec-life · tec-analytics- · tec-connection |
| Ruleset `disabled` | 2 | tec-nexus · tec-zone |
| No ruleset returned (`[]`) | 13 | tec-fundx · tec-system · tec-estate · tec-explorer · tec-alert · tec-dx · tec-nx · tec-titan · tec-vip · tec-elite · tec-insure · tec-epic · tec-legend |
| Rulesets endpoint unavailable | 1 | tec-core-backend — private; «Upgrade to GitHub Pro or make this repository public to enable this feature.» |

**Source:** every one of the 13 returned rulesets has `source_type: Repository`, with `source` the repository itself. No organization-level ruleset was returned. The account is a user account (`Yasira82`).

**The rules applying to the default branch** (`rules/branches/main`) agree with the classification: the 11 active rulesets' rules for the 11; `[]` for the 13 with no ruleset and for tec-nexus and tec-zone; the Pro error for tec-core-backend.

## 2. Bypass actors, with `bypass_mode`

App names are resolved only where GitHub itself named the app in this account's records: `performed_via_github_app` on issues and comments (Vercel `8329`, Dependabot `29110`, ChatGPT Codex Connector `1144995`, Claude `1236702`) and a check run's `app` (Cursor `1210556`). `/apps/<slug>` is not reachable from this session. `946600`, `1143301` and `330661` stay **unresolved**. Role ids are given as numbers; the names Maintain (2), Write (4) and Admin (5) come from the owner's screenshots of the KB's ruleset and were not verified here.

| Repo | Ruleset id · source | Enforcement | Bypass actors (`bypass_mode`) |
|---|---|---|---|
| tec-analytics- | 18207345 · `Repository` `Yasira82/Tec-Analytics-` | `active` | 10: App 8329 (Vercel) `always`; App 29110 (Dependabot) `always`; App 330661 (unresolved) `always`; App 946600 (unresolved) `always`; App 1143301 (unresolved) `always`; App 1210556 (Cursor) `always`; App 1236702 (Claude) `always`; Role 2 `always`; Role 4 `always`; Role 5 `always` |
| tec-app | 15662577 · `Repository` `Yasira82/Tec-App` | `active` | 3: App 8329 (Vercel) `always`; App 1236702 (Claude) `always`; Role 5 `always` |
| tec-assets | 15664924 · `Repository` `Yasira82/Tec-Assets` | `active` | 4: App 8329 (Vercel) `always`; App 1236702 (Claude) `always`; Role 2 `always`; Role 5 `always` |
| tec-auth | 17941715 · `Repository` `Yasira82/tec-auth` | `active` | 6: App 8329 (Vercel) `always`; App 946600 (unresolved) `always`; App 1143301 (unresolved) `always`; App 1210556 (Cursor) `always`; App 1236702 (Claude) `always`; Role 4 `always` |
| tec-commerce | 15931923 · `Repository` `Yasira82/Tec-Commerce` | `active` | 4: App 8329 (Vercel) `always`; App 1236702 (Claude) `always`; Role 2 `always`; Role 5 `always` |
| tec-connection | 18500835 · `Repository` `Yasira82/Tec-Connection` | `active` | 4: App 8329 (Vercel) `always`; App 1236702 (Claude) `always`; Role 2 `always`; Role 5 `always` |
| tec-ecommerce | 17349458 · `Repository` `Yasira82/Tec-Ecommerce` | `active` | 4: App 8329 (Vercel) `always`; App 1236702 (Claude) `always`; Role 2 `always`; Role 5 `always` |
| tec-life | 18479715 · `Repository` `Yasira82/Tec-Life` | `active` | 4: App 8329 (Vercel) `always`; App 1236702 (Claude) `always`; Role 2 `always`; Role 5 `always` |
| tec-nexus | 18529219 · `Repository` `Yasira82/Tec-Nexus` | `disabled` | 9: App 8329 (Vercel) `always`; App 29110 (Dependabot) `always`; App 946600 (unresolved) `always`; App 1143301 (unresolved) `always`; App 1210556 (Cursor) `always`; App 1236702 (Claude) `always`; Role 2 `always`; Role 4 `always`; Role 5 `always` |
| tec-sdk | 17239115 · `Repository` `Yasira82/TEC-SDK` | `active` | 5: App 946600 (unresolved) `always`; App 1143301 (unresolved) `always`; App 1236702 (Claude) `always`; Role 4 `always`; Role 5 `always` |
| tec-template-base | 15674252 · `Repository` `Yasira82/tec-template-base` | `active` | 5: App 8329 (Vercel) `always`; App 29110 (Dependabot) `always`; App 946600 (unresolved) `always`; App 1143301 (unresolved) `always`; Role 5 `always` |
| tec-ui | 17362467 · `Repository` `Yasira82/Tec-ui` | `active` | 8: App 8329 (Vercel) `always`; App 946600 (unresolved) `always`; App 1143301 (unresolved) `always`; App 1144995 (ChatGPT Codex Connector) `always`; App 1236702 (Claude) `always`; Role 2 `always`; Role 4 `always`; Role 5 `always` |
| tec-zone | 18507741 · `Repository` `Yasira82/Tec-Zone` | `disabled` | 9: App 8329 (Vercel) `always`; App 29110 (Dependabot) `always`; App 946600 (unresolved) `always`; App 1143301 (unresolved) `always`; App 1210556 (Cursor) `always`; App 1236702 (Claude) `always`; Role 2 `always`; Role 4 `always`; Role 5 `always` |

Every bypass actor in every ruleset is `always`; none is `pull_request`-only. Claude's app (`1236702`) is on 10 of the 11 active lists (not tec-template-base) and on both disabled ones.

## 3. Rules — configured, and whether shown to block

The same parameters hold in every ruleset that has the rule, except where a row says otherwise.

| Rule | Configured in (active) | Parameters | Shown to block a merge? |
|---|---|---|---|
| `code_scanning` | all 11 | tool `CodeQL`, `alerts_threshold: errors`, `security_alerts_threshold: high_or_higher` | **Not shown per repository.** In the KB, GitHub Actions jobs were not started (billing). Whether each repository's CodeQL analysis exists or runs was not checked. |
| `required_signatures` | all 11 | — | **Not shown.** Depends on each PR's commits; not checked per repository. |
| `pull_request` | 10 (not tec-ecommerce) | 0 approvals · code-owner `true` (`false` in tec-app) · last-push `true` · thread resolution `true` · unattributed-changes `true` · stale dismissal `true` · methods merge, squash, rebase | see the three rows below |
| — `require_last_push_approval` | 10 | `true`, with `required_approving_review_count: 0` | **No.** Per GitHub's documentation (cited in the review), it has no effect when no approval is required. |
| — `require_code_owner_review` | 9 (not tec-app) | `true` | **Not shown.** No CODEOWNERS file was found in any of the three standard locations in any of the 27 repositories (the KB has `.github/CODEOWNERS`). With no code owners defined, what this setting requires was not established here. |
| — thread resolution, unattributed changes | 10 | `true` | **Not shown.** Depends on each PR's threads and pushes. |
| `update` (Restrict updates) | all 11 | — | **Not shown per repository.** In the KB it kept #314 `blocked` until removed; that is not assumed here. |
| `required_linear_history` | all 11 | — | **Not a blocker by itself:** each repository allows squash and rebase (repository settings: merge, squash and rebase all allowed; the rulesets' `allowed_merge_methods` the same). It forbids a merge commit. |
| `required_deployments` | all 11 | `required_deployment_environments: []` | **Not shown.** The list is empty; its effect with an empty list was not tested. |
| `code_quality` | all 11 | `severity: errors` | **Not shown.** Its runtime dependency was not checked. |
| `copilot_code_review` | tec-analytics- · tec-auth · tec-sdk · tec-template-base · tec-ui | `review_on_push: true`, `review_draft_pull_requests: true` | **Not shown.** |
| `deletion` · `non_fast_forward` | all 11 | — | Protective; not a completion requirement. |

**Targets:** every active ruleset includes `~DEFAULT_BRANCH` and `~ALL` — every branch.

The rulesets appear to contain requirements that may prevent normal PR completion under the current CI and repository conditions. Bypass usage is suspected but has not been verified from merge or audit logs.

## 4. Branch protection (classic)

- `GET …/branches/<default>/protection` answered **403 «Resource not accessible by integration» for all 27.** This is a limit of this integration's permissions, not evidence of absent protection.
- The branch object's `protected` field reads `true` for the 11 with an active ruleset, and `false` for the other 16 (the 13, tec-nexus, tec-zone, tec-core-backend). What exactly this field accounts for was not established here; the effective classic protection of every repository remains unknown.
- The owner can read it in each repository's Settings → Branches; a screenshot per repository would settle it.

## 5. Separate questions

- **tec-auth:** bypass list = `Role 4` and five apps (Vercel, Cursor, Claude, `946600`, `1143301`); **no `Role 5`**. This does not show that the owner's account cannot bypass. It needs the role's actual permissions and the repository's merge records.
- **tec-ecommerce:** **no `pull_request` rule.** The ruleset does not require a PR. A direct update of the branch is still restricted by `update`, which lets only bypass actors update it, and by the other rules. Whether direct updates have happened was not checked.
- **tec-nexus, tec-zone:** `disabled` — they enforce nothing and are not counted as protection.
- **tec-core-backend:** rulesets unavailable on the current plan; that does not show the absence of protection. Its status is unknown.

## 6. What this inspection did not do

- No merge, audit-log or bypass record read; no PR history checked per repository.
- No commit-signature check, no CodeQL configuration check, per repository.
- Three apps and the role names not resolved.
- No change proposed. The remediation plan, `audits/REPOSITORY_GOVERNANCE_REMEDIATION_PLAN_2026-12-12.md`, was written only after this was reviewed.

## 7. Requested from the reviewer

1. Whether the classification and its source are now complete.
2. The rule table: configured vs shown to block.
3. The bypass analysis, with `bypass_mode` and the resolved apps.
4. tec-auth and tec-ecommerce.
5. The classic-protection limit, and how to settle it (the owner's screenshots, or another means).
6. Risks and priorities before any change is proposed.
