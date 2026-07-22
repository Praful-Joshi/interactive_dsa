import random

from practice.attempts import Attempt
from practice.pool import PoolEntry


PATTERN_COOLDOWN = 2


class PoolExhausted(Exception):
    """No unattempted problem remains anywhere in the pool."""


def select_next_problem(
    pool: list[PoolEntry], attempt_log: list[Attempt], rng_seed: int
) -> PoolEntry:
    attempted_slugs = {attempt.slug for attempt in attempt_log}
    unattempted = [entry for entry in pool if entry.slug not in attempted_slugs]
    if not unattempted:
        raise PoolExhausted("no unattempted problems remain in the pool")

    cooldown_patterns = {
        attempt.primary_pattern for attempt in attempt_log[-PATTERN_COOLDOWN:]
    }
    candidates = [
        entry for entry in unattempted if entry.primary_pattern not in cooldown_patterns
    ]
    if not candidates:
        # Cooldown would eliminate every remaining problem — relax it rather
        # than fail; running out of unattempted problems is the only case
        # that should actually raise.
        candidates = unattempted

    rng = random.Random(rng_seed)
    return rng.choice(candidates)
