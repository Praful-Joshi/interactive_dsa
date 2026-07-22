# Context Map

## Contexts

- [Teach](./CONTEXT.md) — curated, sequential DSA lesson curriculum (`lessons/`, `learning-records/`, `reference/`), driven by the `teach` skill
- [Practice](./practice/CONTEXT.md) — adaptive random real-problem drilling against a large external problem pool, driven by its own skill

## Relationships

- **Teach → Practice**: Practice reuses the canonical Pattern taxonomy that Teach's `reference/complexity-cheatsheet.html` and `reference/roadmap.html` define. Teach owns the list of Pattern names; Practice does not invent its own.
- **Teach ↔ Practice**: Otherwise independent — progress in one track doesn't gate or require progress in the other (see `docs/adr/0001-practice-track-parallel-to-teach.md`).
