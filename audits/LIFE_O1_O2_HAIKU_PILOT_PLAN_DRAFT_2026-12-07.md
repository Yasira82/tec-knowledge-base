# TEC Life — O1 + O2: the Haiku pilot plan — Draft v0.9 (7 Dec 2026)

> **Truth State:** **[Planned State]**. Nothing here has run.
>
> **Status (7 Dec):** **not run, on HOLD with no date.** The owner will not create a dedicated Anthropic key, and the
> reviewer rejected a run on the key production uses — `memory/sessions/session-69.md` §49.
>
> **Governance State:** **[Draft]** — a plan for the reviewer's review. Its writing was asked for by the owner on
> 7 Dec. **That covers the writing only.** This document does not authorise:
> - running the pilot, or any call to a model;
> - code, a harness change or a PR in tec-core-backend;
> - a cost cap, the full comparison, or building O1 or O2;
> - anything in production.
>
> **Verification:** **[Code Verified]** for §2 and §3, read on tec-core-backend `main` `a0059882` on 7 Dec.
> **[Documentation Verified]** for the price in §6 (the Claude API reference table, cached 3 Nov 2026; to be checked
> against the owner's console before any run) and for the token-counting endpoint in §6.3 (the provider's
> token-counting page, read 7 Dec 2026). Everything else is **[Assumed]** until the pilot runs.
>
> **Comes from:** the O1 + O2 specification v0.5 (`audits/LIFE_PROBLEM_STATE_O1_O2_SPEC_DRAFT_2026-12-06.md`, KB
> #292), §6 and §9.4: a Haiku pilot first, then the real tokens per scenario and arm, then the cost of the full
> comparison, then a cap approved before the full run.
>
> **v0.2** (the owner's decision, 7 Dec): **«Shark Tank» is removed from the pilot entirely.** The pilot has **8
> scenarios**, renumbered; the cost estimate and the pilot's ceiling are recomputed for them (§6). This changes the
> plan's scope only: it approves no run, no model call, no cap, no account and neither P-A nor P-B. The spec's §6
> still lists «Shark Tank» for the full comparison; whether it stays there is not decided here.
>
> **v0.3** answers the review of v0.2 (KB #294): the dollar range is a **preliminary estimate on an assumed
> input/output split**, stated (§6.1); **prompt caching is off** in the code path measured, and the pilot checks it
> stays off (§6.2); the **ceiling counts every Haiku call and is checked before each call**, so no call can carry the
> total past it (§6.3). P-A is a recommendation, **not a decision** (§2, §9).
>
> **v0.4** answers the review of v0.3: the dollar figures are **two estimated scenarios on stated assumptions, not a
> guaranteed range** (§6.1); the ceiling's reservation is computed from the **whole request object sent to the
> provider**, with **one atomic ledger** for calls in flight, and what it guarantees and what it assumes is stated
> (§6.3).
>
> **v0.5** answers the review of v0.4 (§6.3 only): the input reservation is the provider's **`count_tokens`** on the
> same payload **+10%**, with no byte estimate; **one call in flight**, a second one refused and the run stopped; a
> **buffer** for one wrong call; the ceiling described as an **operational limit with a bounded overshoot**, not an
> absolute guarantee.
>
> **v0.6** answers the review of v0.5 (§6.3 wording only): the overshoot is described exactly — one in-flight call at
> most, limited to that call's excess, **no numeric maximum guaranteed**; the 10% is a margin, not a guarantee; inputs
> `count_tokens` refuses fail closed; the guard covers every Haiku call, not only `talk()`.
>
> **v0.7** answers the review of v0.6: **how the guard reaches the client `callAnthropic` builds itself** — the SDK
> class replaced in Jest's module registry, the SDK's `fetch` injected, the global `fetch` closed to the provider, and
> requests counted at the wire against permits (§4.1); a self-test with no network that must pass before the pilot;
> and the fallback if it cannot be done without `src/modules/`: a `providers.ts` change, brought back for review.
>
> **v0.8** answers the review of v0.7: the mock sits **in the run file itself** (`simulate.sim.ts`), and a **canary in
> that file** proves, before the first real request, that the run's own `providers.ts` got the guarded class (§4.1);
> **two permits, one per request** — count and message — each single-use, with their own wire counters and rules, and
> the message's budget reserved between them (§4.2).
>
> **v0.9** (after the merge of v0.8): **P-A is chosen** — the reviewer, 7 Dec, passed on by the owner — and the spec's
> §6 wording is changed to match (spec v0.6). The derived figures for O1 and O1 + O2 are labelled as derived in the
> report (§8). Nothing else changes: no harness, no run, no account and no cap is approved.

---

## 1. What the pilot is for — and what it is not

- **For:** measuring the real tokens, calls and latency of each scenario of the spec's §6, so that the cost of the
  full blind comparison can be computed and a cap set **before** it starts.
- **Not for:** a verdict on O1 or O2. The pilot is not scored, and its transcripts are **not shown to the scorer**
  (§7), so the full comparison stays blind.
- **Model:** Claude Haiku only (`claude-haiku-5-5`, the production model), as the spec decided. No other model.

## 2. The gap in the order: the arms need code

The spec's arms are **today · O1 · O1 + O2**. O1 and O2 do not exist. A pilot "per arm" therefore needs code for
the two new arms, while the agreed order puts any building of O1/O2 after the pilot, the cap and a separate
approval. Two ways out. **Decided: P-A** (the reviewer, 7 Dec, passed on by the owner).

| | P-A — today's arm only (**chosen**, 7 Dec) | P-B — an evaluation build of the three arms (not chosen) |
|---|---|---|
| What runs | the 8 scenarios on `main` as it is | the 8 scenarios × 3 arms |
| Code for O1/O2 | none | O1 and O2 written on a local branch for evaluation only, never merged or deployed |
| How the other arms are costed | from today's measured tokens plus increments fixed by the spec: **O1** adds one understanding call per non-Arabic message (Arabic: none, §3.5); **O2** adds a block of at most 600 characters to each reply call (§4.6). A margin of ×1.5 on the result | measured |
| Changes the spec's wording | yes: §6 «one run per scenario per arm» becomes «per scenario, today's arm» | no |
| When the O1/O2 code is approved | before the full comparison, on its own | before the pilot |

**Why the recommendation is P-A:** it keeps «no O1/O2 code before an approval» intact, it still exercises every scenario and the harness
end to end, and the two increments are bounded by the spec itself, not guessed. Its cost is that the arms' numbers
are derived, not measured; the full comparison measures them anyway, under the cap.

## 3. Where and how it runs

- **Where:** locally, in a Claude Code session's container. The `tec-ai-service` code is `main` `a0059882`. The
  pilot calls no production service, database or deployment, and changes no variable.
- **Life:** the real `LifeTalkController.talk` through the existing harness (`src/evals/life-talk/simulate.sim.ts`,
  `npm run eval:simulate`), provider `anthropic`, model `claude-haiku-5-5`.
- **The key:** the process gets `ANTHROPIC_API_KEY` from the session's eval key, for that process only. No key is
  printed, logged or written to a file. **The owner confirms which account pays** before the run.
- **The simulated person:** Groq (`openai/gpt-oss-20b`, the harness's default), on Groq's free daily limit, not a
  paid call. The harness's own judge is **off** (`LIFE_SIM_JUDGE=0`): scoring is the reviewer's, and the pilot is not
  scored.
- **Fixed messages** (the probes) are sent as written, with no simulated
  person.

## 4. Harness changes it needs — evaluation code only

All in `tec-ai-service/src/evals/life-talk/`. **No file under `src/modules/` changes.** Each is its own commit on a
branch with a PR **for review only, not merged**: a merge to `main` redeploys `tec-ai-service`, and nothing here
belongs in production. Each needs its own approval before it is written.

1. **Longer conversations:** `LIFE_SIM_TURNS` is capped at 10 replies today; the long scenario needs 22. The cap is
   raised for named scenarios only.
2. **Fixed user turns:** a replay mode that sends a given list of user messages instead of the simulated person
   (the probes).
3. **Input and output tokens apart:** the meter adds them together (`providers.ts:180–182`); the spec's §7 wants
   them apart. The harness reads `usage.input_tokens` and `usage.output_tokens` of each call through a wrapper, in
   the harness, around the Anthropic SDK's `messages.create`, with no change to the provider; how the wrapper reaches
   the client `callAnthropic` builds is §4.1. The same wrapper records `cache_creation_input_tokens` and
   `cache_read_input_tokens` (§6.2) and enforces the ceiling before each call (§6.3). If any of this is not possible
   without touching `src/modules/`, the work stops and the reviewer is told.
4. **The new people** of §5 (the existing `flat-split` is reused as it is).
5. **The output:** one CSV row per reply — scenario, run id, reply index, calls, input tokens, output tokens,
   retries, total ms, understanding ms. Numbers only: **no transcript text leaves the container**, and none goes to
   the KB.
6. **The guard, and its proof** — §4.1 and §4.2 below.

### 4.1 How the guard reaches a client it does not create

**The problem (the review of v0.6):** `callAnthropic` (`providers.ts`, `main` `a0059882`) builds its own client on
every call — `const client = new Anthropic({ apiKey: key, maxRetries: 0 })` — and calls `client.messages.create`.
The harness holds no reference to that client. A wrapper the harness puts on «a» client would not see production's.

**The route, read on `main` `a0059882`:**
- every Life model call goes `ask()` → `callLifeModel()` (`life-talk.controller.ts:308` and `:321`, its only two
  call sites) → `callAnthropic()` (`providers.ts:100`) → `new Anthropic(...)` → `messages.create` (`providers.ts:166`,
  the only `messages.create` in `src/modules/life-talk/`). `ask()` serves `talk`, `understand`, `edit`, `proposal` and
  `summary`.
- `providers.ts` gets the class by `import Anthropic from '@anthropic-ai/sdk'` (line 1); the SDK (`^1.8.0`) takes a
  `fetch` option in its client options.
- one other module sends to the provider: `src/modules/chat/chat.handler.ts:218` calls
  `fetch('https://api.anthropic.com/v1/messages')` directly, outside the SDK. The pilot does not load it, but the
  design must not depend on that.

**The mechanism — in the run file itself; no file under `src/modules/` changes:**
1. **The class is replaced in the run file's own module registry.** Jest gives each test file its own registry, so a
   mock set up in another file proves nothing about the run. The `jest.mock('@anthropic-ai/sdk', …)` call therefore
   sits **at the top of `src/evals/life-talk/simulate.sim.ts`**, the file `npm run eval:simulate` runs
   (`jest.sim.config.js`, `testMatch: *.sim.ts`), with the guard's code imported from a helper beside it. Jest hoists
   it above that file's imports, so when the file's `import { LifeTalkController }` loads `providers.ts`, its
   `import Anthropic from '@anthropic-ai/sdk'` (compiled by ts-jest to `require('@anthropic-ai/sdk').default`)
   receives the **guarded subclass**: the mock's factory returns `{ __esModule: true, ...realSdk, default: Guarded }`.
   Every `new Anthropic(...)` in `callAnthropic`, on every call, is a guarded instance. Its constructor
   - forces `maxRetries: 0` (production already sets it) and passes the SDK the harness's own `fetch` (§4.2), and
   - replaces that instance's `messages.create` and `messages.countTokens` with the guard of §4.2.
2. **Every other way out is closed.** In the same file, before anything is loaded, the process's global `fetch` is
   replaced with one that **refuses any request to the provider's host** (`api.anthropic.com`, and the host of
   `ANTHROPIC_BASE_URL` if set). A direct call such as `chat.handler.ts`'s, or any path that skips the SDK, fails
   before it reaches the network, and the run stops. The guarded SDK uses its injected `fetch`, not the global one.
3. **Proven inside the run, before the first real call — the canary.** In `simulate.sim.ts`'s own `beforeAll`, with
   the injected `fetch` switched to a fake transport:
   - the module the file received for `@anthropic-ai/sdk` is checked to be the guarded class (a marker on it);
   - one call is made through the real path, `callLifeModel('anthropic', …)` from `providers.ts`, and the guard must
     have issued one count permit and one message permit, and the fake transport must have seen exactly one request to
     each endpoint;
   - only then is the injected `fetch` switched to the real transport. If any check fails, the run ends before any real
     request. This proves the guard in the same file, the same registry and the same loaded `providers.ts` as the
     run — not in a separate test.

### 4.2 Two permits, one per request

The guard issues **permits**, each for **one** HTTP request of **one kind**, and the injected `fetch` sends a request
only against an outstanding permit of its kind:

| Step, inside the guarded `messages.create` | Permit | Ledger (§6.3) |
|---|---|---|
| 1. A **count permit** is issued; the guard calls the real `countTokens` on the same payload (`model`, `system`, `messages`, any `tools`) | count | none: counting is free and is not spend |
| 2. If the count fails (an error, its rate limit, an input it refuses), **no message permit is issued**: the message is not sent; recorded as «count failed» | — | nothing held |
| 3. The reservation is computed (count × 1.10 + `max_tokens`) and checked, in one synchronous step: nothing in flight, and `spent + reservation ≤ ceiling − buffer`. If not, refused | — | `held` set only if it passes |
| 4. A **message permit** is issued for this one call; the guard calls the real `messages.create` | message | held |
| 5. On return: `usage` (or, with none, the full reservation) moves from `held` to `spent`; the cache and reservation checks of §6.2 and §6.3 | — | settled |

**The injected `fetch`'s rules:**
- `POST /v1/messages/count_tokens` is sent only against an outstanding **count** permit, and `POST /v1/messages` only
  against an outstanding **message** permit; any other path to the provider is refused;
- a permit is **single-use**: it is consumed by the first request that matches it. A second request on it — an SDK
  retry, a duplicate — finds none, is refused, and the run stops;
- a request with no permit of its kind is refused, and the run stops;
- `messages.countTokens` and `messages.create` called by anything other than the guard (the controller never calls
  `countTokens`) carry no permit, and are refused.

**The wire counters**, kept by the injected `fetch`: for each kind, permits issued, requests sent, requests refused.
After every call and at the end of the run: **requests sent = permits issued, for each kind, and every permit
consumed exactly once.** Any difference voids the run. The report lists both kinds (§8).

**The self-test, with no network and no model**, in the harness PR (§9.2), reviewed with it and run before the
pilot. It imports the same helper and repeats the canary, then covers what the canary cannot:
- **every path:** `LifeTalkController.talk` and `summary`, driven with fake responses that make it ask for an
  understanding, a reply, an edit (rewrite), a retry after an empty answer, and a proposal: each `ask()` kind passes
  through the guard, with one count and one message permit each, and sent = issued per kind;
- **a bypass is refused:** a direct `fetch` to the provider's host (the shape of `chat.handler.ts`), and direct calls
  to `countTokens` and `messages.create` from outside the guard, reach nothing;
- **single-use:** a second request on one permit (a simulated SDK retry) is refused;
- **one in flight:** two `messages.create` started together — the second is refused; the transport saw one message
  request;
- **the ceiling:** with the ledger set near it, a call that does not fit is refused; the transport saw its count
  request and no message request;
- **no count, no call:** the fake count endpoint answers an error — no message permit, no message request;
- **the stops:** fake `usage` with a cache token above 0, or input above the reservation, stops the run.

**If any of this cannot be done without changing `src/modules/`** — for example, if the SDK built `messages` in a
way the subclass cannot wrap, or Jest's mock did not reach `providers.ts` — the work stops there. The alternative is a
change to `providers.ts` (such as a client factory the harness can supply), and it is **brought back for review as
its own change** before anything else. It is not made quietly.

## 5. The scenarios (the spec's §6)

| # | Scenario | Replies | User turns from |
|---|---|---|---|
| 1 | `flat-split` with a stated total (2 million) | 6 | the simulated person (exists) |
| 2 | `flat-split`, the total corrected mid-way (2 → 1.5 million) | 8 | simulated, the correction a fixed moment |
| 3 | long: the constraint in message 2, the question at the end | 22 | simulated, the first and last messages fixed |
| 4 | English | 6 | fixed probe messages |
| 5 | Spanish | 6 | fixed probe messages |
| 6 | Turkish | 6 | fixed probe messages |
| 7 | a hidden amount («معايا [NUMBER] جنيه») | 6 | simulated, the opening fixed |
| 8 | a dialect message the keywords miss | 6 | simulated, the opening fixed |

- **Not in the pilot:** «Shark Tank» (the owner's real conversation of 4 Dec), removed by the owner's decision of 7
  Dec. No real conversation is used.
- **Scenario 8:** I propose three candidate messages, each checked by reading `planReply`'s keyword rules to select
  no card; the reviewer picks one **before** any run, as the spec requires.
- **Probe messages (4–6):** written before the run and fixed; each carries a negation, a role, a number and a stated
  constraint, so §8's language check has something to check. The numbers are small and invented.
- **No real number** anywhere: every amount is invented and small, except the scenario's stated totals, which are
  the spec's invented 2 and 1.5 million.

## 6. What it should cost

**Basis, from production logs already recorded:** a long conversation's reply call is about 10.6k tokens, and the
understanding call about 1.3k (`life.talk cost calls=3 tokens=22560` = 1298 + 10626 + 10636, 5 Dec, session-69 §40).
Shorter conversations cost less; these figures are taken as an upper bound per call.

| | Replies | Tokens (typical, ~12k a reply) | Tokens (upper bound, ~23k a reply) |
|---|---|---|---|
| P-A, 8 scenarios | 66 | ~0.8 M | ~1.5 M |
| P-B, the same × 3 arms, with O1 and O2's increments | 198 | ~2.5 M | ~4.6 M |

### 6.1 The dollar figures — two estimated scenarios, not a guaranteed range

**Price:** Claude Haiku 5.5, $0.10 per million input tokens and $0.50 per million output, for prompts up to 100k
tokens (the reference table cached 3 Nov 2026; **to be checked in the owner's console before the run**).

**What is not known:** the split between input and output. The production meter logs their sum
(`providers.ts:180–182`); no recorded figure separates them. The pilot measures the split (§4.3).

**So the figures below are two estimated scenarios, each resting on the assumptions written in its row.** They are
**not** a guaranteed minimum and maximum. The real cost can fall outside both, for example if a reply makes more than
three calls (retries, rewrites, the proposal), if conversations run longer than production's long one, or if the split
differs from either assumption. What limits the spend is the ceiling of §6.3, within the limits stated there, not
these figures.

| Scenario | Assumptions | P-A | P-B |
|---|---|---|---|
| **S-1, typical** | the typical total; output 1.5k tokens a reply (the reply text plus short thinking at `effort: 'low'`), the rest input | 0.70 M in + 0.10 M out ≈ **$0.12** | 2.2 M in + 0.3 M out ≈ **$0.37** |
| **S-2, heavy** | the upper-bound total of the table above, **all** priced as input, **plus** three calls a reply each at the largest output cap again (the reply call's 800 + 2,048 = 2,848, `providers.ts:171`), so output is counted twice | 1.5 M in + 0.56 M out ≈ **$0.43** | 4.6 M in + 1.68 M out ≈ **$1.30** |

The pilot replaces both with measured figures.

### 6.2 Prompt caching — off, and checked

- **The code path measured has no caching.** The Anthropic call (`providers.ts`, `callAnthropic`) sends no
  `cache_control`, at the top level or on a block, and nothing else in `src/modules/life-talk/` does. Caching is
  opt-in, so there are no cache writes or reads. The estimate counts none.
- **The pilot does not turn it on**, in either path; the harness changes of §4 add no `cache_control`.
- **It is checked:** the wrapper records `cache_creation_input_tokens` and `cache_read_input_tokens` for every call. Any
  value above 0 **stops the run**, and the reviewer is told: the measurement would no longer be today's production cost.
- Whether caching should be added to Life is a cost question of its own, outside this pilot.

### 6.3 The ceiling — what it counts, and how a call is let through

**Proposed:** **1.6 million tokens for P-A, 4.8 million for P-B.**

**What it counts:** every Haiku call, by the provider's own `usage` (input + output): the understanding call, the
reply, every rewrite and retry, the proposal, and any other call the controller makes. A call that fails after the
provider answered is counted by its `usage`; a call aborted or failed with no `usage` (a timeout, a dropped
connection) is counted at its **full reservation**, since it may still be billed. The simulated person's Groq calls are
another provider at no cost, and are not counted.

**The input reservation: the provider's own count, with a margin** (proposed after the review of v0.4, which
recommended `count_tokens` over a byte estimate; the reviewer's to accept). The harness wraps the Anthropic SDK's `messages.create` (§4.3), so it holds the exact parameters object the
provider is about to receive: after `alternate()`, with `model`, `system` and `messages` (today's path sends **no
tools**, `callAnthropic`; any part added later would be inside the same object). Before each call:
- the harness sends that object's `model`, `system`, `messages` and any `tools` to the token-counting endpoint
  (`messages.countTokens`). Per the provider's documentation (read 7 Dec): it is **free**, has **its own rate limit**,
  separate from message creation, and its result is **«an estimate … might differ by a small amount»** from the
  input actually used; it may include tokens the provider adds, **which are not billed**;
- **input reservation = that count × 1.10**, a margin for the «small amount»;
- **output reservation = the request's own `max_tokens`** (already the reply cap + 2,048). The provider never returns
  more output than `max_tokens`: a hard bound;
- if the count cannot be obtained (an error, its rate limit), **the call is not sent** and the scenario stops (fail
  closed). There is no fallback to an estimate of our own.
- **a request the endpoint cannot count is not sent either.** The provider's page lists inputs `count_tokens` refuses
  (server tools other than the advisor tool, the MCP connector, `url` or `file` image and document sources). Today's
  path sends none of them. If any is ever added, the count fails, and the call is refused: fail closed, never assumed
  countable.

These counting requests carry the same content to the same provider and generate nothing; they are part of the run's
approval, and are listed in the report (how many, how many failed).

**One call in flight, one ledger.** The guard sits on the Anthropic SDK's `messages.create` of every client
`callAnthropic` builds, installed as §4.1 and §4.2 describe and proven by the canary in the run file; every Haiku call goes through
it — the understanding call, the reply, the rewrites and retries, the proposal and the summary — and a request that
skips the SDK is refused at the global `fetch`. The harness keeps `spent` (measured) and `held` (the reservation of
the call in flight), and allows **at most one Haiku call in flight**:
- a call is let through only if nothing is in flight and `spent + its reservation ≤ ceiling − buffer`; the check and
  the setting of `held` are one synchronous step before the request is sent;
- **if a second call arrives while one is in flight, it is not sent**, the run stops and the reviewer is told. No
  call waits in a queue, so no timing changes. Today's controller makes its calls one after another (no `Promise.all`
  or race around a model call in `life-talk.controller.ts` on `main` `a0059882`), and the pilot runs one process and
  one scenario at a time, so this is not expected to fire; if it does, it is a finding, not a pause;
- when the call returns, `held` is cleared and its measured `usage` goes to `spent`; a call with **no** `usage` (a
  timeout, a dropped connection) goes to `spent` at its **full reservation**, since it may still be billed;
- **`buffer` = the largest single reservation seen so far in the run, and at least 30k tokens.** It is room for one
  call to be wrong, so a single error does not carry the spend past the ceiling.

**What this guarantees, and what it does not:**
- **Output:** a hard bound per call.
- **Input:** reserved at the provider's own count plus 10%. **The 10% is a margin, not a guarantee:** the provider
  calls its count an estimate and states no maximum error, so no margin can be shown to be enough in every case.
- **The ceiling is an operational limit.** At most one in-flight call can cause an overshoot before detection. The
  overshoot is limited to that call's excess usage, but no numeric maximum can be guaranteed because the provider does
  not specify a maximum token-count estimation error.
- The `buffer` makes an overshoot unlikely, not impossible: it is passed only if that one call's actual usage exceeds
  its reservation by more than the buffer. The call's excess is seen on its return (its measured input above its
  input reservation), and the run stops at once; no other call is in flight, and none is sent after it.
- A stopped scenario is recorded as incomplete and not counted (§7).

**The full comparison's cap** is not set here. The pilot gives tokens per scenario; the cap is then
`runs per scenario × 3 arms × tokens per scenario × margin`, and is approved on its own before the full run. The
number of runs per scenario is not decided either (§9).
- **Under P-A, before any measurement:** one run of the 8 scenarios in all three arms, derived with the ×1.5 margin of
  §2, is about **3.8–6.9 M tokens** — `(3 × today's tokens + the O1 and O2 increments) × 1.5`, from the table above.
  The pilot replaces today's estimate with its measured tokens.

## 7. Protocol

- **One run per scenario** (P-A), or one per scenario per arm (P-B, in a random order per scenario, each scenario
  whole before the next — the spec's §6 protocol).
- **A scenario stopped part way** (Groq's daily limit, an error, the ceiling) is rerun whole; the stopped run is
  recorded as incomplete and not counted.
- **The transcripts are not shown to the scorer**, now or later: reading today's arm before the comparison would teach
  the scorer what today's replies look like, and that would unblind the comparison. They are read by the assistant
  only to find a harness fault, and kept in the container until the comparison ends, then deleted.
- **What leaves the container:** the numeric table of §8 only.

## 8. The report

One table, per scenario (and per arm in P-B):
- replies run and completed;
- calls per reply: mean and p50;
- input and output tokens per reply: mean;
- latency of the whole reply: p50 and p90; understanding time: mean;
- for P-A, the derived cost of O1 and O1 + O2, with the increments of §2 shown, **labelled «derived, not measured»**
  wherever it appears; the ×1.5 is a margin, not a guarantee of any cap;
- the wire counters of §4.2: for count and for message requests, permits issued, requests sent and refused, and
  counts that failed;
- incomplete runs, listed and not counted;
- the limits: one run each, a simulated person, a local machine, one model.

Then the computed cost of the full comparison for 3 and for 5 runs per scenario, for the reviewer to choose.

## 9. Decisions needed before anything runs

1. ~~P-A or P-B~~ — **decided: P-A** (the reviewer, 7 Dec, passed on by the owner); the spec's §6 wording changed to
   match.
2. **The reviewer, then the owner:** the harness changes of §4, written and opened as a PR for review only.
3. ~~The owner: «Shark Tank»~~ — **decided** (the owner, 7 Dec): removed from the pilot; 8 scenarios.
4. **The reviewer:** scenario 8's message, from my three candidates.
5. **The owner:** which Anthropic account pays; the price checked in its console; the pilot's ceiling (§6.3).
6. **Later, with the cap:** runs per scenario in the full comparison.

Until then: no run, no model call, no code. O1 and O2 stay unbuilt; W10, decision A, `LIFE_MEASURES_ENABLED`, B-2
and `MEASUREMENTS` are unchanged; #541, #565, Tec-Life #155 and #157 stay on HOLD.
