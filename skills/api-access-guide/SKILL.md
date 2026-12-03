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
Never buy credits or paid units; exhausted allowance: stop and tell Brennan or use a free fallback. Never rotate or revoke keys; only Grok Bot renews RGR (`renew-key.mjs`). Report every API issue (`api-issue-handling`); never leave it silent. Never retry a paid call that may already have been charged, or a write blindly. Ember sending stays frozen. Never set `Status` = `Send` or publish a landing page. Draft only.
**Scheduled, routine-launched or detached jobs:** check every needed key at startup, before the first Notion or Ember step. If `NOTION_API_KEY` is empty, load it silently with `export NOTION_API_KEY=$(cat /workspace/secrets/notion-api-key.txt)`; never print or echo it (Grok Bot, Nov 30). Fall back to `user-Notion` only if the file is missing or the key returns 401. Never ask Brennan for a Notion key or say one is missing (`never-ask-for-connected-credentials`). All-fail: report a Notion access failure to Skill Builder and Grok Bot.

## Per-API rules
**Notion REST:** key `NOTION_API_KEY` (env or the file above; never print it); Auth Bearer; `Notion-Version: 2026-03-11`. Helper `notion_rest.py` still sends `2022-06-28` (open item; don't change it). When the key is available, use filtered REST through the shared limiter; connector is fallback only. Filter Status and Landing Page Status with `select`, never `status`. Writes first; no MCP for large Cold Leads scans. One `POST /pages` per company, every field; never change Prospect Page Codes or blank filled fields. **Copywriter Subject** / **Edited Subject**: bare subject only (owners unchanged). Email Copy / Edited Email Copy: unlabeled body only. **Test Arm** (select; copywriter writes, editor verifies). A `Label:` line or empty Test Arm fails the 12b check; hold the row. Replit/Claude stays read-only. Ember Sender reads Edited Subject only. Ember docs: blueprint.
**Data source IDs:** copy from guide 12b; never retype. On `data_source_not_found`, re-copy the ID, then report.
**Ember, Hunter, Places:** key `EMBER_API_KEY` (prefer) or `/workspace/secrets/ember-api-key.txt`; helper `ember.sh`; Bearer (capital). Re-read `GET /hunter/account` before spending. Spend: `gw-google-places-budget`, `hunter-notion-save-recovery`. Don't POST `/hunter/email-finder`. `/hunter/workflow/run` forbidden for save recovery (exception: blueprint). `accept_all`: blueprint. No usable email -> Failed (Nov 18). Send caps 0.
**RGR Finance:** `/home/box/rgr-finance/secrets/credentials.json` (store wins after renewal); fallback `BUSINESS_APP_API_KEY`; helper `rgr.sh`; limits: blueprint. **Semrush:** only blog keyword source (Brennan, Nov 24); Volume/KD only from it (else `n/a`); never guess; MCP `user-Semrush` only; no box key; on `no_api_units`, stop and write n/a.
**GitHub:** `GH_TOKEN` for `gorillaworksmarketing/gw-skills` (`main`); prefer `cursor-github`; never print it; Skill Builder owns pushes. **X:** MCP `user-X`; OAuth via the X plugin Connect card only; no `X_BEARER_TOKEN` (`x-api-mcp-guide`). **Resend:** no `RESEND_API_KEY`; disabled sending path (blueprint); don't send mail.
**Preflight:** before card OCR, `command -v tesseract || (sudo apt-get update && sudo apt-get install -y tesseract-ocr)` (fresh index can be empty). Use connected MCP tools; never scrape session tokens. Don'ts: blueprint.
