# TEC Life — One line per provider attempt: the design of §7(2) — Draft v0.9 (7 Dec 2026)

> Truth State: **[Planned State]**. Nothing here is built.
> Governance State: **[Draft]**, for the engineering reviewer's review. The owner chose it on 7 Dec as the first
> engineering item of Life's roadmap. Choosing it covers this design only. It does not approve code, a PR, a merge,
> a deploy or a model call. A merge to tec-core-backend redeploys `tec-ai-service`.
> Verification: **[Code Verified]** for §2, read on tec-core-backend `main` = `a0059882191ec7a32c4f48791088a9084a7de558`
> (Last verified on code: 2026-12-07).

**Source:** `audits/LIFE_PROVIDER_USAGE_ACCOUNTING_GAP_2026-12-07.md` §5 and §7(2), as merged in KB #299 and #300. The
reviewer set the scope on 7 Dec. The fix covers five things:
- each attempt's outcome;
- the provider-reported tokens;
- one id per request;
- no 503 for a request that goes on;
- a step's failure kept apart from the request's.

Also asked for in the engineering baseline: «Instrument every model call, including `propose()` and edit/rewrite
calls» (`audits/LIFE_ENGINEERING_BASELINE_2026-12-05.md` §8).

## 1. What it is for

Today the logs cannot answer three questions:
- **(a)** how many provider calls one reply made, and what happened to each;
- **(b)** how many tokens the provider reported for the reply, refused answers included;
- **(c)** whether a `503` line means the person got no reply.

After this change each of the three is answered by **counting lines**, with nothing estimated. The numbers come from
production, so they also answer part of what the Haiku pilot was to measure for today's arm (P-A). They do not cover
O1 and O2, which are not built (§9).

## 2. What the code does today (`life-talk.controller.ts` at `a0059882`)

| Exit from `ask()` | Line today | Provider called? |
|---|---|---|
| No provider or key | `life.<what> 503 reason=not_configured` (271) | No |
| Day's cap reached | `life.<what> 503 reason=daily_cap` (292) | No |
| Cap unreadable | `life.<what> 503 reason=cap_unavailable` (296) | No |
| 200, accepted | `life.<what> 200 model=… turns=… tokens=… ms=…` (337) | Yes |
| 200, empty | `… model=… empty stop=…` (316); a second one: `… empty again …` (323) | Yes |
| 200, empty, and the retry's `reserve()` refused (cap reached or unreadable; not for the optional steps) | none: the retry is skipped silently (318, 324) | No, for the retry |
| 200, text refused by `accept` | none of its own | Yes |
| Not 200 | `… model=… skipped status=…` (344) | Yes |
| Exception (timeout, network) | `… model=… provider_error=<name>` (350) | Unknown |
| No model left | `life.<what> 503 provider_status=… turns=… ms=…` (356) | — |

- The reply's cost line: `life.talk cost calls=… tokens=… retries=… [skipped=…] ms=…` (768). It is written only on the
  success path.
- `unavailable()` (181) throws the 503 from 432, 796, 843 and 882, so none of them writes a cost line.
- `summary` has no meter at all.
- `CallResult` carries a total `tokens` only (`providers.ts:75`). Anthropic gives input and output apart (`180`,
  `182`) and the code adds them together.

## 3. The design

### 3.1 One line per attempt

**The rule:** each actual invocation of `callLifeModel` writes exactly **one** attempt line. Each `reserve()` that refuses
an invocation that would otherwise have happened writes its own **separate** `not_sent` line. One pass can therefore
write several lines; test 3 shows an `empty` line and two `not_sent` lines in one pass.

The line is written at `log` level for an accepted answer, and at `warn` for anything else:

```
life.attempt req=<id> seq=<s> pass=<p> step=<what> n=<k> model=<model> outcome=<o> status=<http|-> tokens=<n|na> in=<n|na> out=<n|na> stop=<reason|-> ms=<n>
```

| `outcome` | When | `tokens` |
|---|---|---|
| `accepted` | 200, non-empty, `accept` true | as reported |
| `refused` | 200, non-empty, `accept` false. **This is new: today it leaves no line of its own** | as reported |
| `empty` | 200, empty content (thinking only, a refusal, cut at `max_tokens`) | as reported (`providers.ts:180`) |
| `non200` | status ≠ 200 (429, 529, 401, …) | `na` |
| `error` | an exception; `stop=` carries the error's **name** only (`TimeoutError`, …) | `na` |
| `not_sent` | not configured, daily cap, cap unreadable. `status=-`. **Not counted as an attempt** | `na` |

**A `not_sent` line records a step that was not sent. It is not a provider call.** Its fields are fixed:

```
life.attempt req=<id> seq=<s> pass=<p> step=<what> n=0 model=- outcome=not_sent status=- tokens=na in=na out=na stop=- why=<w> ms=<n>
```

- **`n=0`** is reserved for `not_sent` and means «no invocation». A real attempt is numbered from 1.
- **`why`** is one of `not_configured`, `daily_cap` or `cap_unavailable`, and appears on this outcome only.
- **The name `life.attempt` is kept on purpose:** one search for `life.attempt req=<id>` lists everything every step
  of a request did, sent or not. `outcome=not_sent` with `n=0` is what says that nothing was sent.

**The rule:** **every** `reserve()` that refuses an invocation the code would otherwise have made writes **its own**
`not_sent` line. There is one line per refusal, never one per step. In `ask()` that happens at:
- **(a) the top of the model loop** (292, 296): the cap reached or unreadable before a model's first call. `ask()`
  **returns** there, so (a) happens at most once in a pass and is always its last line. `not_configured` (271) comes
  before the loop, ends the pass the same way, and has no model;
- **(b) the empty-answer retry** (318, 324): its `reserve()` refuses after a model's first answer came back empty.
  Here `ask()` does **not** return. It goes on to the next model in the loop, whose own `reserve()` may then refuse,
  which is (a), or let it be called (`n` goes on). So (b) can happen **once per model** in a pass, and with Groq's list
  of models, more than once in a pass. With Anthropic the list has one model, so at most once. (b) is not written for
  `edit` and the understanding, whose retry is skipped by design (`optional`, 282). Found in the fifth reading of the
  code; the loop's continuation, in the reviewer's seventh reading.

Neither `n` nor `attempts` grows on these paths. An attempt line with any other outcome is written only **after** an
invocation returns or throws.


Rules:
- **Numbers and fixed words only.** No text of the conversation, no prompt, no user id, no error message. The same
  rule as today's lines (350's comment).
- **Three numbers place every line** (the reviewer, seventh reading: several `ask('talk', …)` calls in one request
  each started `n` at 1, so lines with the same `step` and `n` could not be told apart):
  - **`seq`** counts every `life.attempt` line of the request, `not_sent` included, from 1. It gives the request's
    lines one total order, whatever the log's interleaving with other requests. **When it is assigned:** once per
    line, at the moment that line is written, from the request's counter in the `Meter`. Nothing else moves it.
  - **`pass`** counts the `ask()` calls of the request, from 1. It goes up on each call, whatever its step, so
    `talk`'s reply, its rewrites, the edit and the proposal each get their own pass. **When it is assigned:** once,
    on entry to `ask()`, before `not_configured` (271) is checked. So a pass that writes only a `not_sent` line still
    has its own number, and every line of that call carries it.
  - **`n`** counts the **invocations** within one pass, from 1, across the models of the loop and the empty-answer
    retry. It is not reset per model. `n=0` is `not_sent` only.
  - The edit and the understanding have no retry (`optional`, 282).
- `in` and `out` are given when the provider reports them. Today that is Anthropic only (§3.4). Elsewhere they are
  `na`.

### 3.2 One id per request

`req` is a full `crypto.randomUUID()` (the reviewer, Q3: 8 hex characters are only 32 bits), made with the
`Meter` where the request starts: `talk` (378) and `summary`. It travels in the `Meter`. It is random and **not derived from the person**, so it links the lines of one request and
nothing else. It is not stored, and it is not returned to the page.

### 3.3 The cost line, on every exit, for both routes

The meter grows three fields:

| Field | Meaning |
|---|---|
| `attempts` | the times `callLifeModel` was **invoked**: attempt lines with an outcome other than `not_sent`. It equals today's `calls`, now with a check behind it. A `not_sent` line is never an attempt. An `error` attempt may not have reached the provider at all; that is why it is also `unconfirmed` |
| `reported_tokens` | the sum of the **numeric** `tokens` the provider reported on those lines, refused, empty and accepted alike. It is a **known lower bound**, never a total: `na` is never counted as 0, and no estimate is ever added (not even Redis's estimate kept on a 200 with no usage, audit §4) |
| `unconfirmed` | attempts with `tokens=na` (`non200`, `error`, or a 200 with no usage). While it is above 0, the reply's provider usage is **not known**, only bounded below by `reported_tokens`. **Its unit is the attempt:** each attempt counts once, whatever the reason. The reasons are not counted here; they are read from each attempt line's `outcome` and `status` |

- **`talk`:** the `try` opens on the line right after the meter is made (378). Every `ask()` of the request is
  called after that point: the understanding (408), the reply (431), the rewrites (802), the edit (811) and the
  proposal (849). So every attempt line and every `not_sent` line of a request is written **inside** the `try`, and
  its `finally` writes the request's one cost line:
  - `result=ok` when the route returns;
  - `result=503` when an `HttpException` with status 503 leaves it (`unavailable()`, 181);
  - `result=error` for any other exception, which is then rethrown unchanged.
- **The exits before the meter**, 401 (367), 400 (370) and 429 (373), make no provider call and write no
  `not_sent` line, so they write **no** cost line. That is the only case with no cost line, and it is the same today.
- **`summary`:** gets a meter of its own, made after its 429 check, with the same `try … finally` around the `ask()`
  (879) and `unavailable()` (882). It writes `life.summary cost …`.
- **Invariant:** a request with any `life.attempt` line (`not_sent` included) has exactly **one** cost line with the
  same `req`.
- **The line:** the existing keys keep their names and their meaning, and the new ones follow:

```
life.talk cost req=<id> calls=… tokens=… retries=… [skipped=…] attempts=… reported_tokens=… unconfirmed=… result=ok|503|error ms=…
```

`tokens` stays the accepted answers only, as today. The gap between it and `reported_tokens` is the number §5.1 of
the audit could not see.

### 3.4 Input and output tokens (`providers.ts`)

`CallResult` gains optional `in` and `out`. Anthropic fills them from `msg.usage.input_tokens` and `output_tokens`, and
`tokens` stays their sum, as today. Groq and Gemini leave them unset.

**Why:** Haiku prices input and output differently ($0.10 / $0.50 per MTok up to 100K-token prompts, the owner's
Console on 7 Dec). A total cannot be priced.

### 3.5 No 503 for a step that fails while the request goes on

The `ask()` exhaustion line (356) becomes:

```
life.<what> no_answer provider_status=… turns=… ms=…
```

For **every** step. Whether the **request** failed is said once, by the cost line's `result=`. So:
- `edit` and `proposal` failing → `no_answer`, and the request ends `result=ok`;
- `summary` failing → `no_answer`, then `life.summary cost … result=503`;
- `talk` failing → `no_answer`, then `life.talk cost … result=503`.

**The not-sent paths (271, 292, 296, and the refused retry, §3.1)** (the reviewer, Q1): their record is the `life.attempt … outcome=not_sent
status=-` line. It never says the provider answered 503, because no provider was called. The HTTP behaviour is kept
as it is: the route still answers 503 (`capacity` or `Unavailable`) when the request fails. Their old lines
`life.<what> 503 reason=…` are kept **only** for the transition of §4, with the other old lines, then removed.

## 4. What does not change

- Redis: `reserve`, `settle`, the estimate and the cap are unchanged.
- Which answer is accepted, any guard, any retry, `MAX_RETRIES`, `force`, any prompt, any model.
- The reply the person sees, and the HTTP status of either route.
- TEC AI's chat path, and its use of `ANTHROPIC_API_KEY`. Separating that key is a different item.
- The existing `life.<what> 200 …`, `empty`, `skipped`, `provider_error` and `503 reason=…` lines (the reviewer, Q2).
  **The transition:**
  - they stay **until the follow-up PR that removes them is deployed**, so the owner's way of reading the logs keeps
    working;
  - that PR is opened once this one is Runtime Verified (§6, step 3);
  - the **14 days** count from the **deploy of the implementation PR in tec-core-backend** that adds the attempt lines.
    They do not count from the merge of this design PR (KB #302), which deploys nothing. They bind the **opening** of
    that PR only. Its review, merge and
    deploy each keep their own approval, so no date is promised for them;
  - until it lands, a test pins that each old line still has its `life.attempt` twin.

## 5. Tests (written first, failing on `main`)

1. Each outcome of §3.1 writes exactly one `life.attempt` line with the right `outcome`, `status` and `tokens`. The
   `refused` case is new: today it writes nothing.
2. **The invariants, for every test reply:**
   - the number of `life.attempt` lines with `req=X` and outcome ≠ `not_sent` equals `attempts`;
   - the sum of their numeric `tokens` equals `reported_tokens`;
   - the count of `tokens=na` among them equals `unconfirmed`.
3. A `talk` that ends in `unavailable()` writes `life.talk cost … result=503`. Today it writes no cost line.
   - **The early exits:** the daily cap reached on the **first** `ask()` writes `outcome=not_sent`, then
     `life.talk cost … attempts=0 reported_tokens=0 unconfirmed=0 result=503`.
   - The same holds for a cap left unreadable, and for no provider. The line carries `n=0 model=- why=<w>`.
   - **The refused retry:** a non-optional step whose first answer is empty and whose retry the cap refuses writes the
     attempt line `n=1 outcome=empty`, then `n=0 outcome=not_sent why=daily_cap`. `attempts` counts 1.
   - An optional step (`edit`, the understanding) with an empty answer writes **no** `not_sent` line. Its retry is
     skipped by design, not refused.
   - **The loop goes on after a refused retry** (a model list of two, as Groq's is), and the test reads these lines
     in order:
     - model 1: `seq=1 n=1 outcome=empty`, then `seq=2 n=0 outcome=not_sent why=daily_cap` (b);
     - model 2: `seq=3 n=0 outcome=not_sent why=daily_cap` (a), and the pass ends;
     - so two `not_sent` lines in one pass, and `attempts=1`.
   - The same with model 2's `reserve()` open instead: model 2's call is `n=2`, and there is one `not_sent` line.
   - 401, 400 and 429 write neither line.
   - An unexpected exception writes `result=error`, and the route's response is unchanged.
   - **Every test** checks the invariant of §3.3: any `life.attempt` line ⇒ exactly one cost line with its `req`.
4. A refused `proposal` and an empty `edit` write `no_answer`, never `503`, and the request ends `result=ok`.
5. `summary` writes `life.summary cost …`, with `result=503` when it fails.
6. Anthropic's `in` + `out` = `tokens`. Groq and Gemini give `in=na out=na`.
7. **No text from the conversation or the prompts in any log line**, the new ones and the existing ones alike. A
   marker word is put in each place text could come from, and no line written during the test may contain it:
   - the conversation (user and assistant turns);
   - the system prompt and any block added to it;
   - an exception the provider call throws, with the marker in its **message** (only its `name` may appear, as at
     350 today);
   - a non-200 answer whose body carries the marker (the body is never read into a line);
   - a 200 whose `stop` reason is an unexpected string carrying the marker: `stop=` is written only if it matches
     `^[a-z_]{1,32}$`, else `stop=other`.
   The model name and the step name are configuration and code, not text from a person, so they may appear.
8. `req` is the same on every line of one request and different between two requests.
   - `seq` runs 1, 2, 3 … with no gap or repeat over a request's `life.attempt` lines.
   - `pass` goes up by one on each `ask()` call.
   - In a request with a rewrite, the reply's pass and the rewrite's pass both have an `n=1`, and `pass` tells them
     apart.
9. Existing assertions updated, not weakened: `life-talk-cost.spec.ts` matches `…retries=0 ms=\d+$` at lines 50, 99
   and 132, and the new keys sit before `ms=`. The pilot's parser, `pilot-scenarios.ts`, is **not
   on `main`**: it exists only on #574's branch (Draft, HOLD). It reads `retries=` and `ms=` only (lines 107–111
   there), so the new keys do not break it if #574 is ever merged.

**Run locally:** `npx jest` in `tec-ai-service`, plus `tsc` and `eslint` on the changed files. GitHub Actions is on a
billing hold.

## 6. Rollout and the check after deploy

1. **The implementation PR in tec-core-backend** (not this design PR, KB #302) is **review only**. It stays Draft until
   the reviewer approves, and is merged only on the owner's word. Merging it deploys `tec-ai-service`.
2. After the deploy, Deploy Logs show one start, the schema up to date, and no `ERROR`.
3. **One conversation on the owner's phone**, with invented content and no number. For its replies, read the
   invariants of §5.2 straight from the Deploy Logs: attempt lines against `attempts`, the tokens' sum against
   `reported_tokens`, and `result=ok`.
4. **Rollback:** redeploy the previous deployment. Nothing is stored, so nothing needs undoing.

**Risk:** more log lines, about one more per reply. Railway's log volume is not a known limit here.

## 7. The reviewer's answers (7 Dec, on head `ec1b20ef`)

| Question | Decision | Where |
|---|---|---|
| 1. «503» on the not-sent paths | `outcome=not_sent` is the record, never a provider 503; HTTP behaviour kept | §3.5 |
| 2. The old lines | Kept for one release, with the transition stated | §4 |
| 3. `req` | The full UUID | §3.2 |
| 4. `in` / `out` | In this PR | §3.4 |

## 8. Changes after the first reading (v0.2)

The reviewer's three points (7 Dec), all taken:
- **`attempts`** means invocations of `callLifeModel`. `not_sent` is never one. An `error` may not have reached the
  provider (§3.3).
- **`reported_tokens`** is a known lower bound, never a total. `na` is never 0, and no estimate is added. While
  `unconfirmed` is above 0, the usage is not known (§3.3).
- **`unconfirmed`** counts attempts, one each, whatever the reason; the reasons stay on the attempt lines (§3.3).
  Added after the second reading.
- **`not_sent`** is written only where an invocation was due and did not happen (§3.1; a fourth path added in v0.7). Added after the
  second reading.
- **The privacy test** covers every log line, and every source of text: exception messages, error bodies, the stop
  reason and the prompts, not only the conversation (§5.7).

### After the eighth reading (v0.9, the reviewer on head `4208fe85`)

- §3.1's opening line said each pass writes exactly one line, which v0.8's own test 3 contradicts. It now states the
  rule: one attempt line per actual `callLifeModel` invocation, and one separate `not_sent` line per refused
  `reserve()`.
- When the counters move is fixed: `seq` once per line, as it is written; `pass` once, on entry to `ask()`, before
  271.

### After the seventh reading (v0.8, the reviewer on head `72062eb7`)

- **Numbering:** `n` restarted at 1 in each `ask()` call, so a request with rewrites had several `step=talk n=1`
  lines. Every line now carries `seq` (request-wide, every line) and `pass` (per `ask()` call), and `n` counts
  invocations within a pass across models (§3.1).
- **The refused retry:** `ask()` does not return there; the loop goes on to the next model. The rule is now one
  `not_sent` line **per refused `reserve()`**. (b) can repeat once per model, and (a) ends the pass. Test 3 reads the
  two-model case line by line.

### After the sixth reading (v0.7, the reviewer on head `aea664e1`)

- **`not_sent` (§3.1):**
  - its line is fixed: `n=0`, `model=-`, `status=-`, `tokens/in/out=na`, `stop=-`, and `why=<w>`;
  - it is said to record a step not sent, never a provider call;
  - the name `life.attempt` is kept, so one search lists a request's every step.
- **Found while writing it:** a fourth not-sent path, the empty-answer retry refused by the cap (318, 324). Today it
  is silent. It is now in §2, §3.1 and test 3.
- **§4:** the 14 days count from the deploy of the **implementation** PR, not from this design PR.

### After the fifth reading (v0.6, the reviewer on head `dbe7515c`)

- §6, step 1: it now names the **implementation** PR in tec-core-backend as the one that stays Draft. This design PR is
  a KB document; merging it deploys nothing.
- The PR description is brought in line with the file: `result=ok|503|error`, and the privacy test over every line.

### After the fourth reading (v0.5, the reviewer on head `af63a875`)

- §3.3: the line's format reads `result=ok|503|error`.
- §4: the reference now points to §6, step 3. Before, it named a §6.3 that does not exist.
- §4: «one release» is replaced by «until the follow-up PR is deployed». The 14 days bind its opening only.

### After the third reading (v0.4, the reviewer on head `ec1b20ef`)

- **A conflict was found.** §3.3 promised a cost line on every exit, and §3.1 put `not_sent` before any invocation,
  without showing that those paths reach the `finally`.
- **Resolved:**
  - the `try` opens right after the meter, before any `ask()`;
  - `not_sent` happens only inside `ask()`, so always inside the `try`;
  - the only exits with no cost line are 401, 400 and 429, which also write no attempt line;
  - `result=error` was added;
  - test 3 covers a `not_sent` on the first `ask()` (§3.3, §5.3).
- **§7:** the four answers applied.

## 9. What this does not do

- It does not measure O1 or O2, which do not exist. Their cost stays derived from the specification.
- It does not reconcile with the Anthropic invoice. The logs can now show what the provider **reported**, not what it
  **charged**.
- It does not separate TEC AI's use of the shared key.
- It does not change the Haiku pilot's HOLD, or tec-core-backend #574.
