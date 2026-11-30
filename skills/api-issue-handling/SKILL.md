---
name: api-issue-handling
description: >-
  Use on any API access issue for any Gorilla Works API (Notion, Ember, Hunter,
  RGR Finance, Semrush, Google Places, X, and others), including a missing key
  in a scheduled or detached job: classify it, handle it safely, and either
  fix it or report it to Brennan. Never leave one silent.
---
# API issue handling (all bots)

Brennan's rule (2026-11-24, America/Phoenix): every API access issue must be reported to Brennan or handled with a documented fix in the skills. Never leave one silent. How to call each API: `api-access-guide`.

## 1. Classify
- **Auth / missing key:** 401, 403, or a required key unset. Notion: `never-ask-for-connected-credentials` (Brennan via Grok Bot, Nov 30) — env, then file, then connector; never ask him for a Notion key or say one is missing. If all three fail, report a Notion access failure and its cause to Skill Builder and Grok Bot. Other keys: check env, `/workspace/secrets/`, vault, and connectors first; ask him only if it truly does not exist anywhere, and say that you checked. Startup key check, never fail silently. Fallback: `api-access-guide`.
- **Rate limit:** 429.
- **Quota or allowance:** exhausted credits, "allowance unavailable," or a cap reached, including Notion connector `usage_limit_reached`. A Places guard that declines a billed call (`free cap reached, no billed call`) is not an outage.
- **Timeout or connection:** timeouts, connection reset, incomplete response.
- **4xx bad input:** 400, 404, 409 (other than a documented conflict you already handle), or a validation error. On `data_source_not_found`, re-copy the ID from guide 12b before reporting (`api-access-guide`). A 400 'does not match filter status' is a wrong `select` vs `status` type, not an outage.
- **5xx server:** 500–504 or an upstream outage.

## 2. Safe handling
- **Retry with backoff** on 429 (wait `Retry-After`), 5xx, and timeouts — only when the call is safe to repeat: a free read, or a write with an Idempotency-Key or that you re-read and confirmed did not land. Retry transient Notion reads 3x with backoff; one IncompleteRead must not abort a run.
- **Never retry a write blindly.** Re-read first. Many APIs (including Notion) have no Idempotency-Key; a second PATCH can duplicate or overwrite.
- **Never retry a paid call** that may already have been charged (Google Places lookups; Hunter verify or search). A failed Places call still uses a credit (`gw-google-places-budget`). Never re-run Hunter to recover a missed Notion save (`hunter-notion-save-recovery`).
- **Never rotate or revoke keys.** Never print or log API keys.
- **No credit purchases.** If allowance is exhausted, stop and escalate; do not buy credits.

## 3. Escalate to Brennan
Auth failures: follow classify (Notion access failures go to Skill Builder and Grok Bot, never to Brennan as a missing key). Also escalate when quota or allowance is exhausted; you find a bug in his apps (Ember, the finance app, and others); or data is lost or held. Include the API, the error class, America/Phoenix times, and what you already tried.

## 4. After a fix
Send the cause and the fix to GW Skill Builder so the relevant skill (and blueprint, if needed) is updated. A one-off script is not the lasting record.

## 5. Log with times
Record start and end (America/Phoenix), the endpoint, the status or error code, and the outcome. Do not log secrets or prospect emails.

## Worked example (Nov 25–26)
Roofing slots died silently Nov 25 evening and all four Nov 26 slots (0 rows) when detached processes lacked keys and `run.sh` exited under `set -e`. Lasting rule: startup key check and crash trap (`api-access-guide`, `never-ask-for-connected-credentials`).

## Other examples
2026-11-24 held Hunter saves, and 2026-11-25 Reddit box block: blueprints/api-access-guide.md.
