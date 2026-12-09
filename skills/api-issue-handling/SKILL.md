---
name: api-issue-handling
description: >-
  Use on any API access issue for any Gorilla Works API (Notion, Ember, Hunter,
  RGR Finance, Semrush, Google Places, X, and others), including a missing key
  in a scheduled or detached job: classify it, handle it safely, and either
  fix it or report it to Brennan. Never leave one silent.
---
# API issue handling (all bots)

Brennan's rule (2026-11-24): every API access issue must be reported to Brennan or handled with a documented fix in the skills. Never leave one silent. How to call each API: `api-access-guide`.

## 1. Classify
- **Auth / missing key:** 401, 403, or key unset. Notion: `never-ask-for-connected-credentials` (Brennan via Grok Bot, Nov 30) — env, then file, then connector; never ask him for a Notion key. All fail: report a Notion access failure to Skill Builder and Grok Bot. Other keys: check env, `/workspace/secrets/`, vault, connectors; ask only if it exists nowhere. Fallback: `api-access-guide`.
- **Rate limit:** 429.
- **Quota or allowance:** exhausted credits, "allowance unavailable," or a cap reached, including Notion connector `usage_limit_reached`. A declined billed Places call is no outage.
- **Timeout or connection:** timeouts, connection reset, incomplete response.
- **4xx bad input:** 400, 404, 409 (other than a documented conflict you already handle), or a validation error. On `data_source_not_found`, re-copy the ID from guide 12b before reporting (`api-access-guide`). A 400 'does not match filter status' = wrong `select`/`status` type, not an outage.
- **5xx server:** 500–504 or an upstream outage.

## 2. Safe handling
- **Retry with backoff** on 429 (wait `Retry-After`), 5xx, and timeouts — only if safe to repeat: a free read, or a write with an Idempotency-Key or confirmed not landed. Transient Notion reads: 3x backoff; one IncompleteRead must not abort a run.
- **Never retry a write blindly.** Re-read first. Many APIs (Notion too) lack an Idempotency-Key; a second PATCH can duplicate or overwrite.
- **Never retry a paid call** that may already have been charged (Google Places lookups; Hunter verify or search). A failed Places call still uses a credit (`gw-google-places-budget`). No Hunter re-run for a missed Notion save (`hunter-notion-save-recovery`).
- **Never rotate or revoke keys.** Never print or log API keys.
- **No credit purchases** (exhausted allowance: stop, escalate).

## 3. Escalate to Brennan
Auth failures: see classify (Notion access failures go to Skill Builder and Grok Bot). Also escalate when quota or allowance is exhausted; a bug in his apps (Ember, finance app, others); or data is lost or held. **Replit prompts (agent-reported, Grok Bot Dec 7 8:10 PM PT):** none until Brennan saw the exact prompt and said yes. Include the API, the error class, America/Phoenix times, and what you already tried.

## 4. After a fix
Send the cause and fix to GW Skill Builder for the skill (and blueprint). A one-off script is not the lasting record.

## 5. Log with times
Record start/end (America/Phoenix), endpoint, status/error code, outcome. No secrets or prospect emails.

## Hunter held saves (Grok Bot, Dec 7–8; blueprint)
- `GET /hunter/workflow` returns only the latest 50 jobs and ignores paging; list held/uncertain jobs with `GET /hunter/workflow/jobs?attention=...`.
- 409 `HUNTER_BUSY` on reconcile: back off 30–60 s, ≤3 retries, then next run (not a failure).
- `recover-save` 500 (interrupted held/reading, stored result): ≤2 retries per run; stored results conflict: never save by hand, leave at Email Lookup, needs attention. Verifier 222 `verification_failed` + 0 domain-search emails: leave the row alone.
- The routine reaches only Brennan's chat: it logs API issues and flags them in its summary; Grok Bot forwards them to Skill Builder.

Examples: blueprints/api-access-guide.md.
