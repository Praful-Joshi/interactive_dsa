import dataclasses

from practice.pool import PoolEntry
from practice.presentation import present, reveal

ENTRY = PoolEntry(
    slug="course-schedule",
    title="Course Schedule",
    link="https://leetcode.com/problems/course-schedule",
    difficulty="MEDIUM",
    primary_pattern="Graphs/Union-Find",
    topics=["Depth-First Search", "Breadth-First Search", "Graph Theory", "Topological Sort"],
    frequency=65.9,
    acceptance_rate=0.0052,
)


def test_present_exposes_only_title_and_link():
    question = present(ENTRY)

    field_names = {f.name for f in dataclasses.fields(question)}
    assert field_names == {"title", "link"}
    assert question.title == "Course Schedule"
    assert question.link == "https://leetcode.com/problems/course-schedule"


def test_reveal_exposes_difficulty_pattern_and_topics():
    revealed = reveal(ENTRY)

    assert revealed.difficulty == "MEDIUM"
    assert revealed.primary_pattern == "Graphs/Union-Find"
    assert revealed.topics == [
        "Depth-First Search",
        "Breadth-First Search",
        "Graph Theory",
        "Topological Sort",
    ]
