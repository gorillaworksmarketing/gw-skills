---
name: api-issue-handling
description: >-
  Use on any API access issue for any Gorilla Works API (Notion, Ember, Hunter,
  RGR Finance, Semrush, Google Places, X, and others), including a missing key
  in a scheduled or detached job: classify it, handle it safely, and either
  fix it or report it to Brennan. Never leave one silent.
---
# API issue handling (all bots)

Brennan (2026-11-24): every API access issue is reported to Brennan or handled with a documented skill fix. Never leave one silent. Calls: `api-access-guide`.

## 1. Classify
- **Auth/missing key:** 401, 403, key unset. Notion (`never-ask-for-connected-credentials`, Nov 30): env, file, connector; never ask him for a Notion key; all fail: report to Skill Builder and Grok Bot. Other keys: env, secrets file, vault, connectors; ask only if nowhere. Fallback: `api-access-guide`.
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
Escalate: auth failures (classify); quota exhausted; bug in his apps; data lost or held. **Replit prompts (Grok Bot, Dec 7):** none until Brennan saw the exact prompt and said yes. Include API, error class, times, what you tried.

## 4. After a fix; 5. Log
Send cause and fix to GW Skill Builder (skill/blueprint); a one-off script is not the lasting record. Log start/end (America/Phoenix), endpoint, code, outcome; no secrets or prospect emails.

## Hunter held saves (Dec 7–8; blueprint)
`/hunter/workflow` lists only the latest 50: use `/hunter/workflow/jobs?attention=...`. Reconcile 409 `HUNTER_BUSY`: 30–60 s backoff, ≤3 retries, then next run (not a failure). `recover-save` 500 (interrupted, stored result): ≤2 retries/run; conflicting stored results: never save by hand, leave at Email Lookup, needs attention. Verifier 222 + 0 domain-search emails: leave the row. Routine reaches only Brennan's chat: logs/flags API issues; Grok Bot forwards to Skill Builder.

## Ember, sending gate, 811 (Grok Bot; blueprint)
- **Ember Dec 9:** InboxKit reads 15–25 s/mailbox; `/inbox/sync` async (202): poll `GET /sending`. Save 409 + Retry-After: retry, GET variant, confirm subject/body before activating. Replit prompts: no DB schema changes. After activating one industry, re-check both approvals.
- **Gate Dec 14:** `sentToday` 0 and `pendingNewQueued` = cap: read `gateFailures`, `lastDeliveryWorkerTickAt`; tick >~5 min old = stalled. Follow-up-first deferring Email 1s is expected.
- **811** (no skill): planned worker restart: write a marker first; crash governor ignores that exit while fresh (<5 min). HTML 403 on ticket ingest = Google edge (app errors are JSON), not auth: never rotate keys or ask Brennan. `push.py` halves and retries 403/500; one pusher at a time (flock).
