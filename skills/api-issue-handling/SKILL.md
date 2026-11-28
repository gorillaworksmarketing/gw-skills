---
name: api-issue-handling
description: >-
  Use on any API access issue for any Gorilla Works API (Notion, Ember, Hunter,
  RGR Finance, Semrush, Google Places, X, and others), including a missing key
  in a scheduled or detached job: classify it, handle it safely, and either
  fix it or report it to Brennan. Never leave one silent.
---
# API issue handling (all bots)

Brennan's rule (2026-11-24, America/Phoenix): every API access issue on any API must be reported to Brennan or handled with a documented fix captured in the skills. Never leave one silent. How to call each API, where keys live, and per-API don'ts: `api-access-guide`.

## 1. Classify
- **Auth / missing key:** 401, 403, or a required key (`NOTION_API_KEY`, `EMBER_API_KEY`, or others) unset. Report it, never fail silently; Brennan restores the key. Scheduled, routine-launched, or detached jobs check keys at startup; a missing secret is BLOCKED (log the exit reason and the failing step's stderr; trap errors and exit). Fallback vs BLOCKED: `api-access-guide`.
- **Rate limit:** 429.
- **Quota or allowance:** exhausted credits, "allowance unavailable," or a cap reached, including Notion connector `usage_limit_reached`. A Places guard that declines a billed call (`free cap reached, no billed call`) is not an outage.
- **Timeout or connection:** timeouts, connection reset, incomplete response.
- **4xx bad input:** 400, 404, 409 (other than a documented conflict you already handle), or a validation error. On `data_source_not_found`, re-copy the data source ID from guide 12b before reporting (`api-access-guide`).
- **5xx server:** 500–504 or an upstream outage.

## 2. Safe handling
- **Retry with backoff** on 429 (wait `Retry-After`), 5xx, and timeouts — only when the call is safe to repeat: a free read, or a write that has an Idempotency-Key or that you have re-read and confirmed did not already land. Retry transient Notion reads 3x with backoff; one IncompleteRead must not abort a whole run.
- **Never retry a write blindly.** Re-read first. Many APIs (including Notion) have no Idempotency-Key; a second PATCH can duplicate or overwrite.
- **Never retry a paid call** that may already have been charged (Google Places lookups; Hunter verify or search). A failed Places call still uses a credit (`gw-google-places-budget`). Never re-run Hunter to recover a missed Notion save (`hunter-notion-save-recovery`).
- **Never rotate or revoke keys.** Never print or log API keys.
- **No credit purchases.** If allowance is exhausted, stop and escalate; do not buy credits.

## 3. Escalate to Brennan
When auth fails; a required key such as `NOTION_API_KEY` or `EMBER_API_KEY` is missing; quota or allowance is exhausted; you find a bug in his apps (Ember, the finance app, and others); or data is lost or held (a paid result not saved, a held job, a missing receipt). Include the API, the error class, times in America/Phoenix, and what you already tried.

## 4. After a fix
Send the cause and the fix to GW Skill Builder so the relevant skill (and blueprint, if needed) is updated. A one-off script is not the lasting record.

## 5. Log the incident with times
Record when it started and ended (America/Phoenix), the endpoint, the status or error code, and the outcome. Do not log secrets or real prospect emails.

## Worked example (2026-11-25 evening and Nov 26, America/Phoenix)
Roofing pipeline slots died silently (Nov 25 evening and all four Nov 26 slots; 0 rows on Nov 26). Detached and routine-launched processes lacked `NOTION_API_KEY` and `EMBER_API_KEY`; `pull_db.py` failed 3 retries; `run.sh` exited under `set -e` with no exit record. Lasting rule: startup key check, crash trap, report as BLOCKED (`api-access-guide`).

## Other worked examples
2026-11-24 held Hunter saves, and 2026-11-25 Reddit box block: blueprints/api-access-guide.md.
