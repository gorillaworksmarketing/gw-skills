---
name: notion-shared-rate-limit
description: >-
  Use whenever any Gorilla Works bot reads or writes Notion (Cold Leads queries,
  row creates, patches, or bulk pushes), and whenever Ember's Hunter worker may
  be running: every bot, Ember included, shares one Notion rate limit. If
  NOTION_API_KEY is missing, use the user-Notion fallback in this skill and
  report it.
---
# Shared Notion rate limit

Every Gorilla Works bot and Ember share the Replit Marketing Integration and one rate limit. Burst risk (2026-11-24 America/Phoenix): `hunter-notion-save-recovery`. Other errors: `api-issue-handling`. Official caps and truncation checks: blueprint.

## Rules (per Grok Bot relay of Brennan, Nov 25 7 PM)
1. **Shared token bucket, not a clock pause.** Every local Notion script uses `/workspace/extract/notion_limiter.py` (lock `/workspace/extract/notion_pace.lock`): 2.5 req/s, burst of 5, one token per call. There are **no time-of-day quiet windows** (schedules are not pauses). On 429, everyone waits `Retry-After`. Trio writes (Lifecycle, then Input Version, then Ready last) go one at a time, about 350 ms apart, never in parallel, then a read-back.
2. **Back off on 429.** Wait `Retry-After` (or a conservative backoff if missing), freeze the shared bucket, then retry the same read, or a write you re-read and confirmed did not land. Log the status, wait, `rate_limit_reason` when present, and the retry. Backoff only on 429/529.
3. **No repeated full-database scans.** Dedupe from the local snapshot (`db_rows.json`) and Prospect Page Codes from `prospect_codes_used.json`. Refresh incrementally with a `last_edited_time` filter. Full scan only if the snapshot is missing or `--full`. On every query page, check `request_status` for the 10,000-result cap, and page connector SQL-style results until done (100-row cap; don't treat the first 100 as the full set). After any saved MCP result, check for a "bytes omitted" marker; if present, read the sibling or re-query narrower. Never treat a truncated result as complete (blueprint).
4. **One POST /pages per company, all fields.** Finish extract locally, then one create with every field (list: blueprint). No create-then-PATCH on new rows. Later PATCHes only for Hunter results, email copy and edits, landing-page updates, and Status changes. Recovery PATCHes use the same bucket. Backfill extract/social: blueprint. Re-pull page IDs before writing (404 or mismatch: retry once; after a box replacement, re-check state): blueprint.
5. **Keep the Notion MCP off large Cold Leads scans.** Use REST plus the local snapshot for dedupe, codes, and pipeline checks. MCP is for small, filtered lookups only (one company, one Status). If `NOTION_API_KEY` is unset at run start, fall back to `user-Notion` on this same bucket (one call at a time); report the missing key once via `api-issue-handling`, never silently; don't stall for it or ask him to paste the key into chat. Brennan restores it. On that fallback, core pull first, defer the rest and report (SQL/rows can hit `usage_limit_reached`). View mode untested. Plan-limit, write-first, and large-scan deferral: blueprint.
6. **Log request counts.** Each run, record reads vs writes and 429s.

## Never
- Skip the shared token bucket, or fire a tight parallel burst that ignores 429s to go faster.
- Pause bulk work on a copy/edit clock (retired 25 Nov 2026).
- Retry a write blindly (`api-issue-handling`).
- Re-run Hunter or spend credits to recover a missed Notion save (`hunter-notion-save-recovery`).
- Use MCP Query Data Source to paginate a whole Cold Leads database.

## Lead Research runs (Nov 25, 2026)
- Retry transient Notion steps 3x with backoff (`api-issue-handling`). One IncompleteRead must not abort a run with no done marker. Review workers use the shared bucket (no clock waits); lock, cache, display, and detach: blueprint.
