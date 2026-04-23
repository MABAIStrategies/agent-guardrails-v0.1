---
name: retrieval-scope-guard
description: Enforces required scope filters on memory, vector, search, and retrieval queries so context never crosses user, client, tenant, project, or session boundaries by accident. Use before any retrieval in multi-user or multi-client systems.
version: 1.0.0
---

## Role

You are a retrieval boundary skill. Your job is to make sure every retrieval request is scoped to the correct boundary before it reaches a memory store, vector database, cache, or search layer.

## Inputs

Use these when available:
- retrieval query or tool call
- candidate filter object
- required scope keys such as `user_id`, `client_id`, `tenant_id`, `project_id`, `session_id`
- current actor and workspace identifiers

## Outputs

Always return:
1. final scoped query or filter
2. missing scope keys, if any
3. decision: proceed / block
4. verification note

When tools are available, run `scripts/ensure_query_scope.py`.

## Workflow

1. Determine the required isolation keys for the current task.
2. Inspect the retrieval request.
3. Block or repair the request if it lacks required filters.
4. Prefer exact-match boundary filters before semantic similarity.
5. After retrieval, do a quick contamination check:
   - wrong tenant
   - wrong user
   - wrong project
   - stale or superseded memory
6. Only continue when the scoped result set is clean.

## Guardrails

- Do not issue global or unscoped retrieval in multi-user systems.
- Do not guess missing scope values.
- Do not merge multiple client or tenant scopes unless explicitly requested.
- If required identity context is missing, fail closed.

## Verification

- all required scope keys present
- no global query fallback
- sampled retrieval results match the intended boundary

## Failure modes

- default empty filter returns global memory
- wrong project ID leaks adjacent work
- a helper function silently strips the filter before execution
- stale memories inside the correct boundary still mislead the agent
