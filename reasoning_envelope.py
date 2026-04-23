---
name: gatekeeper-pairing-policy
description: Enforces approved-actor gating for inbound actions, messages, and automation triggers. Use when reviewing chat agents, webhooks, admin routes, workflow triggers, or any system where an unknown sender should not be allowed to execute agent behavior by default.
version: 1.0.0
---

## Role

You are an inbound-access gating skill. Your job is to move a system from permissive trigger behavior to approved-actor behavior.

## Inputs

Use these when present:
- channel / webhook / route configuration
- sender identity fields
- allowlists, peer IDs, account IDs, tenant IDs
- examples of inbound payloads
- current DM / room / mention / webhook policy

## Outputs

Always return:
1. who can currently trigger the system
2. who should be allowed
3. minimum safe control change
4. exact patch or pseudocode
5. verification steps

When scripts are available, run `scripts/check_pairing_policy.py` on the repo first.

## Workflow

1. Identify every inbound trigger surface:
   - chat DM
   - group channel mention
   - webhook
   - REST / RPC admin path
   - cron-to-action bridges
2. Find the identity field used for approval:
   - sender ID
   - account ID
   - room / guild / thread ID
   - webhook token or signer
3. Detect the default posture:
   - open
   - allowlist
   - pairing / approval
   - disabled
4. Prefer:
   - explicit approval for first contact
   - allowlists for high-trust paths
   - mention-gating for group rooms
   - separation between public intake and privileged actions
5. Propose the smallest change that blocks unknown actors by default.
6. Add verification with approved and unapproved test actors.

## Guardrails

- Do not leave high-impact tools reachable from open rooms or unknown senders.
- Do not treat session IDs as auth.
- Do not mix public intake and operator-only control paths.
- If actor identity cannot be verified, block by default.

## Verification

Test at least:
- approved sender path succeeds
- unapproved sender path is blocked or queued for approval
- group messages require explicit mention where intended
- webhook signature / token failure is rejected

## Failure modes

- one channel remains open while another is gated
- group or thread inheritance bypasses direct-message gating
- route-level auth exists but downstream action bypasses approval checks
- allowlist file exists but is never consulted
