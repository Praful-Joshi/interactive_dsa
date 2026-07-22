"""Thin I/O glue wiring the Practice track's pure functions (pool.py,
selection.py, attempts.py, presentation.py) to the on-disk Pool and Attempt
log. Deliberately outside the tested seams — see test_selection.py,
test_attempts.py, and test_presentation.py for where the actual logic is
verified.
"""

import json
import random
from dataclasses import asdict
from pathlib import Path

from practice.attempts import Attempt, log_attempt
from practice.pool import PoolEntry
from practice.presentation import Question, Reveal, present, reveal
from practice.selection import select_next_problem

DATA_DIR = Path(__file__).parent / "data"
POOL_PATH = DATA_DIR / "pool.json"
ATTEMPTS_PATH = DATA_DIR / "attempts.json"
PENDING_PATH = DATA_DIR / "pending.json"


def _load_json_list(path: Path, cls):
    with path.open() as f:
        raw = json.load(f)
    return [cls(**entry) for entry in raw]


def _write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w") as f:
        json.dump(data, f, indent=2)


def load_pool(path: Path = POOL_PATH) -> list[PoolEntry]:
    # No fallback: a missing pool.json means ingest.py hasn't been run, which
    # is a real setup error worth a loud FileNotFoundError, unlike a fresh
    # attempts.json (no attempts logged yet is a legitimate starting state).
    return _load_json_list(path, PoolEntry)


def load_attempts(path: Path = ATTEMPTS_PATH) -> list[Attempt]:
    if not path.exists():
        return []
    return _load_json_list(path, Attempt)


def save_attempts(attempts: list[Attempt], path: Path = ATTEMPTS_PATH) -> None:
    _write_json(path, [asdict(a) for a in attempts])


def next_question(rng_seed: int | None = None) -> Question:
    """Pick the next problem and remember it as pending, so record_attempt()
    can later find it without the caller having to track the slug itself.
    """
    pool = load_pool()
    attempts = load_attempts()
    seed = rng_seed if rng_seed is not None else random.SystemRandom().randrange(2**32)
    entry = select_next_problem(pool, attempts, seed)

    _write_json(PENDING_PATH, {"slug": entry.slug})

    return present(entry)


def record_attempt(
    *,
    date: str,
    outcome: str,
    struggle_type: str,
    time_spent_minutes: int,
    confidence: int,
    notes: str,
) -> Reveal:
    """Log an attempt against whatever next_question() last served, then
    reveal that problem's difficulty/pattern/topics.
    """
    with PENDING_PATH.open() as f:
        pending = json.load(f)
    slug = pending["slug"]

    pool = load_pool()
    entry = next(e for e in pool if e.slug == slug)

    attempt = log_attempt(
        slug=entry.slug,
        title=entry.title,
        link=entry.link,
        difficulty=entry.difficulty,
        primary_pattern=entry.primary_pattern,
        topics=entry.topics,
        date=date,
        outcome=outcome,
        struggle_type=struggle_type,
        time_spent_minutes=time_spent_minutes,
        confidence=confidence,
        notes=notes,
    )

    attempts = load_attempts()
    attempts.append(attempt)
    save_attempts(attempts)
    PENDING_PATH.unlink()

    return reveal(entry)
