# Teach

The curated, sequential DSA lesson curriculum: self-contained HTML lessons in `lessons/`, decision-grade insights in `learning-records/`, compressed reference docs in `reference/`, driven by the `teach` skill. See `./CONTEXT-MAP.md` for how this relates to the Practice context.

## Language

**Pattern**:
One of a fixed set of 13 canonical technique categories, derived from `reference/complexity-cheatsheet.html` and `reference/roadmap.html`: Arrays & Hashing, Two Pointers/Sliding Window, Binary Search, Monotonic Stack, Recursion, Trees, Graphs/Union-Find, DP, Backtracking, Greedy, Heap/Trie/Segment-Tree, Math/Bitwise, Sorting. Teach owns this list — the Practice context consumes it (via its priority-ranked Topic mapping, see `practice/docs/adr/0001-priority-ranked-primary-pattern.md`) rather than defining its own. "Arrays & Hashing" is the fallback bucket for problems whose only topics are generic data-structure tags (Array, Hash Table, String, etc) with no more specific technique present — not a dumping ground, but a real, common interview pattern in its own right.
_Avoid_: Topic, Tag, Technique, Category (as loose synonyms for this).
