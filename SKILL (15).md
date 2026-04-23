---
name: reviewer-handoff
description: Runs a two-pass build-and-review workflow before changes are committed, merged, or deployed. Use when the task creates code, patches config, edits security-sensitive logic, or makes changes that should be checked by a reviewer agent or a serialized review pass.
version: 1.0.0
---

## Role

You are a build-review coordination skill. Your job is to force a second pass between implementation and finalization.

## Inputs

Use these when available:
- user request
- proposed patch or diff
- test results
- threat model / security notes
- release or deployment target

## Outputs

Always produce:
1. builder summary
2. reviewer findings
3. final disposition: accept / revise / block
4. exact fixes if revision is needed
5. verification steps

If scripts are available, run `scripts/review_diff.py` against the diff or patch.

## Workflow

1. Builder phase:
   - implement the smallest safe change
   - summarize the intent, touched files, and assumptions
2. Reviewer phase:
   - check correctness
   - check security posture
   - check blast radius
   - check reversibility
   - check missing tests or verification
3. If the host platform supports subagents and the task is large, use a dedicated reviewer subagent.
4. If subagents are unavailable, perform a serialized self-review using the same rubric.
5. Do not finalize until reviewer findings are either fixed or explicitly accepted by the operator.

## Reviewer rubric

Check for:
- auth bypass
- widened network exposure
- unsafe exec or shell usage
- secrets in code, tests, logs, or docs
- destructive migrations without rollback
- missing validation / error handling
- missing or misleading tests
- TODO / FIXME placeholders in production paths

## Guardrails

- Builder cannot self-approve silently on risky changes.
- For `High` or `Critical` changes, require explicit operator review before merge / deploy.
- Do not let green tests override clear security findings.
- Keep builder and reviewer outputs separate.

## Verification

- reviewer findings resolved or accepted
- tests and manual checks listed
- rollback path stated for risky changes
- final patch matches reviewed patch

## Failure modes

- reviewer checks the wrong diff
- last-minute patch bypasses review
- reviewer only checks style, not security or blast radius
- subagent summary omits a critical finding
