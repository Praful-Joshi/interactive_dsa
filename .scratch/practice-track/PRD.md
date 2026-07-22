# Practice Track: Adaptive Random LeetCode Drilling

Status: ready-for-agent

## Problem Statement

The user is running a self-paced, one-month DSA/interview-prep course (the Teach track: curated HTML lessons in `lessons/`). That track is deliberately structured and sequential. What's missing is unstructured, high-volume practice against real interview problems: getting served a genuinely random, unlabeled problem, attempting it solo under time pressure, and building a durable record of where they actually struggle — broken down by technique, not just a vague sense of "I'm bad at DP." Without that record, problem selection is either purely random (wastes time re-covering strengths, doesn't reinforce weak spots) or manually curated (defeats the point of "totally random" practice and doesn't scale to a large problem pool).

## Solution

A new, independent **Practice** track (parallel to Teach, sharing only its Pattern taxonomy) that:

- Draws from a large, deduplicated pool of real interview problems sourced from the `liquidslr/leetcode-company-wise-problems` GitHub repo (472 companies' problem lists), each problem resolved to exactly one primary Pattern.
- Serves one problem at a time — title and link only, no hints — via plain random selection for the first 5 attempts, then adaptive mastery-weighted selection afterward that leans toward weak/untested Patterns without ever repeating a Pattern back-to-back.
- Never repeats an exact problem until the whole pool is exhausted, except for a deliberate spaced-review mechanism that re-serves problems the user previously struggled on.
- Captures a structured log after every attempt (outcome, struggle type, confidence, time, notes).
- Renders that log as a single self-contained, regenerable HTML dashboard — both a sortable/filterable "spreadsheet" grouped by Pattern and an insights view — opened by double-click, no server required.

## User Stories

1. As a learner drilling for interviews, I want to be served a completely random, unlabeled problem from a large real-world pool, so that I can practice pattern recognition the way I would in an actual unscoped interview.
2. As a learner, I want the served problem to include only its title and a working coding-platform link, so that no technique, difficulty, or company hint leaks before I attempt it.
3. As a learner, I want difficulty and company tags hidden until after I log my attempt, so that I'm not subconsciously primed by knowing it's "Hard" or tagged to a specific company.
4. As a learner, I want the problem pool deduplicated across all 472 companies in the source repo, so that the same problem tagged under multiple companies doesn't distort selection frequency.
5. As a learner, I want every problem assigned exactly one primary Pattern via a priority-ranked mapping of its LeetCode topics, so that generic tags like "Array" or "String" don't drown out the specific technique that actually matters for that problem.
6. As a learner, I want my first five attempts selected via plain random-with-pattern-cooldown, so that the system has real performance data before it starts making adaptive choices.
7. As a learner, I want each Pattern to accumulate a rolling mastery score from my recent attempt outcomes, so that patterns I'm weak in get surfaced more often starting from my sixth attempt onward.
8. As a learner, I want the same Pattern to never be served twice in a row (or within a short cooldown window) even if it's my weakest, so that practice still feels varied rather than repetitive drilling of one thing.
9. As a learner, I want an exact problem to never repeat until the entire pool has been exhausted, so that I get maximum breadth of exposure before anything repeats "by accident."
10. As a learner, I want problems I previously marked Partial or Couldn't solve flagged into a review queue and deliberately re-served after a multi-week cooldown, so that I get genuine spaced repetition on my real weak spots, not just the abstract pattern.
11. As a learner, I want the problem link to always be the direct LeetCode link from the source dataset, so that I can start coding immediately without an extra lookup step.
12. As a learner, if I hit a Premium paywall on a served problem, I want to flag it so an alternative link or replacement problem is found for that specific case, so that I don't need proactive premium-detection machinery slowing down every pick.
13. As a learner, after finishing my 45-minute attempt, I want to report the outcome as one of Solved cleanly / Solved with bugs / Partial / Couldn't solve, so that my performance directly feeds the mastery scoring formula.
14. As a learner, I want to categorize where I struggled (didn't recognize the approach, recognized it but couldn't implement fluently, syntax slip, missed edge case, misjudged complexity budget), so that I can separate "I don't know the pattern" from "I know the pattern but fumble the code," consistent with how the Teach track already frames that distinction.
15. As a learner, I want to add free-text notes about my attempt, so that nuance that doesn't fit the fixed categories still gets captured.
16. As a learner, I want to self-rate my confidence (1-5) on each attempt, so that I have my own subjective signal alongside the objective outcome/struggle data.
17. As a learner, I want time spent on the attempt recorded against the 45-minute budget, so that I can see whether I'm consistently running over or under.
18. As a learner, I want all of this logged into a single running record, so that nothing has to be manually reconciled across multiple files.
19. As a learner, I want a locally-hosted personal dashboard that groups all logged attempts by Pattern, so that I can see at a glance which techniques I've drilled the most/least and how I'm doing in each.
20. As a learner, I want that same dashboard to behave like a sortable/filterable spreadsheet (by date, pattern, outcome, difficulty), so that I can slice my history the way I would in a real spreadsheet tool.
21. As a learner, I want the dashboard to also show insight views (mastery score trend per pattern, time-spent trend, struggle-type breakdown), so that the raw log turns into actionable understanding, not just a table.
22. As a learner, I want the dashboard to be a single self-contained HTML file I can open by double-clicking, so that I never need to start a local server or install anything extra to check my progress.
23. As a learner, I want the dashboard regenerated (with the newly logged attempt embedded) immediately after I log each attempt, so that it's always current when I open it.
24. As a learner, I want the Practice track to run independently of the Teach track's lesson sequence, so that neither one blocks or dictates the pace of the other.
25. As a learner, I want Practice to reuse the exact same Pattern taxonomy already defined in the Teach track's complexity cheatsheet/roadmap, so that insights from both tracks speak the same language and I'm not mentally juggling two different category systems.

## Implementation Decisions

- **Data source**: `liquidslr/leetcode-company-wise-problems` GitHub repo — a static snapshot (last updated ~June 2025, not live-synced). Ingest the "All.csv" file from all 472 company directories. Refreshing the snapshot later is a manual, occasional action, separate from the ongoing feature loop.
- **Pool construction** (`buildPool` seam): parse each CSV row (Difficulty, Title, Frequency, Acceptance Rate, Link, Topics); dedupe across companies by the problem slug parsed from its Link; resolve each problem's Topics to exactly one primary Pattern via a hand-authored priority-ranked Topic→Pattern table (specific technique tags like "Union Find" or "Monotonic Stack" outrank generic ones like "Array" or "String" — first match in priority order wins); retain all raw Topics as secondary tags, not just the primary Pattern. Output is a persisted Pool of enriched problem records, built once and rebuilt only on manual snapshot refresh.
- **Selection algorithm** (`selectNextProblem` seam):
  - Attempts 1-5 (bootstrap phase): uniform random over the Pool, excluding the primary Pattern(s) of the last 2 picks.
  - Attempt 6+ (adaptive phase): each Pattern carries a rolling Mastery score in [0,1] derived from recent Attempt outcomes (Solved cleanly=1.0 / Solved with bugs=0.7 / Partial=0.4 / Couldn't solve=0.0; a Pattern with no Attempts yet defaults to 0). Selection weight per Pattern = `(1 - mastery)` blended with a short recency-cooldown factor, so no Pattern — however weak — repeats back-to-back.
  - Exact-problem repeats are disallowed until the full Pool is exhausted, except via the Review queue.
  - Review queue: any problem whose latest Attempt outcome is Partial or Couldn't solve becomes eligible for deliberate re-serving after a ~2-3 week cooldown, as a distinct draw independent of the normal Pool-exhaustion draw.
  - The function takes an explicit random seed as input, so tests can be deterministic; production calls supply a real random seed.
- **Presentation**: only the problem's title and direct LeetCode link are shown pre-attempt. Difficulty, companies, and topic/pattern tags are withheld until after the Attempt is logged, then revealed alongside the outcome recap.
- **Link/fallback handling**: always use the dataset's direct leetcode.com link; no proactive Premium-lock detection per problem. If the user reports a paywall, resolve an alternative (a NeetCode mirror, or a swapped replacement problem) reactively, for that specific case only.
- **Attempt logging schema**: date; problem (title, link, primary Pattern, secondary topic tags); difficulty (revealed post-attempt); time spent; outcome (Solved cleanly / Solved with bugs / Partial / Couldn't solve); struggle type (Didn't recognize the approach / Recognized approach but couldn't implement fluently / Syntax slip / Edge case missed / Misjudged complexity budget); free-text notes; confidence (1-5); an auto-set revisit flag (true when outcome is Partial or Couldn't solve) that feeds the Review queue.
- **Dashboard**: one self-contained HTML file, styled consistently with the Teach track's existing design system, serving as both a sortable/filterable table grouped by Pattern and an insights view (mastery trend per Pattern, time-vs-budget trend, struggle-type breakdown). Its data is embedded inline at generation time (not fetched at load time), so the file opens directly with no local server or CORS workaround. The Attempt log itself lives in a plain structured data file that is the actual source of truth; the HTML is regenerated (data re-embedded) each time a new Attempt is logged.
- **Cross-context boundary**: Practice is independent of Teach — it reuses Teach's Pattern taxonomy (owned by Teach's reference docs) but does not read or write Teach's lesson or learning-record files, and vice versa.
- **Language/tooling**: Python throughout, consistent with the workspace's established language preference for all DSA work.

## Testing Decisions

- Good tests here exercise external behavior only — assert on the returned Pool entries or the selected Problem, never on intermediate/internal data structures.
- `buildPool(rawCsvRows) -> PoolEntry[]`: unit-tested against small fixture CSV-row sets, not live GitHub calls. Cases to cover: duplicate problems across companies collapse to a single entry; a problem with multiple topics resolves to exactly one primary Pattern per the priority table; all of a problem's raw topics are retained as secondary tags.
- `selectNextProblem(pool, attemptLog, rngSeed) -> Problem`: unit-tested against fixture attempt-log histories with a fixed rng seed for determinism. Cases to cover: attempts 1-5 stay in bootstrap mode with no mastery weighting applied; the pattern-cooldown excludes the last 2 patterns' problems from the candidate set; over repeated draws, a Pattern with a low mastery score is sampled more often than a high-mastery one; an exact problem never repeats before the pool is exhausted; a Partial/Couldn't-solve problem only becomes eligible for the Review queue after its cooldown elapses, never before.
- No existing automated test suite or prior art in this repo — it's been static HTML/markdown until now. This feature introduces the first tests; use `pytest`, matching the workspace's Python-only convention.
- Dashboard HTML generation is explicitly **not** covered by automated tests — it's low-complexity templating over already-validated data; verify by opening the generated file in a browser and checking it visually.

## Out of Scope

- Difficulty-based gating or alignment with the Teach track's weekly roadmap — selection stays fully random/adaptive across all difficulties and all Patterns from day one, independent of curriculum sequencing.
- Proactive LeetCode-Premium/paywall detection for every problem.
- A real spreadsheet application file (.xlsx/Google Sheets) — the HTML dashboard is the sole "spreadsheet" surface.
- A live, hosted, or multi-device-synced experience — this is a single local HTML file, regenerated locally.
- Machine-learning-based selection — the mastery-weighting formula is a simple, transparent, hand-specified function, not a trained model.
- Community engagement features (r/leetcode, Codeforces, etc.) — unrelated to this feature.
- Any change to the existing Teach track's lessons, learning-records, or roadmap sequencing.

## Further Notes

- The priority-ranked Topic→Pattern mapping table is itself a meaningful design artifact worth a quick read-through once drafted, since it directly determines how "primary pattern" gets assigned per problem (see the Practice context's ADR on this).
- The first five attempts double as a rough diagnostic phase; no separate diagnostic mechanism is needed beyond the bootstrap-random behavior already specified.
- Relevant existing domain docs: the Practice context's `CONTEXT.md` and `docs/adr/` (priority-ranked pattern resolution, adaptive mastery-weighted selection, single-HTML-dashboard decisions) and the root `CONTEXT-MAP.md`/`docs/adr/` (Practice-parallel-to-Teach decision). Use their vocabulary (Pattern, Topic, Pool, Attempt, Mastery score, Review queue) throughout implementation — don't drift to synonyms.

## Comments
