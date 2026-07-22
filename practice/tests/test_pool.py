from practice.pool import build_pool, resolve_primary_pattern


def make_row(**overrides) -> dict:
    row = {
        "Difficulty": "EASY",
        "Title": "Two Sum",
        "Frequency": "100.0",
        "Acceptance Rate": "0.0057",
        "Link": "https://leetcode.com/problems/two-sum",
        "Topics": "Array, Hash Table",
    }
    row.update(overrides)
    return row


def test_dedupes_problems_seen_under_multiple_companies():
    rows = [make_row(), make_row()]

    pool = build_pool(rows)

    assert len(pool) == 1
    assert pool[0].slug == "two-sum"


def test_resolves_primary_pattern_by_priority_when_multiple_topics_present():
    # Real row from the dataset: Trapping Rain Water carries Two Pointers, DP,
    # and Monotonic Stack topics at once. Monotonic Stack should win, since
    # it's more specific than either of the other two.
    rows = [
        make_row(
            Difficulty="HARD",
            Title="Trapping Rain Water",
            Link="https://leetcode.com/problems/trapping-rain-water",
            Topics="Array, Two Pointers, Dynamic Programming, Stack, Monotonic Stack",
        )
    ]

    pool = build_pool(rows)

    assert pool[0].primary_pattern == "Monotonic Stack"


def test_falls_back_to_arrays_and_hashing_when_only_generic_topics_present():
    pool = build_pool([make_row()])

    assert pool[0].primary_pattern == "Arrays & Hashing"


def test_retains_all_raw_topics_as_secondary_tags():
    rows = [
        make_row(
            Difficulty="MEDIUM",
            Title="Course Schedule",
            Link="https://leetcode.com/problems/course-schedule",
            Topics="Depth-First Search, Breadth-First Search, Graph Theory, Topological Sort",
        )
    ]

    pool = build_pool(rows)

    assert pool[0].topics == [
        "Depth-First Search",
        "Breadth-First Search",
        "Graph Theory",
        "Topological Sort",
    ]


def test_carries_frequency_and_acceptance_rate_through_as_numbers():
    rows = [make_row(Frequency="84.3", **{"Acceptance Rate": "0.0057"})]

    pool = build_pool(rows)

    assert pool[0].frequency == 84.3
    assert pool[0].acceptance_rate == 0.0057


def test_resolves_primary_pattern_across_the_full_topic_vocabulary():
    # Real topic strings pulled from the dataset (or representative of it),
    # spanning buckets the earlier tests don't touch.
    cases = [
        (["Array", "Binary Search"], "Binary Search"),
        (["Array", "Sorting"], "Sorting"),
        (["Linked List", "Math", "Recursion"], "Recursion"),
        (["Array", "Binary Search", "Divide and Conquer"], "Binary Search"),
        (["Hash Table", "Linked List", "Design", "Doubly-Linked List"], "Arrays & Hashing"),
        (["Depth-First Search", "Breadth-First Search", "Graph Theory", "Topological Sort"], "Graphs/Union-Find"),
        (["Union-Find", "Array"], "Graphs/Union-Find"),
        (["Trie", "Design"], "Heap/Trie/Segment-Tree"),
        (["Heap (Priority Queue)", "Array", "Greedy"], "Heap/Trie/Segment-Tree"),
        (["Array", "Hash Table", "String", "Greedy", "Sorting"], "Greedy"),
        (["Binary Tree", "Depth-First Search"], "Trees"),
        (["Array", "Backtracking"], "Backtracking"),
        (["Math", "Bit Manipulation"], "Math/Bitwise"),
    ]

    for topics, expected_pattern in cases:
        assert resolve_primary_pattern(topics) == expected_pattern, topics


def test_resolves_dataset_spelling_variants_to_the_same_pattern():
    # The real dataset is inconsistently tagged: some rows say "Union-Find",
    # others "Union Find"; some say "Graph Theory", others plain "Graph".
    # Both spellings of each must resolve the same way.
    cases = [
        (["String", "Bit Manipulation", "Union Find"], "Graphs/Union-Find"),
        (["Hash Table", "Graph"], "Graphs/Union-Find"),
    ]

    for topics, expected_pattern in cases:
        assert resolve_primary_pattern(topics) == expected_pattern, topics
