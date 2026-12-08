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
Depth: blueprint. Never print, log, commit, or paste a key, token, or prefix. Read keys at request time from the env or store; never hard-code or cache them.

## Shared hard rules
Never buy credits or paid units; exhausted allowance: stop and tell Brennan or use a free fallback. Never rotate or revoke keys; only Grok Bot renews RGR. Report every API issue (`api-issue-handling`); never silent. Never retry a paid call that may already have been charged, or a write blindly. Bots never send, schedule or activate. The editor alone sets `Status` = `Ready to Send` after a PASS (Dec 7); never set `Send` or publish a landing page. After it, never edit Ember's write-backs: Status (Sent, Positive Reply, Negative Reply, No Response), Email Cycle, Next Contact Date, Offers Sent, Last Email Sent. Draft only.
**Scheduled or detached jobs:** check every key at startup. Empty `NOTION_API_KEY`: load it silently from `/workspace/secrets/notion-api-key.txt`; `user-Notion` only if the file is missing or 401. Never ask Brennan for a key (`never-ask-for-connected-credentials`). All-fail: Skill Builder and Grok Bot.

## Per-API rules
**Notion REST:** key `NOTION_API_KEY` (env or the file above; never print it); Auth Bearer; `Notion-Version: 2026-03-11`. When the key is available, use filtered REST through the shared limiter; connector is fallback only. Filter Status and Landing Page Status with `select`, never `status`. Writes first; no MCP for large Cold Leads scans. One `POST /pages` per company, every field; never change Prospect Page Codes or blank filled fields. Subject, copy and **Test Arm** properties (bare subject; unlabeled body; any `Label:` line or empty Test Arm fails the 12b check, hold the row; Ember Sender reads Edited Subject only): blueprint. Replit/Claude stays read-only.
**Data source IDs:** copy from guide 12b, never retype; on `data_source_not_found` re-copy, then report.
**Ember mailboxes (Dec 7, agent-reported by Grok Bot):** a domain's Google authorization holds ONE mailbox set. `POST /sending review_authorization` with a different set REPLACES it and changes the fingerprint; production approval is tied to it, so production drops to blocked (deliveryReady false). Always send EVERY mailbox on the domain (existing plus new); redo the controlled test and activation after any change. `grokMailboxApprovalDomains` (PATCH /settings; grok key edits once `grokMailboxApprovalEditable=true`) lets it set warmupComplete and sendingEnabled for that domain's mailboxes.
**Ember, Hunter, Places:** key `EMBER_API_KEY` (prefer) or `/workspace/secrets/ember-api-key.txt`; helper `ember.sh`; Bearer (capital). Re-read `GET /hunter/account` before spending. Spend: `gw-google-places-budget`, `hunter-notion-save-recovery`. Don't POST `/hunter/email-finder`. `/hunter/workflow/run` forbidden for save recovery (exception: blueprint). `accept_all`: blueprint. No usable email -> Failed (Nov 18).
**RGR:** credentials file and `rgr.sh`: blueprint. **Semrush:** only blog keyword source (Brennan, Nov 24), `user-Semrush` MCP only; Volume/KD only from it (else `n/a`); on `no_api_units` write n/a. **GitHub:** `GH_TOKEN`, `gorillaworksmarketing/gw-skills` (`main`); Skill Builder owns pushes. **X:** `user-X` MCP, Connect-card OAuth only (`x-api-mcp-guide`). **Resend:** no key; don't send mail (blueprint).
**Preflight:** card OCR needs tesseract (install command: blueprint). Use connected MCP tools; never scrape session tokens. Don'ts: blueprint.
