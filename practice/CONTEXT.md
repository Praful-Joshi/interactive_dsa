# Practice

Adaptive, random real-problem drilling against a large external problem pool (sourced from the `liquidslr/leetcode-company-wise-problems` GitHub repo), parallel to and independent of the Teach lesson curriculum. See `../CONTEXT-MAP.md` for how this relates to Teach.

## Language

**Topic**:
A raw tag LeetCode itself puts on a problem (e.g. "Array", "Union Find", "Monotonic Stack"). A problem typically has several. Exactly one Topic (by priority order, see `docs/adr/0001-priority-ranked-primary-pattern.md`) resolves to the problem's primary Pattern (defined in the Teach context); the rest are kept as secondary tags for filtering, not for selection logic.
_Avoid_: Pattern (a Topic is raw/LeetCode-native; Pattern is Teach's canonical bucket — see `../CONTEXT.md`).

**Pool**:
The full, deduplicated set of problems sourced from all 472 company CSVs in the `liquidslr/leetcode-company-wise-problems` repo, each enriched with a resolved primary Pattern. This is the universe the Practice track draws from.

**Attempt**:
One logged, self-timed (~45 min) solve session against a single problem from the Pool. Recorded with outcome, struggle type, confidence, time spent, and free-text notes.

**Mastery score**:
A rolling 0-1 score per Pattern, computed from the outcomes of a user's recent Attempts of that Pattern (Solved cleanly=1.0, Solved with bugs=0.7, Partial=0.4, Couldn't solve=0.0; a Pattern with no Attempts yet defaults to 0). Drives adaptive selection weighting from Attempt 6 onward (see `docs/adr/0002-adaptive-mastery-weighted-selection.md`).
_Avoid_: Confidence (Confidence is the user's own self-rating per Attempt; Mastery score is the system's derived, cross-Attempt metric per Pattern).

**Review queue**:
Problems whose most recent Attempt outcome was Partial or Couldn't solve, eligible for deliberate re-serving after a cooldown period. Distinct from the normal Pool draw, which never repeats an exact problem until the Pool is exhausted.
