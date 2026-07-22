import pytest

from practice.attempts import log_attempt


def make_attempt(**overrides):
    kwargs = {
        "slug": "two-sum",
        "title": "Two Sum",
        "link": "https://leetcode.com/problems/two-sum",
        "difficulty": "EASY",
        "primary_pattern": "Arrays & Hashing",
        "topics": ["Array", "Hash Table"],
        "date": "2026-07-22",
        "outcome": "Solved cleanly",
        "struggle_type": "",
        "time_spent_minutes": 20,
        "confidence": 4,
        "notes": "",
    }
    kwargs.update(overrides)
    return log_attempt(**kwargs)


def test_log_attempt_records_all_fields():
    attempt = make_attempt(notes="Straightforward.")

    assert attempt.slug == "two-sum"
    assert attempt.title == "Two Sum"
    assert attempt.link == "https://leetcode.com/problems/two-sum"
    assert attempt.difficulty == "EASY"
    assert attempt.primary_pattern == "Arrays & Hashing"
    assert attempt.topics == ["Array", "Hash Table"]
    assert attempt.date == "2026-07-22"
    assert attempt.outcome == "Solved cleanly"
    assert attempt.struggle_type == ""
    assert attempt.time_spent_minutes == 20
    assert attempt.confidence == 4
    assert attempt.notes == "Straightforward."


def test_solved_cleanly_does_not_flag_for_review():
    attempt = make_attempt(outcome="Solved cleanly", struggle_type="")

    assert attempt.flagged_for_review is False


def test_partial_or_couldnt_solve_flags_for_review():
    for outcome in ("Partial", "Couldn't solve"):
        attempt = make_attempt(
            outcome=outcome,
            struggle_type="Didn't recognize the approach",
            confidence=2,
        )

        assert attempt.flagged_for_review is True, outcome


def test_rejects_unknown_outcome():
    with pytest.raises(ValueError):
        make_attempt(outcome="Nailed it")


def test_rejects_confidence_outside_one_to_five():
    for bad_confidence in (0, 6):
        with pytest.raises(ValueError):
            make_attempt(confidence=bad_confidence)


def test_rejects_unknown_struggle_type():
    with pytest.raises(ValueError):
        make_attempt(
            outcome="Couldn't solve",
            struggle_type="I got distracted",
            confidence=2,
        )


def test_requires_struggle_type_when_outcome_needs_review():
    for outcome in ("Partial", "Couldn't solve"):
        with pytest.raises(ValueError):
            make_attempt(outcome=outcome, struggle_type="", confidence=2)
