import pytest

from practice.attempts import log_attempt
from practice.pool import PoolEntry
from practice.selection import PoolExhausted, select_next_problem


def make_entry(slug: str, pattern: str) -> PoolEntry:
    return PoolEntry(
        slug=slug,
        title=slug,
        link=f"https://leetcode.com/problems/{slug}",
        difficulty="MEDIUM",
        primary_pattern=pattern,
        topics=[pattern],
        frequency=50.0,
        acceptance_rate=0.5,
    )


def make_attempt(slug: str, pattern: str, date: str):
    return log_attempt(
        slug=slug,
        title=slug,
        link=f"https://leetcode.com/problems/{slug}",
        difficulty="MEDIUM",
        primary_pattern=pattern,
        topics=[pattern],
        date=date,
        outcome="Solved cleanly",
        struggle_type="",
        time_spent_minutes=30,
        confidence=4,
        notes="",
    )


def test_returns_an_entry_from_the_pool_when_no_attempts_yet():
    pool = [make_entry("a", "Greedy"), make_entry("b", "DP"), make_entry("c", "Trees")]

    picked = select_next_problem(pool, attempt_log=[], rng_seed=1)

    assert picked in pool


def test_never_reserves_an_already_attempted_problem():
    pool = [make_entry("a", "Greedy"), make_entry("b", "DP")]
    attempt_log = [make_attempt("a", "Greedy", "2026-07-20")]

    for seed in range(20):
        picked = select_next_problem(pool, attempt_log, rng_seed=seed)
        assert picked.slug == "b", seed


def test_excludes_the_primary_patterns_of_the_last_two_attempts():
    pool = [
        make_entry("a1", "Greedy"),
        make_entry("a2", "Greedy"),
        make_entry("b1", "DP"),
        make_entry("b2", "DP"),
        make_entry("c1", "Trees"),
    ]
    attempt_log = [
        make_attempt("x", "Greedy", "2026-07-18"),
        make_attempt("y", "DP", "2026-07-20"),
    ]

    for seed in range(20):
        picked = select_next_problem(pool, attempt_log, rng_seed=seed)
        assert picked.slug == "c1", seed


def test_relaxes_cooldown_when_it_would_leave_no_candidates():
    # Only Greedy problems remain unattempted, and Greedy is itself in
    # cooldown (it was the most recent pick) — cooldown must yield rather
    # than leave zero candidates.
    pool = [make_entry("a", "Greedy")]
    attempt_log = [make_attempt("already-done", "Greedy", "2026-07-20")]

    for seed in range(20):
        picked = select_next_problem(pool, attempt_log, rng_seed=seed)
        assert picked.slug == "a", seed


def test_raises_pool_exhausted_when_no_unattempted_problems_remain():
    pool = [make_entry("a", "Greedy")]
    attempt_log = [make_attempt("a", "Greedy", "2026-07-20")]

    with pytest.raises(PoolExhausted):
        select_next_problem(pool, attempt_log, rng_seed=1)
