from dataclasses import dataclass

# The 13 canonical Patterns (see CONTEXT.md's Pattern glossary entry) — the
# single source of truth TOPIC_PRIORITY's targets and FALLBACK_PATTERN must
# stay within, checked at import time below.
PATTERNS: frozenset[str] = frozenset(
    {
        "Arrays & Hashing",
        "Two Pointers/Sliding Window",
        "Binary Search",
        "Monotonic Stack",
        "Recursion",
        "Trees",
        "Graphs/Union-Find",
        "DP",
        "Backtracking",
        "Greedy",
        "Heap/Trie/Segment-Tree",
        "Math/Bitwise",
        "Sorting",
    }
)

# Priority-ordered: earlier entries win when a problem carries multiple topics.
# See practice/docs/adr/0001-priority-ranked-primary-pattern.md
#
# The source dataset tags the same concept inconsistently across companies
# (e.g. "Union-Find" vs "Union Find", "Graph Theory" vs plain "Graph") — both
# spellings of a given tag are mapped here so this isn't sensitive to which
# variant a particular row happens to use.
TOPIC_PRIORITY: list[tuple[str, str]] = [
    # Heap/Trie/Segment-Tree
    ("Segment Tree", "Heap/Trie/Segment-Tree"),
    ("Binary Indexed Tree", "Heap/Trie/Segment-Tree"),
    ("Trie", "Heap/Trie/Segment-Tree"),
    ("Suffix Array", "Heap/Trie/Segment-Tree"),
    ("Ordered Set", "Heap/Trie/Segment-Tree"),
    ("Heap (Priority Queue)", "Heap/Trie/Segment-Tree"),
    # Graphs/Union-Find
    ("Union-Find", "Graphs/Union-Find"),
    ("Union Find", "Graphs/Union-Find"),
    ("Topological Sort", "Graphs/Union-Find"),
    ("Shortest Path", "Graphs/Union-Find"),
    ("Minimum Spanning Tree", "Graphs/Union-Find"),
    ("Strongly Connected Component", "Graphs/Union-Find"),
    ("Biconnected Component", "Graphs/Union-Find"),
    ("Eulerian Circuit", "Graphs/Union-Find"),
    # Monotonic Stack
    ("Monotonic Stack", "Monotonic Stack"),
    # Two Pointers/Sliding Window
    ("Monotonic Queue", "Two Pointers/Sliding Window"),
    ("Sliding Window", "Two Pointers/Sliding Window"),
    ("Two Pointers", "Two Pointers/Sliding Window"),
    ("Rolling Hash", "Two Pointers/Sliding Window"),
    ("String Matching", "Two Pointers/Sliding Window"),
    ("Prefix Sum", "Two Pointers/Sliding Window"),
    ("Sweep Line", "Two Pointers/Sliding Window"),
    # Binary Search
    ("Binary Search", "Binary Search"),
    # Backtracking
    ("Backtracking", "Backtracking"),
    # DP
    ("Dynamic Programming", "DP"),
    ("Memoization", "DP"),
    # Greedy
    ("Greedy", "Greedy"),
    # Trees (checked before the generic BFS/DFS/Graph Theory tags below, so a
    # tree-traversal problem resolves to Trees rather than Graphs/Union-Find)
    ("Binary Search Tree", "Trees"),
    ("Binary Tree", "Trees"),
    ("Tree", "Trees"),
    # Graphs/Union-Find, generic traversal tags
    ("Breadth-First Search", "Graphs/Union-Find"),
    ("Depth-First Search", "Graphs/Union-Find"),
    ("Graph Theory", "Graphs/Union-Find"),
    ("Graph", "Graphs/Union-Find"),
    # Recursion
    ("Recursion", "Recursion"),
    ("Divide and Conquer", "Recursion"),
    # Sorting
    ("Quickselect", "Sorting"),
    ("Merge Sort", "Sorting"),
    ("Counting Sort", "Sorting"),
    ("Bucket Sort", "Sorting"),
    ("Radix Sort", "Sorting"),
    ("Sort", "Sorting"),
    ("Sorting", "Sorting"),
    # Math/Bitwise
    ("Bitmask", "Math/Bitwise"),
    ("Bit Manipulation", "Math/Bitwise"),
    ("Math", "Math/Bitwise"),
    ("Number Theory", "Math/Bitwise"),
    ("Combinatorics", "Math/Bitwise"),
    ("Game Theory", "Math/Bitwise"),
    ("Geometry", "Math/Bitwise"),
    ("Probability and Statistics", "Math/Bitwise"),
    ("Enumeration", "Math/Bitwise"),
    ("Rejection Sampling", "Math/Bitwise"),
    ("Randomized", "Math/Bitwise"),
    ("Reservoir Sampling", "Math/Bitwise"),
    # Arrays & Hashing (fallback: generic data-structure tags only)
    ("Array", "Arrays & Hashing"),
    ("String", "Arrays & Hashing"),
    ("Hash Table", "Arrays & Hashing"),
    ("Hash Function", "Arrays & Hashing"),
    ("Matrix", "Arrays & Hashing"),
    ("Design", "Arrays & Hashing"),
    ("Simulation", "Arrays & Hashing"),
    ("Counting", "Arrays & Hashing"),
    ("Linked List", "Arrays & Hashing"),
    ("Doubly-Linked List", "Arrays & Hashing"),
    ("Stack", "Arrays & Hashing"),
    ("Queue", "Arrays & Hashing"),
    ("Data Stream", "Arrays & Hashing"),
    ("Concurrency", "Arrays & Hashing"),
    ("Iterator", "Arrays & Hashing"),
    ("Brainteaser", "Arrays & Hashing"),
    ("Interactive", "Arrays & Hashing"),
    ("Shell", "Arrays & Hashing"),
    ("Database", "Arrays & Hashing"),
]

# Lowest-priority fallback: generic data-structure tags with no more specific
# technique present. A real pattern in its own right, not a dumping ground —
# see the Pattern glossary entry in CONTEXT.md.
FALLBACK_PATTERN = "Arrays & Hashing"

_unknown_patterns = {pattern for _, pattern in TOPIC_PRIORITY} | {FALLBACK_PATTERN}
_unknown_patterns -= PATTERNS
assert not _unknown_patterns, f"pattern(s) not in the canonical 13: {_unknown_patterns}"


def resolve_primary_pattern(topics: list[str]) -> str:
    topic_set = set(topics)
    for topic, pattern in TOPIC_PRIORITY:
        if topic in topic_set:
            return pattern
    return FALLBACK_PATTERN


def _slug_from_link(link: str) -> str:
    return link.rstrip("/").rsplit("/", 1)[-1]


@dataclass
class PoolEntry:
    slug: str
    title: str
    link: str
    difficulty: str
    primary_pattern: str
    topics: list[str]
    frequency: float
    acceptance_rate: float


def build_pool(raw_rows: list[dict]) -> list[PoolEntry]:
    by_slug: dict[str, PoolEntry] = {}
    for row in raw_rows:
        slug = _slug_from_link(row["Link"])
        if slug in by_slug:
            continue
        topics = [t.strip() for t in row["Topics"].split(",") if t.strip()]
        by_slug[slug] = PoolEntry(
            slug=slug,
            title=row["Title"],
            link=row["Link"],
            difficulty=row["Difficulty"],
            primary_pattern=resolve_primary_pattern(topics),
            topics=topics,
            frequency=float(row["Frequency"]),
            acceptance_rate=float(row["Acceptance Rate"]),
        )
    return list(by_slug.values())
