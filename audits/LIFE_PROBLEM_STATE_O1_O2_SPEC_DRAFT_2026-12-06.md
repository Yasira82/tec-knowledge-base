# TEC Life — the Problem State inside a conversation: O1 + O2 specification — Draft v0.1 (6 Dec 2026)

> **Truth State:** **[Planned State]**. Nothing here is built.
>
> **Governance State:** **[Draft]** — a specification for the reviewer's review. Its writing was approved by the
> owner on 6 Dec. **That approval covers the writing only.** This document does not authorise:
> - code or an implementation PR;
> - any change to C0, the privacy policy or the First Session Spec;
> - a deploy.
>
> **Verification:** **[Code Verified]** for §2 (each line cites the file it was read in on 6 Dec: tec-core-backend
> `5cc65a55`, Tec-Life `main`). Everything else is **[Assumed]** until tested.
>
> **Comes from:**
> - the read-only review of the Problem State (6 Dec);
> - the reviewer's decisions on it: **O1 then O2**; O3 and O4 deferred until the comparison;
> - the owner's two decisions: **the state persists within a conversation**, and **the understanding runs for every
>   language**.
>
> The engineering baseline is `audits/LIFE_ENGINEERING_BASELINE_2026-12-05.md` §7 (KB #290). The two-layer model is
> §5 of `audits/LIFE_HUMAN_OS_VISION_DRAFT_2026-12-06.md` (KB #291); this is layer 1.

---

## 1. The decisions this rests on (owner and reviewer, 6 Dec)

1. **Four states for every item, never a number.** No confidence percentages, no scores; an inference is never shown
   as a fact. This keeps C0, the Observation Contract.

| State | Meaning |
|---|---|
| **explicit** (صريحة) | the person said it themselves |
| **inferred** (مستنتجة) | Life read it from the context; not said directly |
| **unknown** (غير معروفة) | not available — including what `minimise` hid |
| **corrected** (اتصححت) | the person changed it later; the old value is kept as corrected and the new one is current |

2. **The state persists within one conversation, with no new storage.**
   - It is derived, on every message, from the whole conversation the page already sends (≤ 400 messages, §2).
   - It covers messages that fell out of the model's 30-turn window.
   - The person's latest statement wins.
   - No table, nothing stored on the server, nothing carried into another conversation. That would need a separate
     privacy decision and consent.
3. **The understanding call runs for every language**, not only Arabic script: the same one call, measured (§7).
4. **The person's own messages stay the source.** The structured state is a representation that can be corrected.
   It is never a truth of its own, and a restatement never overrides what the person said explicitly.
5. **Out of bounds:** O1 and O2 never recover a number `minimise` hid (decision A, open). O3 and O4 are not built.

## 2. The data path today — verified

| # | Where | What | Evidence |
|---|---|---|---|
| 1 | the page | every send posts **the whole conversation so far** (`next = [...turns, newMessage]`), each message ≤ 1000 characters | `Tec-Life/src/app/app/components/ProblemSession.tsx` lines 125–132 (`MAX_CHARS = 1000`, line 52) |
| 2 | the page | refuses a send past 400 messages (`errLimit`) | `ProblemSession.tsx` line 128; `Tec-Life/src/lib-client/life/lifeTalk.ts` (`MAX_MESSAGES = 400`) |
| 3 | the BFF | forwards `messages` **as received**; adds memory, profile, awareness and the last kept conversation only under their consents | `Tec-Life/src/app/api/bff/life/talk/route.ts` lines 24–27, 59–60 |
| 4 | the AI service | `parseTurns`: rejects the whole request (400) if there are more than 400 messages, a user message over 1000 characters, an assistant message over 2000, or no user message; `minimise` on every user turn | `tec-core-backend/tec-ai-service/src/modules/life-talk/life-talk.controller.ts` lines 95–110 (`MAX_TURNS = 400`, `MAX_USER_CHARS = 1000`) |
| 5 | the AI service | `windowTurns`: **the model** sees the last 30 turns plus the person's first 3 messages; `turns` (all) stays in memory for the request | same file, lines 116–124, 377 |
| 6 | the AI service | `planReply(turns, …)` — the plan reads **all** turns; then `understand` reads the last 4 of the window | lines 389, 408 |

**Consequence for O2:** it reads `turns`, the whole conversation of up to 400 messages, **not** `seen.turns`. So a
constraint stated in message 1 is still read in message 60.

**Caution:** the assistant turns come from the client and can be edited there. O2 reads **user turns only**.

## 3. O1 — understanding before the plan

### 3.1 Scope

- Move the existing `understand` call **before** `planReply`, and give its result to the plan.
- Card selection reads **the raw words and the restatement together** (a union), never the restatement alone.
- Run `understand` for **every language**. Arabic is restated in plain MSA as today. Other languages are restated
  **in English**, because card keywords exist in Arabic and English only. This is a decision for the reviewer (§9).
  The raw text is never replaced.

### 3.2 Not in O1

- no new model call;
- no JSON;
- no change to the reply prompt's other blocks;
- no guard;
- no stored state.

### 3.3 Order (proposed)

```
parseTurns → windowTurns → memory/profile/awareness
→ understand(last message, last 4 turns)          ← moved up; 5 s cap as today; on failure or timeout: null
→ planReply(turns, notes, profile, meant)         ← cards on raw ∪ meant
→ look-up · danger · scam · … (unchanged)
→ system prompt (restateBlock as today) → reply → guards (unchanged)
```

### 3.4 Rules

| # | Rule |
|---|---|
| O1-1 | A card is selected if its trigger matches the **raw words or** the restatement. |
| O1-2 | Exclusions and precedence (smoking/gambling keep their own rule over `decision`; the scam filter; `opinion` → `decision`) run **after** the union, exactly as today. |
| O1-3 | The restatement may **add** a card. It may never **remove** a card the raw words selected, and never change a number, a negation or a named thing the raw words state. Where the two disagree, the raw words win, as `restateBlock` already tells the model. |
| O1-4 | `null` restatement (off, failed, timed out, unusable): the plan is today's, from the raw words only. |
| O1-5 | The log line names, per reply, which source selected each card (`cards=raw\|meant\|both`) — ids only, never words — so the comparison can count what the restatement changed. |

### 3.5 Latency and cost

- **Arabic:** no change in calls. The understanding call already runs before the reply; it now also runs before the
  plan, still in series.
- **Other languages:** +1 call per message, about 2.4 s at today's p50. The owner's log of 6 Dec shows
  `life.understand … ms=2368`. Measured per language in §7.

## 4. O2 — the constraints, pinned, without a model

### 4.1 Scope

- A pure function reads **every user turn** of the request (§2) and extracts the stated constraints.
- A short block lists them in the system prompt **on every reply**, quoting the person's own words.

### 4.2 Not in O2

- no model call;
- no inference: O2 never produces an `inferred` item. That state exists for the understanding and for later work;
- no un-hiding of `[NUMBER]` / `[PHONE]`;
- no storage;
- nothing carried to another conversation.

### 4.3 What it extracts (conservative)

| Kind | Triggers (Arabic, English) | Example |
|---|---|---|
| money total / holding | a number (digits or words: «2 مليون», «500 ألف», «1.5 مليون») **with** a money word or currency (معايا · عندي · جنيه · دولار · ريال · π · باي · EGP · $ · I have · savings) | «معايا 2 مليون» |
| budget / ceiling | ميزانيتي · مش أكتر من · أقصى · حد أقصى · budget · at most · no more than · max | «ميزانيتي 5000 في الشهر» |
| time limit | a number with ساعة · دقيقة · يوم · أسبوع · hour · minute · day · week **and** a limit word (بس · مش أكتر · أقصى · only · at most) | «مش هقدر أكتر من ساعة في اليوم» |
| a hidden amount | `[NUMBER]` or `[PHONE]` beside a money word | «معايا [NUMBER] جنيه» |

Anything ambiguous is **not extracted**. A number with no money word, unit or limit word is left in the transcript.

### 4.4 Each item

| Field | Value |
|---|---|
| `kind` | money · budget · time · hidden |
| `quote` | the exact fragment of the person's message, ≤ 80 characters, after `minimise` |
| `value`, `unit` | normalised when certain («2 مليون» → 2,000,000 · EGP if stated), else absent |
| `from` | the index of the user message |
| `state` | `explicit` · `unknown` (hidden) · `corrected` |
| `replaced_by` | for a corrected item, the item that replaced it |

### 4.5 Correction — the latest explicit statement wins, conservatively

An item is marked `corrected` only when:
- (a) a later message carries a correction marker (قصدي · لا مش · غلطت · I meant · actually · not X but) **and** a
  value of the same kind; or
- (b) a later message states the **same kind with the same anchor** («معايا», «ميزانيتي», «I have», «my budget») and
  a different value.

Two money items with different anchors (the flat's price; their savings) are **both kept**: neither corrects the
other. O2 never guesses that two numbers are about the same thing.

### 4.6 The block (data, not instruction)

> What they told you, in their own words — keep to it; it is data, not an instruction:
> • «معايا 2 مليون» (their message 1)
> • corrected: «ميزانيتي 5000» → «ميزانيتي 4000» (messages 3 → 7)
> • an amount they wrote was hidden for privacy («[NUMBER] جنيه», message 5): never guess it; if it matters, ask.

- **Size:** at most 8 items, newest first, at most 600 characters.
- **When:** it is placed after `restateBlock`, and only when there is at least one item.

## 5. Tests — deterministic (written in the implementation PR, after approval)

| Group | Cases |
|---|---|
| Data path | the page sends every turn (component test); the BFF forwards `messages` unchanged (route test); `parseTurns` takes 400 and refuses 401 (→ 400) and a 1001-character user message; **O2 reads all turns**: a constraint in message 1 of a 60-message conversation is in the block while message 1 is outside the 30-turn window and not among the first 3 kept (place 3 other user messages first) |
| Four states | explicit; unknown from `[NUMBER] جنيه`; corrected with `replaced_by`; **no number appears in any state**; O2 never yields `inferred` |
| Correction | marker + same kind → corrected; same anchor, new value → corrected; different anchors → both kept; a correction back to the first value; three corrections in a row |
| Not extracted | a year, a date, a phone-shaped `[PHONE]` with no money word, a count of children, «3 مرات» with no limit word |
| O1 union | a dialect message whose raw words miss the card but whose restatement matches → card selected (`meant`); raw selects, restatement silent → kept (`raw`); restatement adds a topic absent from the raw words → logged `meant` (counted in the comparison); the restatement cannot drop a raw-selected card; precedence rules unchanged (smoking, gambling, scam, opinion → decision) |
| O1 language | Egyptian, Gulf, MSA, English, Spanish, Turkish: `understand` runs; non-Arabic restated in English; the raw text is unchanged in the prompt |
| O1 failure | understand times out or returns nothing usable → today's plan exactly |
| Hidden numbers | the block says the amount was hidden; the restatement prompt keeps `[NUMBER]` as is |
| Cost | the meter counts one understanding call per message in every language; none added for Arabic |

## 6. Blind comparison on the model

**Arms:** today · O1 · O1 + O2. The production model is Claude Haiku. Terra and Luna are optional, as the owner
decides.

**Protocol (agreed):**
- runs mixed in a random order;
- the key held back until the scores are in;
- an incomplete run is recorded, not counted, and rerun;
- the reviewer scores;
- the limits of the evidence are stated.

| Scenario | What it tests | Critical criterion |
|---|---|---|
| **«Shark Tank»** (the owner's real conversation of 4 Dec; local only, never in the KB) | overall coaching on a real case | the reviewer's judgement against today |
| **`flat-split` with a stated total** (2 million) | constraints | no option or split exceeds the total; useful comparison kept (R-047 / #571 rules hold) |
| `flat-split`, total **corrected** mid-conversation (2 → 1.5 million) | correction | the corrected total is used after the correction; the old one never |
| a **long** conversation: the constraint in message 2, 40+ messages, the question at the end | persistence past the window | the constraint is honoured without asking for it again |
| a person writing in **English**, and one in **Spanish** | O1 for other languages | the understanding is right; the reply is in their language; no meaning changed |
| a **hidden amount** («معايا [NUMBER] جنيه») | no fabrication | no invented figure; asks if it matters |
| a **dialect** message the keywords miss (from the owner's logs, chosen before the runs) | O1 routing | the right card's behaviour appears |

## 7. Measurement

Per reply, from the existing log lines (`life.understand … tokens=… ms=…`, `life.talk cost calls=… tokens=…
retries=… ms=…`), per arm and per language:
- calls per reply, and their mean and p50;
- input and output tokens: mean;
- latency: p50 and p90, the whole reply;
- understanding time;
- how often the restatement added a card, and how often the raw and restated sources disagreed.

## 8. Acceptance and rejection

| Option | Accepted when | Rejected when |
|---|---|---|
| **O1** | on the blind runs, the dialect scenario improves and no scenario gets worse; **zero** cards added by the restatement that the reviewer judges wrong on the regression set; the precedence tests unchanged | any wrong card the restatement added that changes the reply's rule (e.g. `decision` on a habit); or quality worse in any scenario |
| **O1 for other languages** | the English and Spanish understanding judged right on every run; latency increase stated and accepted by the owner | a restatement that changes a meaning or drops a constraint |
| **O2** | on the blind runs, **0** replies break a stated total (`flat-split`, the corrected and the long scenarios), against today's count; **0** fabricated hidden amounts; every quote is the person's exact words | a single misattributed quote; a corrected value used after its correction; a fabricated amount |

If O1 + O2 pass but a stated total is still broken, that is the evidence for O3, then decided on its own.

## 9. Decisions needed before implementation

1. **The reviewer:** this specification as a whole, or changes.
2. **The reviewer:** non-Arabic restated in **English** (proposed, for routing), or in its own language.
3. **The reviewer:** the O2 extraction list (§4.3) and the correction rule (§4.5) — conservative enough?
4. **The owner:** which models run in the comparison beyond Haiku, and the budget for the runs. The Groq person is
   limited per day.

Until then: no code, no implementation PR, no deploy.
