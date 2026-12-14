# Life planning with Operations Research — a study, deferred (3 Dec 2026)

> Truth State: **[Future Vision]** — nothing here is built, designed for build, or scheduled · Governance State:
> **[Draft]** — **deferred by the owner on 3 Dec 2026**; not approved for design, code, a new service or a schema
> change · Verification: **[Assumed]** for the study's proposals; the facts in §3 about today's Life were checked in
> the code and in production on 3 Dec (`session-69.md` §37).

This file keeps a study that was proposed to the owner, so it is not lost and is not started by mistake. It records:
- the proposal (§1);
- why it was deferred (§2–§3);
- what would have to be true before anyone returns to it (§4).

## 1. The proposal, in short

The proposal is a **Life Planning Optimization Engine**: turn a person's goals into a weekly plan, and replan when
things change.
- **Split of work:**
  - an AI layer understands the request and explains the plan;
  - an OR layer computes the schedule with Google OR-Tools **CP-SAT**, as a separate **Python service** on Railway's
    private network, behind the Life API;
  - the person previews the plan and accepts it — **nothing is executed automatically**.
- **MVP:**
  - goal-to-plan;
  - a 7-day weekly plan;
  - dynamic replanning.
- **Model inputs:** tasks with duration, priority (1–5), deadline, earliest start and dependencies; fixed events;
  availability; a daily maximum.
- **Constraints:**
  - hard constraints are checked first — no overlap, within availability, deadlines, dependencies, fixed events,
    daily limits;
  - soft constraints are then optimized through `min Z = w₁L + w₂P + w₃F + w₄B + w₅C` — lateness, priority,
    fragmentation, balance, churn.
- **Output:**
  - the solver's status, keeping `OPTIMAL` / `FEASIBLE` / `INFEASIBLE` / `UNKNOWN` distinct;
  - tasks left unscheduled, with the reasons;
  - the changes from the previous plan.
- **Proposed tables** (names only, none exist): `life_planning_profiles`, `life_planning_constraints`, `life_tasks`,
  `life_task_dependencies`, `life_plan_runs`, `life_plan_items`, `life_plan_feedback`. Plans are versioned:
  `DRAFT → PROPOSED → ACCEPTED → SUPERSEDED / CANCELLED`.
- **API:** under `/life/planning/*` (preview, accept, replan, explanation), reached only through the Life service.
- **Privacy:** no conversation text reaches the solver, and no training on planning inputs.
- **Baseline:** every result is measured against a **rule-based planner**.
- **Phases:** 0 audit → 1 specification → 2 prototype → 3 backend in shadow mode → 4 limited release. Each phase
  has its own gate.

## 2. What is right in it — kept for when it returns

- The division of labour: language understanding and explanation stay with the AI; the decision is computed; the
  AI may not move a fixed time while it explains a plan.
- A plan is a proposal the person accepts, and accepted versions are kept, never overwritten.
- Hard constraints come before optimization. A plan that breaks one is never shown. Unscheduled tasks are said,
  not hidden.
- The solver's statuses are kept distinct, and `FEASIBLE` is never presented as optimal.
- Only structured data reaches the solver. Ownership is checked on the server. Deletion covers every planning table.
- The comparison against a rule-based baseline: without it, no claim that OR helps.

## 3. Why it was deferred

1. **There is no demonstrated need yet.**
   - The owner's admin readings in production on 3 Dec read «real use: not yet met», and most counts read «fewer
     than 5» (`session-69.md` §37).
   - The goal-measurement gate W10 itself may not close for lack of real π use (runbook §13.5).
   - An engine that optimizes the plans of people who are not there yet solves a problem that has not been shown.
2. **The data the model needs does not exist.**
   - Life has no task entity with a duration, a deadline or dependencies. It has no availability and no calendar.
   - A goal's steps are lines in its description (`- [ ] step`).
   - Every input the model lists would have to be typed by the person on a phone, in Pi Browser. The study itself
     names data quality as the hardest part — so the engine is the last missing piece, not the first.
3. **Phase 0 rules.**
   - tec-core-backend: «Do NOT add new services during Phase 0». Tec-App: «Do NOT add … major features during
     Phase 0».
   - A Python service is a second language in a TypeScript fleet. It would bring a new deploy path, a healthcheck,
     backups for new tables, a new consent category, and changes to the purge path.
4. **It competes with unfinished work.**
   - Goal measurement is at B-1. W10, then B-2, then `LIFE_MEASURES_ENABLED` are still ahead (runbook §13).
   - A `life_tasks` model added now would be a second model of a goal beside `measurement_type` and the measurement
     log, before the first is settled.
5. **It may not fit Life's character — a product decision for the owner.**
   - Life avoids false precision: skills are a ladder, not a score; the trajectory refuses to project from too
     little data; Today offers one step, not a timetable.
   - Weights `w₁…w₅`, priorities from 1 to 5 and 15-minute slots belong to a productivity scheduler.
   - Whether Life becomes one is the owner's call, not an engineering default.
6. **CP-SAT is more than the first problem needs.**
   - Seven days and a handful of tasks can be scheduled greedily: order by deadline and dependency, then fill the
     free time.
   - That planner can be written in TypeScript inside `tec-life-service`, with no new service — and it is the
     baseline the study asks for anyway.

## 4. Conditions for returning to it

Each is its own decision, in this order:

1. **Goal measurement settled:** W10 closed with real use, B-2 done, and `LIFE_MEASURES_ENABLED` decided either way.
2. **A shown need:**
   - real use met in the readings;
   - evidence that people want a weekly plan — asked, not assumed.
3. **Phase 0 audit (read-only):** a gap analysis of Tec-Life and `tec-life-service` covering goals, steps, consent,
   deletion, what can be reused, and what is missing. No code before it is reviewed.
4. **Smallest step first:**
   - steps become a structured entity inside the existing service, with an optional date and estimate;
   - a rule-based planner in TypeScript;
   - measured.
5. **CP-SAT or a Python service** only if that measurement shows the simple planner falls short, and only through
   an ADR (C-64) that addresses §3.3.

Until then, nothing in §1 is built, and no table, consent category, route or service is added for it.
