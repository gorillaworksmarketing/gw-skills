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
Depth: blueprint (live docs win). Never print, log, commit, or paste a key, token, or prefix. Read keys at request time from the env or store; never hard-code or cache them.

## Shared hard rules
Never buy credits or paid units. Exhausted allowance: stop and tell Brennan or use free fallback. Never rotate or revoke keys; only Grok Bot renews RGR (`renew-key.mjs`). Report every API issue to Brennan, or send the fix to Skill Builder (`api-issue-handling`); never leave it silent. Never retry a paid call that may already have been charged, or a write blindly (re-read first). Ember sending stays frozen. Never set `Status` = `Send`. Never publish a landing page. Draft only.
**Scheduled, routine-launched or detached jobs:** check every needed key at startup, before first Notion or Ember step. A missing secret never fails silently (log exit reason and stderr; trap and exit). Missing `NOTION_API_KEY` or `EMBER_API_KEY` is a blocker to report at once. Fallback vs BLOCKED and key-file fallback: blueprint. Brennan restores it.

## Per-API rules
**Notion REST:** key `NOTION_API_KEY`; Auth Bearer; `Notion-Version: 2026-03-11`. Connector query/SQL is a plan limit (~60-minute reset). On the `user-Notion` fallback, use view mode, not SQL or rows; never invent a view URL (`notion-shared-rate-limit`). Writes and read-backs before stall-check reads. No MCP for large Cold Leads scans (defer and report). One `POST /pages` per company with every field; never change Prospect Page Codes or blank filled fields.
**Data source IDs:** copy from guide 12b; never retype. On `data_source_not_found`, re-copy the ID before reporting.
After any saved MCP result, check for a "bytes omitted" marker; if present, read the sibling asset or re-query narrower. Never treat a truncated result as complete; also the 10,000-result cap (blueprint).
**Ember, Hunter, and Places:** key `EMBER_API_KEY` (prefer) or `/workspace/secrets/ember-api-key.txt`; helper `ember.sh`; Auth Bearer (capital). Re-read `GET /hunter/account` before spending. Places and Hunter spend rules: `gw-google-places-budget` and `hunter-notion-save-recovery`. Don't POST `/hunter/email-finder`. `/hunter/workflow/run` is forbidden for save recovery; scoped exception: blueprint. Hunter Evidence `accept_all`: blueprint. No usable email -> Failed (Nov 18). Send caps 0.
**RGR Finance:** key `/home/box/rgr-finance/secrets/credentials.json` (store wins after renewal); fallback `BUSINESS_APP_API_KEY` if missing; helper `rgr.sh`; Bearer from store. Idempotency, 60/key/min, don'ts: blueprint.
**Semrush:** the only blog keyword source (Brennan, Nov 24). Volume/KD only from Semrush (else `n/a`); never guess. MCP `user-Semrush` only; no box key; limits: blueprint. On `no_api_units`, stop and write n/a.
**GitHub:** `gorillaworksmarketing/gw-skills` (`main`). Key `GH_TOKEN`. Prefer `cursor-github`; never print it. Shared limits; don't poll. Skill Builder owns pushes; other bots must not.
**X:** MCP `user-X` / built-in tools; OAuth via the X plugin Connect card only. No `X_BEARER_TOKEN`. Limits, don'ts: `x-api-mcp-guide`.
**Resend:** no `RESEND_API_KEY`. Disabled sending path; Ember `POST /api/marketing/webhooks/resend`. Don't send mail or simulate webhooks.
**Preflight:** before card OCR, `command -v tesseract` or `sudo apt-get install -y tesseract-ocr`. **Other connectors:** use connected MCP tools; never scrape session tokens. Report a disconnected connector (`api-issue-handling`). Gmail/MCP don'ts: blueprint.
