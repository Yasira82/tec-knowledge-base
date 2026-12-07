# TEC Life — Provider usage accounting: the gap between `life.talk cost`, Redis and the provider's bill

> Truth State: **[Current State]**: the findings of §2–§5 describe the code as it is on `main` ·
> Governance State: **[Draft]**: a code review, saved by the owner's order on 7 Dec 2026 after the reviewer
> approved the scope. It approves no code change, no run, no model call and no production change ·
> Verification: **[Code Verified]**, read only, on tec-core-backend `main` =
> `a0059882191ec7a32c4f48791088a9084a7de558` (Last verified on code: 2026-12-07). **Not Runtime Verified:** no
> test was run, no model was called, and neither Redis nor the Anthropic invoice was read.

**Findings:** the engineering reviewer (§2–§5, §7), checked line by line against the same commit by this session, which
added §5.3 (the shared key, confirmed in code) and §5.4 (a silent path). Every **fact** below is backed by a file and a
line. Inferences, which are not measured, are kept apart in §6.

## 1. Summary

> The `life.talk cost` line is not a complete provider-usage ledger. It is emitted only when the talk request reaches
> its successful return path, and its token total includes only accepted responses. Redis records reservations and
> settlements for Life's provider calls, but it is not a complete Anthropic account ledger: unconfirmed provider
> outcomes may be released, and TEC AI's separate Claude fallback path does not use Life's Redis counter. Provider
> billing must therefore be reconciled independently before using these figures for Life Pro pricing or daily
> financial limits.

Not claimed here: a specific amount lost, a measured difference, or that Redis equals the Anthropic invoice.

## 2. Sources

All in `tec-ai-service/src/modules/`, at `a0059882`:

| File | Read for |
|---|---|
| `life-talk/life-talk.controller.ts` | `ask()` (257–358), `unavailable()` (181), the cost line (768), `spend()` (773–780), the summary (879) |
| `life-talk/usage.ts` | `reserve()` (136), `settle()` (169) |
| `life-talk/providers.ts` | the key (56), what a call returns (121, 145, 180, 186) |
| `chat/chat.handler.ts` | TEC AI's Claude fallback (763, 819) |

## 3. Three counters, three meanings

| Counter | Where | What it is |
|---|---|---|
| `meter.calls`, `meter.tokens` | the `Meter` of one talk request | `calls` counts every call sent (`307`, `320`). `tokens` adds only an **accepted** answer's count (`336`) |
| `life.talk cost …` | one log line (`768`) | Written only when the talk request reaches its successful return. It prints the meter |
| Redis `life:tokens:<UTC day>` | `usage.ts` | The daily cap. An estimate is reserved before each call (`reserve`, 136). After the call it is settled (`settle`, 169) |

## 4. Facts — Redis settlement (`ask()`)

| Provider outcome | What the code does | Line |
|---|---|---|
| A numeric usage returned | The reservation is settled to the usage count the provider returned, **before** the content is accepted or refused. What the provider charged is not inferred from this | 302, 327 |
| HTTP 200 with no numeric usage | Redis keeps the estimate (`'na'`). Whether the provider billed the call, and how much, is not known from the code | 302 |
| Not 200 (e.g. 429, 529, an `APIError`) | The reservation is released (`undefined`) | 302; `providers.ts` 121, 145, 186 |
| Timeout or network error | Released (`settleWith(…, undefined)` in the `.catch`) | 311, 322 |
| The settlement fails | `life.<what> usage_not_recorded` is logged and the earlier reservation stays | 304 |

**Consequence (fact):** a 200 with a count settles Redis to that count, whether or not `meter.tokens` gets it.

## 5. Facts — where `life.talk cost` falls short

### 5.1 Calls counted, tokens not

| Path | Code | In `life.talk cost` |
|---|---|---|
| A 200 with empty content (thinking only, a refusal, a reply cut at `max_tokens`) | `providers.ts:180` returns `content: null` **with** the token count; `ask()` logs `empty stop=…` (316) and asks once more | `calls` +1; **its tokens not added** |
| A 200 with text that `accept()` refuses | `336` is inside the `accept` branch | `calls` +1; **tokens not added** (see §5.4) |

### 5.2 No cost line at all

| Path | Code |
|---|---|
| The talk request ends in 503 after earlier calls succeeded | `unavailable()` (181) is called at 432, 796 and 843, all **before** the cost line at 768 |
| The summary | `ask('summary', …)` (879) has no meter. Its own `life.summary 200 … tokens=` line shows only when it succeeds |

### 5.3 The shared key (added in verification)

- Life reads `ANTHROPIC_API_KEY` (`providers.ts:56`). TEC AI's chat reads the same variable (`chat.handler.ts:763`) as
  its last fallback after the free providers (819).
- Both run in the same service, `tec-ai-service`.
- TEC AI's path does not call `reserve()`/`settle()`.

**Consequence (fact):** the usage attributed to the shared key may include both paths, and Life's Redis counter does not
record TEC AI's. This review does not establish that Life and TEC AI are the account's only consumers.

### 5.4 A silent path (added in verification)

A 200 whose text `accept()` refuses:
- adds 1 to `meter.calls` (307 or 320);
- adds nothing to `meter.tokens`;
- logs **no** `life.<what> 200` line (337, inside `accept`);
- logs **no** `skipped` line (344, only when `status !== 200`).

The cost line can therefore show more `calls` than the attempt lines logged. Nothing in the logs says why. A call is
sent to the provider and its answer refused, with no attempt line of its own. Whether the provider billed it is not
known from the code. This conflicts with C-96's Runtime Visibility Principle: «A silent runtime is an ungoverned
runtime», and «Silent Error Handler = Invisible Failure» (`knowledge-base/C-96___PLATFORM_RUNTIME_CONSTITUTION.md`,
§Runtime Visibility Principle and §Constitutional Rules).

In the two production checks so far, `calls` matched the visible lines (`memory/sessions/session-69.md` §48, §50), so
this path has **not been observed**. That is not evidence that it never happens.

### 5.5 No fixed ceiling on calls per reply

- `MAX_RETRIES` (239) caps ordinary rewrites through `spend()` (773–780).
- `spend(…, force = true)` passes the cap. The safety and leak paths use it (six sites, tec-core-backend #566).
- `ask()` itself asks once more after an empty 200 (316–324).
- With Anthropic, Life's model list has one model; Groq's has several.

`MAX_RETRIES` is therefore not the most calls one reply can make.

## 6. Inferences — not measured

- The cost lines in the logs can be **lower** than the provider's usage for Life's calls: §5.1, §5.2, the summary.
- Redis can be **lower or higher** than the bill for Life's calls:
  - lower if a call that timed out or failed was billed all the same (§4, released; whether it was is not known);
  - higher or lower by the estimate kept on a 200 with no count.
- Redis may **understate** the usage attributed to the shared key, because it does not record TEC AI's Claude calls
  (§5.3). The actual difference is not measured and depends on Life's settlements and estimates.
- How often each path happens is **unknown**. The logs as they stand cannot answer it for §5.4.

## 7. Recommendation — not approved, no code

1. Keep three numbers per request, and log them with one correlation id:

   | Measure | Meaning |
   |---|---|
   | `provider_attempts` | calls the code tried to send |
   | `provider_reported_tokens` | the sum of every numeric usage the provider returned, accepted or not |
   | `usage_unconfirmed` | calls with no reliable usage (timeout, error, 200 with no count) |

2. Log each attempt's outcome (accepted · refused by `accept` · empty · not 200 · error) before the reply is accepted
   or refused. This closes §5.4.
3. Write the cost line on every exit, 503 included.
4. Do not set Life Pro's price or the daily cap from `life.talk cost` alone. Do not treat Redis as the Anthropic
   invoice until TEC AI's Claude use is separated (its own key, or its own count) and the timeout and settlement cases
   are reconciled with the provider's usage report.

Each item is its own scoped PR, with its own tests, review and the owner's approval. A merge to tec-core-backend
redeploys `tec-ai-service`.

## 8. Limits of this review

- **Read only:** `main` at `a0059882`. No test was run, no model was called, and Redis was not read.
- The Anthropic invoice and the Console were not read.
- No production setting was read. In particular, **[Assumed]**: `LIFE_TALK_MAX_RETRIES` and `LIFE_DAILY_TOKEN_CAP`
  are as the code's defaults and the deployment describe.
- Nothing here changes the Haiku pilot's HOLD (`memory/sessions/session-69.md` §49).
