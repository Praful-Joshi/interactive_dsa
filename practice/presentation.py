from dataclasses import dataclass

from practice.pool import PoolEntry


@dataclass
class Question:
    title: str
    link: str


@dataclass
class Reveal:
    difficulty: str
    primary_pattern: str
    topics: list[str]


def present(entry: PoolEntry) -> Question:
    return Question(title=entry.title, link=entry.link)


def reveal(entry: PoolEntry) -> Reveal:
    return Reveal(
        difficulty=entry.difficulty,
        primary_pattern=entry.primary_pattern,
        topics=entry.topics,
    )
