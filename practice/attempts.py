from dataclasses import dataclass

# The 4 valid outcome values (see CONTEXT.md's Attempt entry). Their mastery-
# score mapping (1.0/0.7/0.4/0.0) is ticket 4's concern, not defined here.
VALID_OUTCOMES = frozenset({"Solved cleanly", "Solved with bugs", "Partial", "Couldn't solve"})

# Outcomes that flag a problem into the Review queue (see practice/CONTEXT.md).
REVIEW_QUEUE_OUTCOMES = frozenset({"Partial", "Couldn't solve"})

STRUGGLE_TYPES = frozenset(
    {
        "Didn't recognize the approach",
        "Recognized approach but couldn't implement fluently",
        "Syntax slip",
        "Edge case missed",
        "Misjudged complexity budget",
    }
)


@dataclass
class Attempt:
    slug: str
    title: str
    link: str
    difficulty: str
    primary_pattern: str
    topics: list[str]
    date: str
    outcome: str
    struggle_type: str
    time_spent_minutes: int
    confidence: int
    notes: str
    flagged_for_review: bool


def log_attempt(
    *,
    slug: str,
    title: str,
    link: str,
    difficulty: str,
    primary_pattern: str,
    topics: list[str],
    date: str,
    outcome: str,
    struggle_type: str,
    time_spent_minutes: int,
    confidence: int,
    notes: str,
) -> Attempt:
    if outcome not in VALID_OUTCOMES:
        raise ValueError(f"unknown outcome: {outcome!r}")
    if not (1 <= confidence <= 5):
        raise ValueError(f"confidence must be 1-5, got {confidence!r}")
    if struggle_type and struggle_type not in STRUGGLE_TYPES:
        raise ValueError(f"unknown struggle_type: {struggle_type!r}")
    if outcome in REVIEW_QUEUE_OUTCOMES and not struggle_type:
        raise ValueError(f"struggle_type is required when outcome is {outcome!r}")
    return Attempt(
        slug=slug,
        title=title,
        link=link,
        difficulty=difficulty,
        primary_pattern=primary_pattern,
        topics=topics,
        date=date,
        outcome=outcome,
        struggle_type=struggle_type,
        time_spent_minutes=time_spent_minutes,
        confidence=confidence,
        notes=notes,
        flagged_for_review=outcome in REVIEW_QUEUE_OUTCOMES,
    )
