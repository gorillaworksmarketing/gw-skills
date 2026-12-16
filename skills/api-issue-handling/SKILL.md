---
name: api-issue-handling
description: >-
  Use on any API access issue for any Gorilla Works API (Notion, Ember, Hunter,
  RGR Finance, Semrush, Google Places, X, and others), including a missing key
  in a scheduled or detached job: classify it, handle it safely, and either fix
  it or report it (to Brennan, or for keys and credentials to GW Skill Builder
  and Grok Bot, never asking Brennan for a key). Never leave one silent.
---
# API issue handling (all bots)

Brennan (2026-11-24): every API access issue is reported to Brennan or handled with a documented skill fix. Never leave one silent. Calls: `api-access-guide`.

## 1. Classify
- **Auth/missing key:** 401, 403, key unset. Keys (Brennan, Nov 30): `never-ask-for-connected-credentials` (env, secrets file, vault, connectors; never ask Brennan for a key or tell him one is missing; all fail: report to Skill Builder and Grok Bot). Fallback: `api-access-guide`.
- **Quota/allowance:** exhausted credits, "allowance unavailable", cap, `usage_limit_reached`. A declined billed Places call is no outage.
- **4xx:** 400, 404, 409 (unless a handled documented conflict), validation error. On `data_source_not_found`, re-copy the ID from 12b, then report. A 400 'does not match filter status' = wrong `select`/`status` type, not an outage.
- **Timeout/connection/5xx:** timeout, reset, incomplete response; 500–504.

## 2. Safe handling
- **Retry with backoff** on 429 (`Retry-After`), 5xx, timeouts, only if safe: a free read, or a write with an Idempotency-Key or confirmed not landed. Transient Notion reads: 3x; one IncompleteRead must not abort a run.
- **Never retry a write blindly.** Re-read first; many APIs lack Idempotency-Key, so a second PATCH can duplicate or overwrite.
- **Never retry a paid call** that may have been charged (Places; Hunter verify/search). A failed Places call still costs a credit (`gw-google-places-budget`). No Hunter re-run for a missed Notion save (`hunter-notion-save-recovery`).
- **Never rotate/revoke keys** or print/log them.
- **No credit purchases** (exhausted allowance: stop, escalate).

## 3. Escalate to Brennan
Escalate: quota exhausted; bug in his apps; data lost or held. Auth failures go to Skill Builder and Grok Bot, never as a key request to Brennan (Nov 30). **Replit prompts:** `api-access-guide` (exact-prompt approval; clone exception). Include API, error class, times, what you tried.

## 4. After a fix; 5. Log
Send cause and fix to GW Skill Builder (skill/blueprint); a one-off script is not the lasting record. Log start/end (America/Phoenix), endpoint, code, outcome; no secrets or prospect emails.

## Hunter held saves (Dec 7–8)
`hunter-notion-save-recovery` (latest-50 listing, 409 `HUNTER_BUSY`, `recover-save` 500, conflicting results, verifier 222, routine reporting).

## Ember, sending gate, 811 (Grok Bot; blueprint)
- **Ember Dec 9 API lessons:** `api-access-guide`.
- **Sending gate Dec 14 (daily check):** `cold-email-deliverability`.
- **811** (no skill): planned worker restart: write a marker first; crash governor ignores that exit while fresh (<5 min). HTML 403 on ticket ingest = Google edge (app errors are JSON), not auth: never rotate keys or ask Brennan. `push.py` halves and retries 403/500; one pusher at a time (flock).
