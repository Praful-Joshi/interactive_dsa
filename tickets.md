# Tickets: Practice Track (Adaptive Random LeetCode Drilling)

Builds the Practice track described in `.scratch/practice-track/PRD.md`: a deduplicated, Pattern-tagged problem pool, an adaptive picker with spaced review, unlabeled question presentation with post-attempt logging, and a self-contained HTML dashboard.

Work the **frontier**: any ticket whose blockers are all done. Tickets 4, 5, and 6 all unblock at the same point (after 2) and can be built in parallel.

## Build the deduplicated, Pattern-tagged problem pool

**What to build:** Ingest all 472 companies' `All.csv` files from `liquidslr/leetcode-company-wise-problems`, collapse duplicate problems (the same problem appears under many companies) into single Pool entries, and resolve each entry to exactly one primary Pattern via a priority-ranked Topic→Pattern table, keeping the rest of its raw topics as secondary tags. This is the data substrate every other ticket depends on.

**Blocked by:** None — can start immediately

- [ ] Ingests the "All.csv" file from all 472 company directories
- [ ] Problems appearing under multiple companies collapse into a single Pool entry, deduped by the problem slug parsed from its Link
- [ ] Every Pool entry has exactly one primary Pattern, resolved via a priority-ranked Topic→Pattern table where specific technique topics (e.g. Union Find, Monotonic Stack) outrank generic ones (e.g. Array, String)
- [ ] Every Pool entry retains all of its raw LeetCode topics as secondary tags
- [ ] `buildPool(rawCsvRows) -> PoolEntry[]` is unit-tested against fixture rows covering dedup and pattern-resolution, with no live network calls in tests

## Serve unlabeled bootstrap-phase questions and log attempts

**What to build:** The thin end-to-end walking skeleton. Requesting a question returns an unlabeled pick from the Pool (bootstrap-phase selection: random + pattern-cooldown-of-2, for the first 5 attempts); the user attempts it and logs the outcome against the full attempt schema; difficulty/pattern/topics are revealed only after logging.

**Blocked by:** Build the deduplicated, Pattern-tagged problem pool

- [ ] Requesting a question returns only its title and direct LeetCode link — no difficulty, company, pattern, or topic shown
- [ ] Selection for the first 5 attempts is uniform random over the Pool, excluding the primary Pattern(s) of the last 2 picks
- [ ] After logging an attempt, difficulty, primary Pattern, and secondary topics are revealed
- [ ] An attempt can be logged with: date, outcome (Solved cleanly / Solved with bugs / Partial / Couldn't solve), struggle type, time spent, confidence (1-5), free-text notes
- [ ] A logged Partial or Couldn't-solve outcome sets a revisit flag on that problem
- [ ] The attempt log persists to a structured data file that is the source of truth
- [ ] `selectNextProblem()` is unit-tested for the bootstrap phase with a fixed rng seed, confirming the pattern-cooldown-of-2 is respected

## Render the attempt log as a sortable dashboard table

**What to build:** A single self-contained HTML dashboard, generated from the attempt log, showing a sortable/filterable table of attempts grouped by Pattern. Opens by double-click with no server, since data is embedded inline rather than fetched.

**Blocked by:** Serve unlabeled bootstrap-phase questions and log attempts

- [ ] A single self-contained HTML file is generated from the attempt log, with data embedded inline (no fetch, no server needed)
- [ ] The file opens directly in a browser by double-click and shows all logged attempts grouped by Pattern
- [ ] The table is sortable/filterable by date, pattern, outcome, and difficulty
- [ ] Visual styling matches the existing Teach-track design system
- [ ] The HTML file is regenerated (data re-embedded) each time a new attempt is logged

## Add adaptive mastery-weighted selection

**What to build:** From attempt 6 onward, replace pure bootstrap-random selection with mastery-weighted selection — each Pattern's rolling mastery score (derived from its recent attempt outcomes) biases which Pattern gets picked next, blended with the recency cooldown so no Pattern repeats back-to-back.

**Blocked by:** Serve unlabeled bootstrap-phase questions and log attempts

- [ ] From attempt 6 onward, each Pattern has a rolling mastery score in [0,1] computed from its recent attempt outcomes (Solved cleanly=1.0 / Solved with bugs=0.7 / Partial=0.4 / Couldn't solve=0.0; untested Pattern=0)
- [ ] Selection weight per Pattern = `(1 - mastery)` blended with a short recency-cooldown factor
- [ ] No Pattern is served twice in a row even if it is the lowest-mastery Pattern
- [ ] `selectNextProblem()` tests with fixture attempt histories and a fixed rng seed show a low-mastery Pattern drawn more often than a high-mastery one over repeated draws
- [ ] Attempts 1-5 remain unaffected (still bootstrap-random)

## Add spaced review-queue re-serving

**What to build:** Problems marked Partial or Couldn't-solve become eligible for deliberate re-serving after a cooldown period, as a distinct draw from the normal never-repeat-until-pool-exhausted rule.

**Blocked by:** Serve unlabeled bootstrap-phase questions and log attempts

- [ ] A problem whose latest attempt outcome is Partial or Couldn't solve is flagged into a Review queue
- [ ] A Review-queue problem is not eligible for re-serving until a ~2-3 week cooldown has elapsed since that attempt
- [ ] Once eligible, a Review-queue problem can be deliberately re-served as a distinct draw, independent of the normal pool-exhaustion draw
- [ ] Exact problems outside the Review queue still never repeat until the full Pool is exhausted
- [ ] Tests cover both the not-yet-eligible (before cooldown) and eligible (after cooldown) states using fixture attempt timestamps

## Add reactive premium-link fallback

**What to build:** A way to flag a served problem as LeetCode-Premium-locked and get an alternative for that specific instance, with no proactive per-problem premium detection anywhere in the pipeline.

**Blocked by:** Serve unlabeled bootstrap-phase questions and log attempts

- [ ] The user can flag a served problem as Premium-paywalled
- [ ] Flagging produces an alternative link (e.g. a NeetCode mirror) or a swapped replacement problem for that specific instance
- [ ] No proactive premium-detection runs against every served problem

## Add dashboard insight charts

**What to build:** Layer insight views onto the existing dashboard table — mastery trend per Pattern, time-spent-vs-budget trend, and struggle-type breakdown — using the mastery scoring introduced for adaptive selection.

**Blocked by:** Render the attempt log as a sortable dashboard table, Add adaptive mastery-weighted selection

- [ ] The dashboard gains a mastery-trend-per-Pattern view
- [ ] The dashboard gains a time-spent-vs-45-minute-budget trend view
- [ ] The dashboard gains a struggle-type breakdown view
- [ ] These views regenerate alongside the table on each log update
