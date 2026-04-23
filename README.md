# MAB Agent Skill Pack

Portable security-first agent skills derived from the 9 actionable best practices in the uploaded spreadsheet and adapted for code agents.

## What this pack is

This pack translates the following best practices into reusable Agent Skills:

1. Bind to Loopback
2. Pairing Policies
3. Context Visibility
4. Deny Default Exec
5. Static Analysis
6. Strict Delimiters
7. Format Compliance
8. Proactive Filtering
9. Intermediate Steps

The implementation is tuned for a conservative operating model:
- growth-stage client delivery
- founder-led advisory and execution
- GTM / research / build / sentinel workflows
- reversible changes, least privilege, auditability, and small blast radius

## Skill inventory

| Skill | Source practice | Primary use |
|---|---|---|
| `sentinel-loopback-guard` | Bind to Loopback | Detect and patch unsafe bind/exposure defaults |
| `gatekeeper-pairing-policy` | Pairing Policies | Enforce approved-sender / approved-actor gating |
| `trusted-context-pruner` | Context Visibility | Reduce prompt injection and stale-context bleed |
| `exec-approval-gate` | Deny Default Exec | Force explicit approval for shell / write / network actions |
| `supply-chain-sentinel` | Static Analysis | Review third-party skills, packages, scripts, and plugins before ingestion |
| `reasoning-envelope` | Strict Delimiters | Use a structured internal work envelope and strip it from the final answer |
| `schema-compliance-guard` | Format Compliance | Validate structured output against JSON Schema before delivery |
| `retrieval-scope-guard` | Proactive Filtering | Enforce scoped retrieval filters in memory / vector / search workflows |
| `reviewer-handoff` | Intermediate Steps | Run builder → reviewer before patch / commit / deploy |

## Portability

These skills use the open `SKILL.md` directory format so the same folders can be used across tools.

### Codex
Officially supports Agent Skills in `.agents/skills/` or `~/.agents/skills/`. Use the included `AGENTS.md` for shared repo guidance.

### Claude Code
Officially supports `SKILL.md` skills in `.claude/skills/` or `~/.claude/skills/`. Use the included `CLAUDE.md`, which imports `AGENTS.md` so one shared instruction file can serve both tools.

### Cursor
Cursor documents support for Agent Skills and AGENTS.md. The included installer copies skills into `.cursor/skills/`. Verify discovery behavior in your current Cursor build because the exact path was not recoverable from the official docs page text available during this run.

## Files

- `skills/` — portable skill folders
- `AGENTS.md` — shared repo guidance for Codex and Cursor
- `CLAUDE.md` — Claude entrypoint that imports `AGENTS.md`
- `install/` — helper scripts to copy skills into tool-specific locations

## Important implementation notes

1. `reasoning-envelope` is an approximation of the source “strict delimiters” idea. It does **not** claim hidden chain-of-thought control. It creates a visible scratch format and a deterministic way to remove that scratch section from the final answer.
2. `retrieval-scope-guard` fails closed when scope keys are missing. It does not silently guess tenant / user scope.
3. `exec-approval-gate` is intentionally conservative. Commands that touch network, package managers, git push, deployment, secrets, or destructive filesystem actions are treated as approval-required.
4. `reviewer-handoff` supports optional subagent use where the host platform supports it. Otherwise it falls back to a serialized self-review pass.

## Suggested repo layout

For maximum cross-tool reuse:

```text
repo/
├── AGENTS.md
├── CLAUDE.md
├── .agents/
│   └── skills/            # Codex
├── .claude/
│   └── skills/            # Claude Code
└── .cursor/
    └── skills/            # Cursor
```

In practice, you can keep `skills/` in version control and copy or symlink it into the tool-specific discovery directory that your team uses.
