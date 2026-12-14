# Life coach — cost report: the method (before the data) — **Draft**

> Truth State: **[Planned State]** · Governance State: **[Draft]** · Verification: **[Code Verified]** for the log
> formats (`tec-ai-service/src/modules/life-talk/life-talk.controller.ts` and `providers.ts`, `tec-core-backend`
> `main` at `045f1429`, read 8 Dec 2026); **[Documentation Verified]** for the price (§6, dated).
> **This document holds no result.** The numbers come only after the 14-day window (§1) has closed. Until then
> nothing here is a cost, a forecast or a budget.

## 0. What the report will answer, and what it will not

**It will answer, measured from production's own lines:**
- what the coach's provider calls cost in the window;
- what one reply costs;
- what each step adds to it;
- what failures cost.

**It will then project, labelled as projections:**
- what a month could cost under stated scenarios.

**It will not answer:**
- what the Haiku pilot or O1 / O2 would cost. They are not in production, so their costs stay estimates from
  their specification;
- the Anthropic invoice. That is an organisation-wide figure (§7);
- Life Pro's price.

## 1. The window

- **Start:** 7 Dec 2026, 19:54:45 UTC. That is the first start of `tec-ai-service` deployment `ed9b90fb`
  (#575), the first build that writes `life.attempt` lines (session-69 §52).
- **End:** 14 full days later, **21 Dec 2026, 19:54:45 UTC**.
- **A deploy of `tec-ai-service` inside the window** is recorded with its time and commit. The lines before and
  after it are only pooled if the change did not touch:
  - `life-talk.controller.ts`'s `attempt()`, `notSent()` or `costLine()`;
  - `providers.ts`;
  - the steps' prompts or `max_tokens`.

  Otherwise the window is split and each part is reported apart.
- **The settings in force are recorded at the start and at the end:**
  - `LIFE_TALK_PROVIDER` (`anthropic` on 8 Dec);
  - the model in the lines (`claude-haiku-5-5`);
  - the Console's inference geo (Global routing on 8 Dec).

  A change in the window splits it the same way.
- **Keeping the lines.** How long Railway keeps `tec-ai-service`'s logs on this plan is **not known** (§9).
  - The lines are exported **before** they can age out, as text, filtered to the two kinds in §2. Nothing else
    leaves the log store.
  - **The export is aggregated, not committed.** The KB receives the aggregates of §5 only, never raw lines.

## 2. The sources: two line kinds, and only these

**2.1 `life.attempt`**: one per provider invocation, and one per call that was due but not sent.

```
life.attempt req=<uuid> seq=<n> pass=<n> step=<talk|summary|proposal|understand|edit> n=<n>
  model=<id|-> outcome=<accepted|refused|empty|non200|error|not_sent> status=<http|-> tokens=<int|na>
  in=<int|na> out=<int|na> stop=<word|-> [why=<not_configured|daily_cap|cap_unavailable>] ms=<n>
```

| Field | Use in the report |
|---|---|
| `req` | groups the attempts of one request |
| `seq` | order inside a request. Railway can list a cost line above its attempts (session-69 §52), so `seq`, not the log order, is the order |
| `step` | the breakdown by step (§5.3) |
| `model` | the price row (§6). `-` on `not_sent` |
| `outcome` | the reason an attempt did or did not produce a reply. **Not** whether it was billed (§3) |
| `in`, `out` | **the only cost inputs.** Provider-reported input and output tokens (`msg.usage.input_tokens`, `output_tokens`) |
| `tokens` | `in + out`. Checked, not priced |
| `status`, `stop`, `why` | data quality and failure analysis |

**2.2 The cost line**: one per request that passed the request's checks.

```
life.talk cost    req=<uuid> calls=<n> tokens=<n> retries=<n> [skipped=<list>] attempts=<n>
                  reported_tokens=<n> unconfirmed=<n> result=<ok|503|error> ms=<n>
life.summary cost (same fields)
```

| Field | Use |
|---|---|
| `req` | joins the request to its attempts |
| `result` | `ok` is a delivered reply or summary; `503` and `error` are failures (§5.4) |
| `attempts` | must equal the number of non-`not_sent` attempt lines with this `req` |
| `reported_tokens` | must equal the sum of those lines' numeric `tokens` |
| `unconfirmed` | must equal the number of those lines with `tokens=na` |
| `calls`, `tokens`, `retries`, `skipped` | the older meter, kept for the record and not priced: `tokens` excludes what was not confirmed |

**2.3 Not used, on purpose:**
- The old lines: `life.<step> 200 model= … tokens=`, `skipped`, `empty`, `no_answer`, `provider_error`. Each
  repeats an attempt that already has its own line, so counting them too would count twice. The PR that removes
  them (due to be opened by 21 Dec) does not change this report.
- The `503 reason=` lines. They describe availability, not spend.
- Any other line of the service.

## 3. What is billed: the rule

**An attempt is priced if, and only if, it carries numeric `in` and `out`.** That is the provider's own usage
report. The `outcome` does not decide it.

| Outcome | Usually | Priced? |
|---|---|---|
| `accepted` | `in`/`out` numeric | yes |
| `refused` (a guard rejected the text) | numeric: the provider answered and was paid | **yes**, as wasted spend |
| `empty` | numeric: the provider answered with nothing usable | **yes**, as wasted spend |
| `non200` | normally `na` | only if numeric |
| `error` | `na` | no: counted as **unconfirmed** (§4) |
| `not_sent` | `n=0`, `na` | never: no call was made |

**Not every attempt is a reply**, and not every priced attempt produced one. Replies are counted from cost lines
(`result=ok`), never from attempts.

## 4. Data quality: the checks, and what each failure does

| Check | If it fails |
|---|---|
| Duplicate lines (same `req` and `seq`) | keep one; report the count |
| `attempts`, `reported_tokens` and `unconfirmed` on the cost line agree with the attempt lines (§2.2) | the request is **flagged**: its cost still enters the total, but it is excluded from per-reply figures; report the count |
| `in + out = tokens` on each priced attempt | flagged as above |
| Attempt lines with no cost line (a request that died before its line) | **orphans**: their cost enters the **total**, shown as its own line. They are **never** in per-reply or per-summary figures, which count only requests whose cost line says `ok` (§5.4) |
| A cost line with no attempt lines in the export | the export boundary cut the request: excluded, counted |
| `unconfirmed > 0` | reported as a count of attempts of **unknown cost**, never priced as 0 and never estimated. The measured total is then a **lower bound**, and the report says so |
| `in` > 100,000 on an attempt | priced at the over-100k row (§6) |
| A `model` other than `claude-haiku-5-5` | priced at its own row if listed, otherwise excluded and reported |
| The owner's test traffic | lines carry no person, so it cannot be told apart by user. The report includes it, says so, and, if the owner names test periods, gives the figures with and without them |

## 5. The calculations (measured)

**5.1 One attempt:** `cost = in × P_in + out × P_out`, at the row of §6 for its model and prompt length.

**5.2 One request:** the sum of its priced attempts. That includes `understand`, `edit`, `proposal`, every retry
and every refused or empty answer within it.

**5.3 Reported for the window**, each with its count:
- total priced attempts, total `in`, total `out`, **measured cost**;
- per **reply** (`life.talk cost`, `result=ok`, not flagged): mean, median and 90th percentile cost, and attempts
  per reply;
- per **summary** (`life.summary cost`, `result=ok`): the same figures;
- by `step`: the share of cost from `talk`, `understand`, `edit`, `proposal` and `summary`;
- **waste**: the cost of `refused` and `empty` attempts, and their share;
- **failures**: requests with `result=503` or `error`, and their cost, kept out of per-reply figures;
- **unknown**: the count of unconfirmed attempts (§4);
- a **daily series** of requests, replies and cost, so a single day's spike is visible.

**5.4** Totals include everything priced: failures, waste and orphans. Per-reply figures include only clean
`ok` requests, which excludes orphans, flagged requests, cut requests and failures. The report gives both,
never one in place of the other, and shows the total split into: clean requests, failures, orphans, flagged.

## 6. The price, its source and its date

Read on **8 Dec 2026** from https://platform.claude.com/docs/en/about-claude/pricing (the page shows no date):

| Model | Base input | Output | Cache write (5m / 1h) | Cache hit |
|---|---|---|---|---|
| Claude Haiku 5.5, prompts up to 100,000 tokens | $0.10 / MTok | $0.50 / MTok | $0.125 / $0.20 | $0.01 |
| Claude Haiku 5.5, prompts over 100,000 tokens | $0.50 / MTok | $2.50 / MTok | $0.625 / $1 | $0.05 |

**How the price is applied:**
- **Caching is not used:** no `cache_control` exists in `providers.ts`, so the cache rows do not apply. If a
  later build adds caching, the method must add the cache token fields first. `in` alone would then be wrong.
- **Geo:** the page applies **×1.1** to every token category with `inference_geo: "us"`. The organisation is on
  **Global routing** (8 Dec), so no multiplier applies. A change in the window is recorded (§1).
- **Batch** is not used.
- **The price is read again on the day the report is written.** If it differs, the report uses the price in
  force during the window, states both, and says where each came from.

## 7. The invoice is not Life's cost

The Anthropic Console's usage and cost are **organisation-wide**. `ANTHROPIC_API_KEY` is set on
`tec-ai-service`, whose TEC AI chat in the Hub (`chat.handler.ts:763`, Claude after a free provider fails) reads the same key. So the invoice for the
window is shown beside the measured figure as an **upper reference**, never as Life's cost.

A measured figure above the invoice means a pricing or parsing error, and the report stops there until it is
explained.

## 8. Projections: labelled, and only from measured inputs

**Every projection carries the word «projected» and its assumptions.** None is presented as spend.

| Input | From |
|---|---|
| cost per reply (mean and 90th percentile) | §5.3, measured |
| replies per active day today | §5.3's daily series, measured |
| summaries per reply | measured |
| scenario volume | **assumed**: ×1, ×10 and ×100 today's replies per day, plus one per-person illustration (stated as such) |

- **Monthly scenarios** = replies per day × 30 × cost per reply, plus summaries at their measured ratio and
  cost. Two are shown for each volume, never one number:
  - **«a monthly scenario at the mean cost per reply»**;
  - **«a monthly scenario at the 90th-percentile cost per reply»**.
- **Neither is a percentile of monthly spend.** Multiplying a count by a per-reply percentile does not give the
  90th percentile of a month (reviewer, #306). The report uses those names and no other.
- **The daily token cap is a token threshold, not a money limit.** `LIFE_DAILY_TOKEN_CAP` (`usage.ts`) counts
  `in + out` tokens. Its value was not read (masked, 8 Dec). What it does, from the code:
  - **What it limits:** a request is admitted only while the day's tokens are below the cap. It takes an estimate
    first, then settles to what it spent; an unreported count keeps the estimate.
  - **It is not a hard limit**, for two reasons:
    - **The reservation itself can pass the cap.** The atomic step checks `used >= cap`, then adds the whole
      estimate. It does not require `used + estimate <= cap`, so the day can be over the cap before any request
      has settled.
    - **Settling can add more.** A request that spends more than its estimate raises the day further after the
      call.

    The atomic step only stops requests running at once from all passing on a stale count.
  - **Unset, or not a positive number:** the cap is **off**. Nothing is reserved, Redis is not used for it, and
    nothing limits the day's tokens.
  - **Set, and Redis cannot be read:** the steps that must answer are refused before anything is sent, so no
    spend happens without the check.
- **If the owner reads its value,** the report gives the money it implies in two clearly labelled forms:
  - **conservative:** cap × **$2.50 / MTok**, the highest price any Haiku 5.5 token carries (output, prompts over
    100k), for each day;
  - **assumed mix:** cap × the window's **measured** share of input and output tokens, at the prices that
    applied. Labelled as an assumption.
- **Neither is presented as a guaranteed maximum.**
  - The report adds the largest day in the window, measured in tokens against the cap, to show how far a real
    day went past it.
  - If the cap is not read, the report says that the ceiling is unknown.

## 9. Open before the report is written

1. **Railway's log retention** for `tec-ai-service` on this plan, and how to export a 14-day range. The export
   must happen while the window is still held.
2. **`LIFE_DAILY_TOKEN_CAP`'s value**, if the owner wants the ceiling (§8).
3. **The owner's test periods**, if any, for figures with and without them (§4).

## 10. Not changed

No code, no setting, no variable, nothing in production. This document fixes the method before the data, so the
figures cannot be fitted to it afterwards.
