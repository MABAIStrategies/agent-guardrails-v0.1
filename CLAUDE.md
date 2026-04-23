@AGENTS.md

## Claude Code additions

- Use skills for procedures and CLAUDE.md for persistent facts.
- When a task is procedural and repeatable, prefer the relevant skill from `.claude/skills/`.
- For `reviewer-handoff`, use a subagent only if that keeps the main thread cleaner and the task benefits from isolated context. Otherwise do a serialized self-review.
- For `reasoning-envelope`, keep scratch sections out of the final user-facing answer unless the user explicitly asks for the working notes.
