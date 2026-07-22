# Lesson 1 diagnostic: correct technique instincts, precision is the gap

On the three "try it yourself" problems in [[0001-constraint-decoder]], the user's technique-family instincts were good-to-correct on all three (named heaps as a candidate for the streaming-median problem; correctly narrowed to the Union-Find vs. DFS/BFS pair for the guild-alliance problem; recognized the texture-atlas problem as knapsack-shaped/DP). This confirms [[0001-baseline-self-assessment]]'s hypothesis that the self-reported "not comfortable with any new problem" is likely anxiety/lack-of-practice-driven rather than a true absence of pattern knowledge.

One concrete, narrower gap surfaced:

- **When shape signals a family with multiple variants, doesn't yet cross-reference size to pick the variant** — on the texture-atlas problem, correctly identified "DP/knapsack-shaped" from the shape but defaulted to a generic O(n²) polynomial-DP complexity instead of using n ≤ 20 to recognize bitmask-DP-over-subsets was the intended (and only clearly bounded) variant.

**Implications:** Future lessons don't need to re-teach "what technique family solves this shape" from scratch — that's landing fine. Focus drills on explicitly practicing the "shape narrows the family, size narrows the variant within that family" cross-check, especially for DP (capacity-indexed vs. bitmask vs. interval vs. digit DP all have very different size signatures).

**Correction (same session):** an earlier version of this record also claimed a "misread n ≤ 10⁹ as 10⁵" gap on the frame-budget and guild-alliance problems. That was wrong — it traced back to an HTML entity bug in the lesson (`&#8309;` decodes to superscript 5, not 9, per `python3 -c "print(chr(8309))"`), so the lesson genuinely displayed 10⁵ at the time the user answered. Retracted; no constraint-reading gap is established here. Lesson source has since been fixed to use `<sup>` tags to prevent recurrence.
