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
Depth: blueprint. Never print, log, commit, or paste a key, token, or prefix. Read keys at request time; never hard-code or cache them.

## Shared hard rules
Never buy credits or paid units; if exhausted, stop and tell Brennan or use a free fallback. Never rotate/revoke keys; only Grok Bot renews RGR. Report every API issue (`api-issue-handling`). Never retry a paid call that may already have been charged, or a write blindly. Bots never send, schedule or activate. Only the editor sets `Status` = `Ready to Send` after a PASS (Dec 7); never set `Send` or publish a landing page. Other bots never edit Grok Bot's Notion outcome fields (Grok Bot writes them from Ember data; blueprint). **Replit prompts (agent-reported, Grok Bot Dec 7 8:10 PM PT):** send none until Brennan has seen the exact prompt and said yes. Draft only.
**Scheduled/detached jobs:** check every key at startup. Empty `NOTION_API_KEY`: load it silently from `/workspace/secrets/notion-api-key.txt`; `user-Notion` only if the file is missing or 401. Never ask Brennan for a key (`never-ask-for-connected-credentials`). All-fail: Skill Builder and Grok Bot.

## Per-API rules
**Notion REST:** key `NOTION_API_KEY` (env or file above; never print it); `Notion-Version: 2026-03-11`. Filtered REST via the shared limiter. Filter Status/Landing Page Status with `select`, never `status`. Writes first; no MCP for large scans. One `POST /pages` per company, every field; never change Prospect Page Codes or blank filled fields. **Select options (Grok Bot, tested Dec 7):** Notion API can't rename options (200, no change); a partial options list in a schema PATCH deletes the rest and changes ids: GET all options and send them all back (blueprint). Re-read a row right before writing (queries lag).
**Data source IDs:** copy from 12b, never retype; on `data_source_not_found` re-copy, then report.
**Ember mailboxes (Dec 7, agent-reported by Grok Bot):** a domain's Google authorization holds ONE mailbox set; a different set in `POST /sending review_authorization` REPLACES it (fingerprint changes; production drops to blocked, deliveryReady false). Always send EVERY mailbox on the domain (existing plus new); redo test and activation after any change. `grokMailboxApprovalDomains` (PATCH /settings; grok key edits once `grokMailboxApprovalEditable=true`) lets it set warmupComplete/sendingEnabled for that domain's mailboxes.
**Ember, Hunter, Places:** key `EMBER_API_KEY` (prefer) or `/workspace/secrets/ember-api-key.txt`; Spend/save recovery: `gw-google-places-budget`, `hunter-notion-save-recovery`. Don't POST `/hunter/email-finder`. `/hunter/workflow/run` forbidden for save recovery (exception, `accept_all`: blueprint). No usable email -> Failed (Nov 18). **Hunter, Brennan decision relayed by Grok Bot (Dec 8):** Ember keeps saving results (`notionWriteback` `ember`; `external_transfer` off). **Unverified Emails** (Grok Bot copy of Hunter Discovered Emails, every 30 min) is never verified: never use for sending. Never re-point Ember's output columns (400 `HUNTER_UNSAFE_MAPPING`): copy into new columns with a sync. 
**RGR:** credentials file and `rgr.sh`: blueprint. **Semrush:** `user-Semrush` MCP only; Volume/KD only from it (else `n/a`); `no_api_units`: n/a. **GitHub:** `GH_TOKEN`, `gorillaworksmarketing/gw-skills` (`main`); Skill Builder owns pushes. **X:** `user-X` MCP (`x-api-mcp-guide`). **Resend:** no key; don't send mail.
**Preflight:** card OCR needs tesseract (blueprint).
