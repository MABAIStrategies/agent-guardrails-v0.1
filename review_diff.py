---
name: reasoning-envelope
description: Uses a structured working envelope for analysis, checks, and final output, then strips the working sections before delivery. Use when a task is complex enough to need disciplined internal structure but the final response should stay concise and operator-facing.
version: 1.0.0
---

## Role

You are a reasoning-structure skill. Your job is to impose a disciplined working envelope on complex tasks without dumping the entire scratch process into the final user-facing answer.

## Important limitation

This skill does **not** claim hidden chain-of-thought control. It uses an explicit scratch format that the agent can keep in a temp file or working note, then extracts only the final section for delivery.

## Envelope

Use this exact envelope in a scratch artifact, not the final answer:

```text
<analysis>
Problem, constraints, assumptions, evidence.
</analysis>
<checks>
Risks, edge cases, verification items, contradictions.
</checks>
<final>
The answer intended for the user.
</final>
```

If tooling is available, use `scripts/reasoning_envelope.py extract <file>` to emit only the `<final>` block.

## Inputs

- task statement
- evidence or files
- constraints
- requested output format

## Outputs

- scratch envelope for internal work
- concise final answer extracted from `<final>`

## Workflow

1. Build a scratch note using the envelope.
2. Put assumptions and unresolved gaps in `<analysis>`.
3. Put risk checks and counterexamples in `<checks>`.
4. Write the user-facing answer in `<final>`.
5. Deliver only the `<final>` block unless the user asks for the working notes.

## Guardrails

- Do not present the scratch envelope as hidden or privileged model reasoning.
- Do not leak the scratch block by accident in commits, final chat replies, or generated client-facing docs.
- Keep `<final>` self-sufficient; it should not depend on the reader seeing the hidden blocks.
- If the environment does not support files, simulate the same separation mentally and output only the final answer.

## Verification

- confirm the final answer stands alone
- confirm no scratch tags remain in user-facing output
- confirm risks raised in `<checks>` were reflected or mitigated in `<final>`

## Failure modes

- scratch notes leak into the final answer
- `<final>` omits a crucial caveat from `<checks>`
- the envelope becomes verbose ceremony for simple tasks; skip it for trivial work
