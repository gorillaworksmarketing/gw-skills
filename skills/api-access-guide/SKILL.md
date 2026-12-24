---
name: api-access-guide
description: >-
  Use before any Gorilla Works bot calls a Gorilla Works API or connector
  (Notion, Ember, Hunter, Google Places, RGR Finance, Semrush, GitHub, X,
  Resend, or other MCP tools). Also use at run start, including scheduled,
  routine-launched, or detached jobs, to confirm required keys (including
  NOTION_API_KEY and EMBER_API_KEY) and the card-OCR tesseract preflight.
---
# API access guide
Depth: blueprint. Never print, log, commit, or paste a key, token, or prefix.

## Shared hard rules
Never buy credits or paid units; if exhausted, stop, tell Brennan or use a free fallback. Never rotate/revoke keys; only Grok Bot renews RGR. Report every API issue (`api-issue-handling`). Never retry a paid call that may already have been charged, or a write blindly. Bots never send, schedule or activate by hand; Ember campaigns, flows and positive-reply page emails go out without Brennan's OK each time (Brennan-verified, Dec 15). `Status` = `Ready to Send` follows the team's own review checks (Brennan, Dec 16; who sets it is open); an Ember flow needs only Ready to Send plus an Outreach Email, with no edited-copy, review-count or Hunter gate. Never set `Send` or publish a landing page. Ember writes each cold email at send time from its templates, never from per-lead Notion copy. Other bots never edit Grok Bot's Notion outcome fields (blueprint). **Replit prompts (Grok Bot, Dec 7 8:10 PM PT):** send none until Brennan has seen the exact prompt and said yes; only exception: a `replit-site-clone` job (Brennan-verified, Dec 15). Draft only.
**Scheduled/detached:** check every key at startup; loading order and all-fail reporting: `never-ask-for-connected-credentials`.

## Per-API rules
**Notion REST:** key `NOTION_API_KEY` (env or file above; never print it); `Notion-Version: 2026-03-11`. Pace via `notion-shared-rate-limit`. Filter Status/Landing Page Status with `select`, never `status`. One `POST /pages` per company, every field; never change Prospect Page Codes or blank filled fields. Select options and query lag: `notion-shared-rate-limit` 7-8.
**Data source IDs:** copy from 12b, never retype; on `data_source_not_found` re-copy, then report.
**Ember mailboxes (Dec 7, Grok Bot):** a domain's Google authorization holds ONE mailbox set; a different set in `POST /sending review_authorization` REPLACES it. Always send EVERY mailbox on the domain (existing plus new); redo test and activation after any change. `grokMailboxApprovalDomains` lets the grok key set warmupComplete/sendingEnabled.
**Ember, Hunter, Places:** key `EMBER_API_KEY` (prefer) or `/workspace/secrets/ember-api-key.txt`; Spend: `gw-google-places-budget`, `hunter-notion-save-recovery`. No `/hunter/email-finder`. `/hunter/workflow/run` forbidden for save recovery (exception, `accept_all`: blueprint). No usable email -> Failed (Nov 18). Verified (Dec 9): domain-search valid checked ≤6 mo, or verifier-deliverable; extras in Extra Email 1–9 (blueprint). **Hunter Dec 8 decision, Unverified Emails (never for sending), Ember output columns:** `hunter-notion-save-recovery`.
**RGR:** `rgr.sh`: blueprint. **Semrush:** `user-Semrush` MCP only; Volume/KD only from it (else `n/a`); `no_api_units`: n/a. **GitHub:** `GH_TOKEN`, gw-skills; Skill Builder pushes. **X:** `user-X` MCP (`x-api-mcp-guide`). **Resend:** no key; don't send mail.
**Ember API lessons (Grok Bot, Dec 9; blueprint):** InboxKit reads 15–25 s/mailbox; `/inbox/sync` async (202): poll `GET /sending`. Save 409 + Retry-After: retry, GET the variant back, confirm subject/body before activating. Replit prompts: no DB schema changes. After activating one industry, re-check both approvals.
**Preflight:** card OCR needs tesseract (blueprint).
