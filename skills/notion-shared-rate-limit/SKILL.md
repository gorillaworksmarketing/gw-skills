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

Every Gorilla Works bot and Ember share the Replit Marketing Integration and one rate limit. Burst risk: `hunter-notion-save-recovery` (2026-11-24). Other errors: `api-issue-handling`. Caps and truncation: blueprint.

## Rules (Brennan, Nov 25 7 PM, via Grok Bot)
1. **Shared token bucket, not a clock pause.** Every local Notion script uses `/workspace/extract/notion_limiter.py` (lock `/workspace/extract/notion_pace.lock`): 2.5 req/s, burst of 5, one token per call. No time-of-day quiet windows (schedules are not pauses). On 429, everyone waits `Retry-After`. Trio writes (Lifecycle, then Input Version, then Ready last) go one at a time, about 350 ms apart, never in parallel, then a read-back.
2. **Back off on 429.** Wait `Retry-After` (or a conservative backoff if missing), freeze the shared bucket, then retry the same read, or a write you re-read and confirmed did not land. Log status, wait, `rate_limit_reason` if present, and the retry. Backoff only on 429/529.
3. **No repeated full-database scans.** Dedupe from the local snapshot (`db_rows.json`) and Prospect Page Codes from `prospect_codes_used.json`. Refresh incrementally with a `last_edited_time` filter. Full scan only if the snapshot is missing or `--full`. On every query page, check `request_status` for the 10,000-result cap, and page connector SQL-style results until done (100-row cap; don't treat the first 100 as the full set). After any saved MCP result, check for a "bytes omitted" marker and never treat a truncated result as complete (blueprint).
4. **One POST /pages per company, all fields.** Finish extract locally, then one create with every field (blueprint). No create-then-PATCH on new rows. Later PATCHes only for Hunter results, email copy and edits, landing-page updates, and Status changes. Recovery PATCHes use the same bucket. Backfill and page-ID re-pulls: blueprint.
5. **Keep the Notion MCP off large Cold Leads scans.** Use REST plus the local snapshot for dedupe, codes, and pipeline checks. MCP is only for small filtered lookups (one company, one Status). At run start (incl. detached/routine jobs), if `NOTION_API_KEY` is empty, load it silently with `export NOTION_API_KEY=$(cat /workspace/secrets/notion-api-key.txt)`; never print or echo it. When the key is available (env or file), use filtered REST through this limiter; `user-Notion` is only the fallback, and only if the file is missing or the key returns 401 (core pull first, defer the rest and report; SQL/rows can hit `usage_limit_reached`). Never ask Brennan for a Notion key or say one is missing (`never-ask-for-connected-credentials`). All-fail: report a Notion access failure to Skill Builder and Grok Bot. View mode untested. Plan-limit, write-first, large-scan deferral: blueprint.
6. **Log request counts.** Each run, record reads vs writes and 429s.

## Never
- Skip the shared token bucket, or fire a tight parallel burst that ignores 429s to go faster.
- Pause bulk work on a copy/edit clock (retired 25 Nov 2026).
- Retry a write blindly (`api-issue-handling`).
- Re-run Hunter or spend credits to recover a missed Notion save (`hunter-notion-save-recovery`).
- Use MCP Query Data Source to paginate a whole Cold Leads database.

## Lead Research runs (Nov 25)
- Retry transient Notion steps 3x with backoff (`api-issue-handling`). One IncompleteRead must not abort a run with no done marker. Review workers use the shared bucket (no clock waits); lock, cache, display, detach: blueprint.
