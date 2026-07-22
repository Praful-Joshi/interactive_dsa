# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase.

## Before exploring, read these

- **`CONTEXT-MAP.md`** at the repo root — it points at one `CONTEXT.md` per context (Teach and Practice). Read each one relevant to the topic.
- **`docs/adr/`** at the repo root — system-wide decisions that touch both contexts.
- **`practice/docs/adr/`** — decisions scoped to the Practice context only.

If any of these files don't exist, **proceed silently**. Don't flag their absence; don't suggest creating them upfront. The `/domain-modeling` skill (reached via `/grill-with-docs` and `/improve-codebase-architecture`) creates them lazily when terms or decisions actually get resolved.

## File structure

This repo is multi-context, but flat — there's no `src/`. The Teach context lives at the repo root (it predates Practice); the Practice context lives entirely under `practice/`.

```
/
├── CONTEXT-MAP.md
├── CONTEXT.md                  ← Teach context (lessons/, learning-records/, reference/)
├── docs/adr/                   ← system-wide decisions (cross-context)
├── lessons/
├── learning-records/
├── reference/
├── assets/
└── practice/
    ├── CONTEXT.md              ← Practice context
    └── docs/adr/                ← Practice-scoped decisions
```

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in the relevant context's `CONTEXT.md`. Don't drift to synonyms the glossary explicitly avoids.

If the concept you need isn't in the glossary yet, that's a signal — either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## Flag ADR conflicts

If your output contradicts an existing ADR, surface it explicitly rather than silently overriding:

> _Contradicts ADR-0001 (Practice track parallel to Teach) — but worth reopening because…_
