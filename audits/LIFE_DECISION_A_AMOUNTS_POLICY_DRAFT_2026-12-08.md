# Life — Decision A: large amounts in the coach — policy (A3) and the §5.4 amendment — **Draft**

> Truth State: **[Planned State]** · Governance State: **[Draft]** · Verification: **[Code Verified]** for
> what the code does today (`tec-core-backend` `main` at `045f1429` — `minimise` as #573 left it, and
> `providers.ts`; Tec-Life `main` at `4a7a6c22` — the privacy page; read 8 Dec 2026); **[Documentation Verified]** for the provider's terms (§2, dated).
> Nothing here is built. This document is not an approval to change code.

## 0. The decision, and what it is not

- **Decision A** (session-69 §44): `minimise` hides every run of 6+ digits before a person's words reach the
  model, so the coach never sees an amount of 100,000 or more («معايا 2000000 جنيه» → «[NUMBER]»). Held open
  until a data policy, then the provider's terms, then the spec, then the code.
- **Chosen (8 Dec 2026), as a policy in principle: A3, with limits.** A large amount, when Life is sure it is
  an amount, reaches the provider **as a range**, never as written. Everything else stays `[NUMBER]`.
  - The reviewer recommended A3 and set the limits in §1. The owner adopted it as the policy direction.
  - **It is not an approval** of this amendment's wording, of a change to `minimise`, or of any code. Each of
    those is its own step and its own approval.
- **Rejected:**
  - **A1**, hiding every amount, as today: the coach cannot see the size of a house, a car or savings, which
    is often the problem itself.
  - **A2**, sending the exact amount: privacy would then rest on the classifier alone, and one mistake sends
    a sensitive number in full.

## 1. The limits (the reviewer's, 8 Dec)

| Rule | Decision |
|---|---|
| Sending the exact amount | **forbidden**, in every path |
| A range is sent only with | a financial context **and** a currency marker from a closed list (§3.2) |
| A card, account, phone or other sensitive identifier | **hidden first**, even beside a currency word (§3.1) |
| The classification is not certain | `[NUMBER]` |
| The processing fails, or two rules conflict | `[NUMBER]` |
| Changing `minimise` | not before this amendment is reviewed and approved |

**What A3 does and does not do.** It **reduces** what reaches the provider: a range instead of a figure. It
does not make a misclassification harmless. A sensitive number taken for an amount would still leave as a
range, and a range is less, not nothing. That is why §3.1 runs first, and why every doubt is `[NUMBER]`.

## 2. The provider's terms — read, dated, and who read them

First Session Spec §5.4 requires the terms of the account and tier **actually used** to be read, dated and
recorded before building. Production's provider is set by `LIFE_TALK_PROVIDER`. The `life.attempt` lines of
7 Dec (#575) show `claude-haiku-5-5`, so the provider is Anthropic, through its API.

**Read on 8 Dec 2026:**
- the session fetched anthropic.com;
- the owner's phone screens covered `privacy.claude.com`, which is not reachable from the session.

| Question | What the source says | Source (effective / dated) |
|---|---|---|
| Training on API data | «Anthropic may not train models on Customer Content from Services» · «By default, we will not use your inputs or outputs from our commercial products (e.g. … Anthropic API …) to train our models» | Commercial Terms §B (eff. 17 Jun 2025) · privacy.claude.com «Is my data used for model training?» (19 Aug 2026) |
| Exceptions to «no training» | explicit feedback or bug reports (e.g. thumbs up/down), or «otherwise choose to allow us». Feedback is stored «for up to 5 years» | privacy.claude.com, same article |
| Retention | «For Anthropic API users, we automatically delete inputs and outputs on our backend within 30 days of receipt or generation, except»: a longer-retention service under our control (Files API); a zero-data-retention agreement; «to enforce our Usage Policy»; «in compliance with the law» | privacy.claude.com «How long do you store my organization's data?» (1 Jul 2026) |
| Longer periods inside those exceptions | the reviewer's reading of Anthropic's Privacy Center: content flagged under the Usage Policy kept up to **2 years**, safety classification scores up to **7 years**. **Not seen in the owner's screens**; recorded as the reviewer's reading, to be confirmed with a link before §5 wording is final | reviewer, 8 Dec |
| Roles | «Customer is the controller and Anthropic is Customer's processor». The DPA is «incorporated into these Terms by reference» | DPA §B.1 (eff. 24 Feb 2025) · Commercial Terms §C |

**The account itself — read 8 Dec 2026** (the owner's screens of Claude Console → Data controls, for the
organisation whose key Life uses):

| Setting | State | What it means for Life |
|---|---|---|
| Data retention | **On · 30 days** (organisation default) | inputs and outputs are kept 30 days «and may be accessed by Anthropic for safety and security purposes». Off would be zero data retention, which needs sales. **TEC has no zero-data-retention agreement** |
| Allow user feedback | **Off** | no feedback reports, with the full prompt and response, are sent to Anthropic |
| Allow Claude Code metrics logging | On | Claude Code usage metrics. Not Life's API content |
| Inference geo | Allowed: Unrestricted · Default: **Global routing** | a request may be processed in any region |
| Workspace geo | United States | the workspace stores its data in the United States |

- No data-sharing or partner-program setting appears on that page.
- The reviewer reads the docs as saying the Development Partner Program covers Claude Code data only, not
  standalone API calls.
- With feedback off, none of the training exceptions above applies to Life's requests, **as far as these
  settings show**.
- **Nothing in Life sends feedback to Anthropic.** The coach is a server-side API caller with no feedback
  button that reaches Anthropic. That shows Life sends none; it is not proof that the account allows nothing.

**What this means for A3.**
- Whatever reaches the provider is kept **up to 30 days**, longer if flagged.
- It is used for training **only** through the exceptions above.
- So the range, not the figure, is what can be kept. That is the point of A3.

## 3. The amendment to First Session Spec §5.4 (proposed wording)

To be added to §5.4's «Minimised first» item, after the existing list. The existing rule stays. This
amendment adds one exception, and only under every condition below.

### 3.1 Order: sensitive first, then amounts

For each number span that `minimise` finds (#573: digit groups joined by 1–3 non-letter, non-digit
characters, a bracketed prefix and a leading «+»), with 6+ digits in all:

1. **Sensitive patterns first.** The span stays `[NUMBER]` / `[PHONE]` (today's labels) when any of these
   holds:
   - it starts with `0`, `+` or `00`, or has a bracketed prefix;
   - it has more than 12 digits;
   - it groups as a card does (four groups of four, or 13–19 digits in all);
   - letters are inside it (IBAN-like);
   - a sensitive marker is in the same clause (from the previous `.`, `،`, `,`, `؛`, `?`, `؟` or line break to
     the next). The closed list: «رقم», «حساب», «كارت», «بطاقة», «فيزا», «ماستر», «موبايل», «تليفون», «هاتف»,
     «واتس», «IBAN», «account», «card», «phone», «number», «ID».
2. **Only then, amounts.** A span not caught by step 1 becomes a range (§3.3) only when all of these hold:
   - it parses to **one** integer under **one** reading: plain digits, or groups of exactly three after the
     first, joined by one separator kind used throughout;
   - a currency marker from §3.2 is **directly** before or after it, with only whitespace between;
   - its value is at least 100,000 and below 10¹².
3. **Otherwise `[NUMBER]`**, the rule today.

### 3.2 Financial context: the closed list of currency markers

| Currency | Markers (Arabic and English, Arabic-Indic digits included) |
|---|---|
| EGP | جنيه · جنيهات · جنية · ج.م · ج · EGP · LE · L.E. |
| SAR | ريال · ر.س · SAR |
| AED | درهم · د.إ · AED |
| USD | دولار · $ · USD |
| EUR | يورو · € · EUR |
| π | π · باي · Pi |

- A marker not on the list is no marker: the result is `[NUMBER]`.
- The list grows only by amending this table.
- A word such as «فلوس» or «تمن», without a currency marker, is context but not a marker, so the result is
  `[NUMBER]`. The rule is meant to under-reach.

### 3.3 The range: deterministic, coarse, never the figure

- **Bands**, 1 – 2.5 – 5 per decade, from 100,000 to 10¹²:
  - 100K–250K · 250K–500K · 500K–1M · 1M–2.5M · 2.5M–5M · 5M–10M · 10M–25M · … · 500B–1T.
  - A value on a boundary goes to the higher band.
- **The placeholder:** `[AMOUNT <low>–<high> <CODE>]`, for example `[AMOUNT 1M–2.5M EGP]`.
  - Written in Latin letters and digits whatever the message's language, so it cannot be read back into the
    original digits.
  - `<CODE>` is the currency's code from §3.2.
- **Nothing else** of the figure is kept: no digit beyond the band, no rounding to two significant figures,
  no «about».
- A pure function: the same input always gives the same output, with no model involved.

### 3.4 Fail closed

Any of these gives `[NUMBER]` for that span:
- an exception inside the classifier;
- a parse that yields two readings;
- a span both sensitive and monetary;
- an unknown currency;
- a value outside the bands.

There is no path where the span is sent as written.

## 4. Tests the implementation PR must carry (before review)

- **Fixtures, Arabic and English, Arabic-Indic digits included:**
  - each currency marker before and after;
  - each band boundary;
  - each sensitive pattern beside a currency marker (§3.1 wins);
  - two readings, `[NUMBER]`;
  - a sensitive number and an amount in one message.
- **The original never reaches the provider.** For every fixture, the request body built for the provider does
  not contain the original digit sequence, with separators or without, at every `minimise` call site:
  - `history.ts`, `memory.ts`, `awareness.ts`, `proposal.ts`, and the controller's own.
- **Nor any log, error or retry:**
  - the `life.attempt` and cost lines carry counts only (#575), and a test asserts no fixture's digits appear
    in any line logged during a request;
  - a provider error's body is not logged;
  - a retry, an empty-answer retry or a refused `reserve()` resends the minimised text, never the raw text.
- **Mutations:** removing step 1, the closed list, or the fail-closed branch each fails at least one test.
- **Off by default:** the range is behind its own switch, proposed as `LIFE_AMOUNTS_AS_RANGE`.
  - Unset means today's behaviour, `[NUMBER]`.
  - Turning it on is its own approval, after the privacy page (§5) is live.

## 5. The privacy page (Tec-Life `src/app/privacy/page.tsx`, #118 / #119)

### 5.1 A finding: the page describes a design that is not in production

Section 7 of the page says what a person writes goes to «Anthropic (Claude), or OpenAI (GPT) when we use it». It
says «if that provider cannot answer, the same message is sent to the other», and that danger goes «only to
Anthropic». That is Tec-Life #119 (22 Nov), written for the «orchestra», tec-core-backend #541, which is on
**HOLD** and not merged.

The code in production (`tec-ai-service/src/modules/life-talk/providers.ts`, `main`):
- sends to **one** provider, chosen by `LIFE_TALK_PROVIDER` (`groq` by default, `gemini` only with a paid
  key, `anthropic`);
- has **no OpenAI**;
- has **no fallback** to another provider: «never on to another when it fails».

The page therefore names a provider that receives nothing, and a fallback that does not happen.
- It over-states rather than under-states, but it is not accurate.
- Its correction is **its own Tec-Life PR**, independent of A3, and needed whatever is decided here.

### 5.2 Wording proposed for A3 (added only when the switch is turned on)

> Large amounts of money you write (100,000 and above) are not sent as written. When Life is sure a number
> is an amount in a currency it knows, the provider receives only a range — for example «between 1 and 2.5
> million pounds». Anything Life cannot be sure is an amount, and any card, account or phone number, is
> replaced by [NUMBER].

And where the data is processed, from §2: the provider may process a request in any region, and keeps it in
the United States. That is a fact the page should state, whatever A3 becomes.

And beside the provider's retention:
- «up to 30 days, longer when needed to enforce the provider's usage policy or the law»;
- each period exactly as the provider's page states it on the day the wording ships, with its date.

## 6. Open — before the implementation is approved

1. ~~**The Anthropic organisation's data-use settings**, read on the account.~~ **Done 8 Dec** (§2): retention
   30 days, feedback off, global routing, US workspace.
2. **The longer periods inside the exceptions** (2 years and 7 years), confirmed with the source link, or
   dropped from §5.2.
3. **The privacy page correction (§5.1)**, its own PR.
4. **This amendment, reviewed.** Then the implementation PR with §4's tests. Then, separately, the switch.

## 7. Not changed

No code, no switch, no variable, and nothing in production. `minimise` behaves as #573 left it.
