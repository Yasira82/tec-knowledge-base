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
| Inference geo | Allowed: Unrestricted · Default: **Global routing** | an API request may be **processed** in any region |
| Workspace geo | United States | the page says: «This workspace stores data and runs processing, such as code execution, in this geo». **Whether Life's API inputs and outputs are stored there is not established by this screen** (reviewer, #305) |

- No data-sharing or partner-program setting appears on that page.
- The reviewer reads the docs as saying the Development Partner Program covers Claude Code data only, not
  standalone API calls.
- **Training exceptions, kept apart** (reviewer, #305):
  - **feedback is Off**, read on the page, so the feedback exception does not apply to Life's requests;
  - **any other permission to use the data** («or otherwise choose to allow us») is **not established** by
    these screens: a setting elsewhere, a program, or an agreement. Nothing here says that all the exceptions
    are excluded. It is open (§6 item 1a).
- **Where API inputs and outputs are stored is open** (§6). It is stated only if an Anthropic source says it in
  so many words. Workspace geo is not taken to answer it.
- **Nothing in Life sends feedback to Anthropic.** The coach is a server-side API caller with no feedback
  button that reaches Anthropic. That shows Life sends none; it is not proof that the account allows nothing.

**What this means for A3.**
- Whatever reaches the provider is kept **up to 30 days**, longer if flagged.
- It is not used for training unless an exception applies. Feedback is off; whether any other permission
  exists is open (§6 item 1a).
- So the range, not the figure, is what can be kept. That is the point of A3.

## 3. The amendment to First Session Spec §5.4 (proposed wording)

To be added to §5.4's «Minimised first» item, after the existing list. The existing rule stays. This
amendment adds one exception, and only under every condition below.

### 3.1 Order: whole identifiers, then sensitive spans, then amounts

**Step 0 — whole identifiers, on the message, before any span** (reviewer, #305). `minimise`'s `NUMBER_SPAN`
(#573) cannot see an IBAN. Its joiner excludes letters, so a letter splits a number:
- «GB82 WEST 1234 5698 7654 32» becomes «82», then «1234 5698 7654 32»;
- «EG38 0019 0005 …» becomes «38», then the rest.

A rule about «letters inside the span» could therefore never fire. Step 0 is therefore **independent of
`NUMBER_SPAN`**. It reads the whole message as **tokens**: a token is a maximal run of letters and digits
(`\p{L}\p{N}`, Arabic-Indic digits included), and anything else is a boundary.

**0a — after a possible IBAN, every digit in its clause is hidden** (reviewer, #305 rounds 3 – 4). The rule
works on the **clause**, so it does not depend on guessing where the identifier ends.

- **Clause:** text between two clause stops. The stops are:
  - a line break;
  - `؟` `?` `!` `؛` `،` `,`;
  - a `.` that is followed by whitespace or ends the text.

  A `.` between two letters or digits («GB82.WEST.1234») is **not** a stop: it joins tokens like a space or a
  hyphen. One behaviour for the dot, and it is tested both ways.
- **Trigger:** a token that **begins** with two Latin letters followed by two digits («GB82», «EG38»,
  «GB82WEST1234…», «AB123»), at a token boundary.
- **In the trigger's clause, from the trigger to the clause's end:**
  1. the trigger is hidden;
  2. **every token that contains a digit is hidden**, whatever its length, grouping or the words between;
  3. **every token that contains a Latin letter** is hidden, to the clause's end: whatever its case or length
     («WEST», «WESTBANK», «west»), and whole when it mixes Latin with digits («BANK123»), with other Latin
     («accountXYZ»), or with Arabic letters («حسابXYZ»: the token is hidden whole, its Arabic part included). There is **no budget** (reviewer, #305 round 5): a long English text between the trigger
     and a later letter group would otherwise let that group through;
  4. A token made **only** of Arabic letters is never hidden by this rule. It is not part of an IBAN.
- The hidden tokens and the separators between them become one `[NUMBER]` per run.
- **The clause is sensitive** (§3.1 step 1): none of its numbers is read as an amount.
- **What is guaranteed, and what is not:**
  - **Guaranteed:** no digit and no Latin letter after a trigger, in its clause, reaches the provider.
  - **Not guaranteed:**
    - digits written **before** the trigger in the same clause. They are hidden only by today's rule (6+
      digits) and are never an amount;
    - an identifier that starts without the two-letters-two-digits trigger. It falls to 0b and step 1.
- **Over-reach, accepted and tested:**
  - a code that happens to begin with two letters and two digits («UK20», «PS45») hides the digits after it in
    its clause;
  - **every English word after a trigger, to the clause's end, is hidden.** An English sentence that mentions a
    code such as «UK20» loses the rest of its clause.
  - Both fail closed.


**0b — mixed chains.** A *mixed token* has at least one letter and at least one digit («ABC123», «X1», «4G»).
A *chain* is a **maximal** run of tokens, each a mixed token or a group of digits, joined by 1–3 characters
that are neither letters nor digits, on one line.
- **Grouping is by maximal run:** each chain is as long as it can be; overlapping or adjacent pieces are never
  split into separate chains. The run «X1-2345 678-Q9» is one chain.
- A chain that holds a mixed token **and** 6+ digits in all is hidden **whole** as `[NUMBER]`, and is never
  read as an amount.
- A mixed token with fewer than 6 digits in its chain stays as today. Hiding every «4G» or «COVID19» would hide
  ordinary words.
- **Order:** 0a runs first. Tokens 0a hid are not seen again by 0b.

| Input | Result | Rule |
|---|---|---|
| `GB82 WEST 1234 5698 7654 32` | `[NUMBER]` | 0a |
| `EG38 0019 0005 0000 0000 2631 8000 2` | `[NUMBER]` | 0a |
| `GB82  WEST 1234` (two spaces) | `[NUMBER]` | 0a: any separator |
| `GB82 - WEST 1234` | `[NUMBER]` | 0a: any separator |
| `GB82.WEST.1234` | `[NUMBER]` | 0a: a dot between tokens joins, it does not stop |
| `GB82 WESTBANK 1234` | `[NUMBER]` | 0a: a letter token of any length |
| `GB82 west 1234` | `[NUMBER]` | 0a: any case |
| `GB82 WEST 12` (groups too short) | `[NUMBER]` | 0a: no length or group check |
| `GB82 WEST 1234 5698 7654 3212 3456 789` (too long) | `[NUMBER]` | 0a: every digit token in the clause |
| `EG38` | `[NUMBER]` | 0a: the trigger alone |
| `EG38 0019` | `[NUMBER]` | 0a |
| `AB123456` | `[NUMBER]` | 0a (begins «AB12») |
| `AB123-456 789-XY12` | `[NUMBER]` | 0a: every token after «AB123» holds a digit |
| `GB82 WEST 1234. Salary 250000 EGP` | `[NUMBER]. Salary [AMOUNT 250K–500K EGP]` (switch on) · `[NUMBER]. Salary [NUMBER] EGP` (off) | «. » ends the first clause; the second is a new clause with no trigger, so its amount is read on its own |
| `GB82 WEST 1234 salary 250000 EGP` | `[NUMBER]` | one clause: every Latin token and every digit token after the trigger is hidden; no range |
| `GB82 this is the code of my old bank branch in the city centre and the rest is WEST 1234` | `[NUMBER]` | a long English text between the trigger and «WEST 1234»: every Latin and digit token to the clause's end is hidden, so no part of the identifier reaches the provider |
| `GB82 فرع البنك WEST 1234` | `[NUMBER] فرع البنك [NUMBER]` | Arabic words stay; every Latin and digit token around them is hidden |
| `GB82 فرع BANK123 WEST 1234` | `[NUMBER] فرع [NUMBER]` | «BANK123» mixes Latin and digits: hidden whole |
| `GB82 فرع البنك accountXYZ 1234` | `[NUMBER] فرع البنك [NUMBER]` | «accountXYZ» is Latin: hidden whole |
| `GB82 فرع حسابXYZ 1234` | `[NUMBER] فرع [NUMBER]` | a token mixing Arabic and Latin is hidden whole |
| `حولت 500000 جنيه على GB82 WEST 1234` | `حولت [NUMBER] جنيه على [NUMBER]` | the 500000 is before the trigger: hidden by today's rule (6 digits), and the clause is sensitive, so no range |
| `ABC123-456789` | `[NUMBER]` | 0b: one chain, 9 digits |
| `X1-2345 678-Q9` | `[NUMBER]` | 0b: one maximal chain, 9 digits |
| `4G 250000 جنيه` | `[NUMBER] جنيه` | 0b: a chain, so never an amount |
| `COVID19` | `COVID19` | no trigger (5 letters); a mixed token with 2 digits, no chain |

- **This step is not behind A3's switch.** Today the letter parts of an IBAN («GB82 WEST», «EG38») pass
  through, malformed or not. Hiding a possible identifier whole tightens today's rule; it does not loosen it. It ships with the
  implementation PR whether or not the switch is ever turned on.

For each number span that is left (#573: digit groups joined by 1–3 non-letter, non-digit characters, a
bracketed prefix and a leading «+»), with 6+ digits in all:

1. **Sensitive patterns.** The span stays `[NUMBER]` / `[PHONE]` (today's labels) when any of these holds:
   - it starts with `0`, `+` or `00`, or has a bracketed prefix;
   - it has more than 12 digits;
   - it groups as a card does (four groups of four, or 13–19 digits in all);
   - step 0 touched it;
   - a sensitive marker is in the same clause (a clause as 0a defines it: the same stops, and a `.` is a stop
     only when followed by whitespace or the end; **one definition for the whole document**). The closed list: «رقم», «حساب», «كارت», «بطاقة», «فيزا», «ماستر», «موبايل», «تليفون», «هاتف»,
     «واتس», «IBAN», «account», «card», «phone», «number», «ID».
2. **Only then, amounts.** A span not caught by step 1 becomes a range (§3.3) only when all of these hold:
   - it parses to **one** integer under **one** reading: plain digits, or groups of exactly three after the
     first, joined by one separator kind used throughout;
   - a currency marker from §3.2 is **directly** before or after it, with only whitespace between;
   - its value is at least 100,000 and below 10¹².
3. **Otherwise `[NUMBER]`**, the rule today.

### 3.2 Financial context: currency markers, strong and weak

A span is in a financial context only if a **currency marker** is directly before or after it, as a whole
token, with only whitespace between them. Markers come in two kinds (reviewer, #305: some of them mean other
things too).

| Currency | **Strong** markers: enough alone | **Weak** markers: need a money word too |
|---|---|---|
| EGP | جنيه · جنيهات · جنية · ج.م · EGP | ج · LE · L.E. |
| SAR | ريال · SAR | ر.س |
| AED | درهم · AED | د.إ |
| USD | دولار · $ · USD | — |
| EUR | يورو · € · EUR | — |
| PI (π) | π | Pi · باي |

- **A weak marker counts only with a money word** in the same clause (§3.1 step 1's clause).
  - The closed list of money words: «سعر», «تمن», «ثمن», «مبلغ», «فلوس», «مرتب», «راتب», «دخل», «قرض», «دين»,
    «مدخرات», «ميزانية», «أدفع», «دفعت», «اشتري», «أبيع», «price», «cost», «pay», «paid», «salary», «income»,
    «loan», «debt», «savings», «budget».
  - The reason: «ج» is also an abbreviation, «LE» is also an English article, and «Pi» and «باي» name an app and
    a goodbye.
- **A sensitive word in the clause overrides everything** (§3.1 step 1). «حولت 250000 جنيه على حساب رقم …»
  stays `[NUMBER]` for every number in that clause, the amount included.
- A marker not in the table is no marker, so the result is `[NUMBER]`. A money word with no marker is no
  marker either. The rule is meant to under-reach.
- The table and the money-word list grow only by amending this section.

### 3.3 The range: deterministic, coarse, never the figure

- **Bands**, 1 – 2.5 – 5 per decade, from 100,000 to 10¹²:
  - 100K–250K · 250K–500K · 500K–1M · 1M–2.5M · 2.5M–5M · 5M–10M · 10M–25M · … · 500B–1T.
  - A value on a boundary goes to the higher band.
- **The placeholder:** `[AMOUNT <low>–<high> <CODE>]`, for example `[AMOUNT 1M–2.5M EGP]`.
  - Written in Latin letters and digits whatever the message's language, so it cannot be read back into the
    original digits.
  - `<CODE>` is the currency's code from §3.2, in Latin capitals: `EGP`, `SAR`, `AED`, `USD`, `EUR`, and **`PI`**
    for π. One fixed form each: never `π`, `Pi` or `pi` in the placeholder.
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
- **Whole identifiers and ambiguous markers, explicitly** (reviewer, #305). Each case is in the no-leak
  coverage above, at every call site:
  - IBANs (EG, GB, SA, AE, Latin and spaced) beside a currency word: hidden whole, letters included, with no
    range;
  - **malformed IBANs, each hidden whole:** two spaces, a space and a hyphen, « - », a dot between tokens,
    a letter group longer than four, lower case, groups too short, groups too long, the trigger alone.
    **Every row of §3.1's table is a test.** There is no test that pins a leak;
  - **the dot, both ways:** «GB82.WEST.1234» is one candidate, and «… 1234. Salary 250000 EGP» ends the clause
    at «. », so the second clause's amount is read on its own;
  - **no budget:** a long English text between the trigger and a later letter group («… and the rest is WEST
    1234»): the provider receives no Latin letter and no digit after the trigger in that clause, asserted on the
    request body, not only on `minimise`'s output;
  - **Arabic between the parts:** «GB82 فرع البنك WEST 1234», «GB82 فرع BANK123 WEST 1234», «GB82 فرع البنك
    accountXYZ 1234» and «GB82 فرع حسابXYZ 1234». Asserted on the request body: no Latin letter and no digit
    after the trigger reaches the provider, and the Arabic-only words are still there;
  - a clause holding an identifier: no number in it becomes a range;
  - a mixed letters-and-digits token joined to a number: `[NUMBER]`;
  - chain grouping: overlapping and adjacent pieces form one maximal chain («X1-2345 678-Q9»);
  - each weak marker without a money word: `[NUMBER]`, for example «500000 ج», «Pi 123456», «باي 250000»;
  - each weak marker with a money word: a range;
  - a strong marker in a clause with a sensitive word: `[NUMBER]`.
- **The raw text, before every path, not only the final output.** No path that builds model content may
  receive the raw text:
  - the request body;
  - the history, memory, summary and proposal builders;
  - the awareness reader;
  - the logs, errors and retries above.
  A test feeds each path a fixture and asserts the raw digits and the raw IBAN appear in none of the provider
  request, the log lines, or a thrown error's message.
- **Mutations:** removing step 0, step 1, the closed lists, the weak-marker rule, or the fail-closed branch
  each fails at least one test.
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

And where the data is processed, from §2: the provider may **process** a request in any region (global
routing). The page should state that, whatever A3 becomes. **Where it is stored is not stated** until an
Anthropic source says it (§6).

And beside the provider's retention:
- «up to 30 days, longer when needed to enforce the provider's usage policy or the law»;
- each period exactly as the provider's page states it on the day the wording ships, with its date.

## 6. Open — before the implementation is approved

1. ~~**The Anthropic organisation's data-use settings**, read on the account.~~ **Done 8 Dec** (§2): retention
   30 days, feedback off, global routing, US workspace.
1a. **Any permission to use the data other than feedback** («or otherwise choose to allow us»):
   **Unknown / Not verified** (8 Dec). Nothing available shows such a permission, and nothing shows its absence.
   Feedback Off is not taken to close every training exception. To verify: the organisation's settings,
   agreements and programs. Owner.
2. **The longer periods inside the exceptions** (2 years and 7 years), confirmed with the source link, or
   dropped from §5.2.
2a. **Where Life's API inputs and outputs are stored**, from an Anthropic source that says it. Until then the
   page says only where they are processed.
3. **The privacy page correction (§5.1)**, its own PR.
4. **This amendment, reviewed.** Then the implementation PR with §4's tests. Then, separately, the switch.
5. **An Arabic letter glued to a number, in 0b** (reviewer, tec-core-backend #578, 8 Dec). Open before A3.
   - **What step 0 does.** §3.1 defines a mixed token as one with at least one letter, of any script, and at
     least one digit, and tec-core-backend #578 implements that wording as written.
     - So «ب450000» is a mixed token, and it is hidden whole as `[NUMBER]`, the «ب» with it. That is the
       preposition «ب» written against an amount, as in «اشتريتها ب450000 جنيه».
     - This is the current behaviour of step 0, and it stays in step 0: it hides more, never less.
   - **What it means for A3.** A token hidden by 0b is never read as an amount (§3.1). So, under the wording as
     it stands, an amount written with a glued Arabic letter can never become a range.
   - **The open question, not decided here.** Should A3 treat an Arabic letter joined to the front of a number as
     part of an amount expression, so that the number can still become a range? Or should such a token keep
     counting as mixed, and stay `[NUMBER]`?
   - Whatever is decided is an amendment to §3.1 (0b) and to §4's tests, reviewed before A3's implementation PR.
     Until then, step 0 keeps the wording as written.

## 7. Not changed

No code, no switch, no variable, and nothing in production. `minimise` behaves as #573 left it.
