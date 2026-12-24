**Send-time templates (CURRENT; Brennan, Dec 16, 2026, 4:15–4:17 PM PT, Brennan-verified in Grok Bot's transcript):** Ember writes every cold email at send time from its templates and merge slots ({{company_name}}, {{state}}, owner_name, reviewer_name, and so on), never from per-lead Edited Subject or Edited Email Copy in Notion. An Ember flow needs only Notion Status = Ready to Send plus an email address (Outreach Email); Ember has no edited-copy, review-count (>= 30), or Hunter gate, and the team runs its own review checks. Ready to Send follows the team's own review checks; who specifically sets it is an open question Brennan skipped on Dec 16, so no sole owner is named. Full detail: blueprints/cold-email.md, "Send-time templates".


# API access guide blueprint (skill `api-access-guide`)

Full detail for the compact skill `api-access-guide`. **Live docs win over this snapshot.** Re-read the live OpenAPI, llms-full, and working guides before a write or a paid call if anything here could have changed.

**Created 2026-11-24 from Brennan all-hands Part A.** Quotas below are as of the Nov 24, 2026 re-audit (about 2:50–3:00 PM America/Phoenix) unless a line says otherwise. Remaining balances marked unverified must be re-read live before spending.

This file is in the public `gorillaworksmarketing/gw-skills` repo. It contains **no secret values**. Keys are named only as environment variables or file paths. Never paste a key, token, or key prefix into chat, logs, git, or this file.

## Related skills

- `never-ask-for-connected-credentials` — every bot, at run start (and before mentioning a missing key). Never ask Brennan for a credential we already have, and never tell him one is missing.
- `api-access-guide` — when to use: any bot about to call a Gorilla Works API or connector.
- `api-issue-handling` — classify and handle or report every API error; never leave one silent. A missing Notion key is never reported to Brennan.
- `notion-shared-rate-limit` — shared Notion token bucket (~2.5 req/s, burst 5); 429 backoff; no clock pauses.
- `hunter-notion-save-recovery` — Grok Bot only; recover already-paid Hunter results Ember failed to save to Notion.
- `gw-google-places-budget` — free Places allowance first, signed-out Maps scrape second; same full record on every path.
- `gw-bookkeeping` — cash-basis books on the RGR Finance API; receipt intake; batch approval before posting.
- `cold-email-lead-research` — paced, batched Notion row creation; Places/Maps discovery.
- `x-api-mcp-guide` — X error handling and MCP usage (managed Cursor skill; not in the gw-skills repo). Also `gw-x-post`, `gw-x-editor`, `social-reply`.
- `gw-skills-index` — start every session here; this guide is in the Shared / always-on section.

## Related guides and helpers (do not copy secrets out of them)

- Notion Cold Leads guide: Notion page `40e92472-fef9-8109-8470-e9e6aa31c60d`; upkeep rule at `/cursor/stores/user/cold-email/notion-api-guide-upkeep.md`; a snapshot lives at `/workspace/api-guide-v317.md` (v3.17 snapshot). Live guide is v4.0 as of Nov 24, 2026, 4:55 PM PT (five retired columns removed; new view column order; section 4 and the 12a template updated).
- Ember helper and older README: `/workspace/ember/ember.sh`, `/workspace/ember/README.md` (last full write-up Oct 23 / Hunter section Nov 5; live OpenAPI is newer). Live docs: `https://ember-email.replit.app/api/marketing/llms-full.txt` and `/api/marketing/openapi.json`. Audit copy: `/workspace/api-audit-2026-11-24/ember-r2/`.
- RGR Finance: working guide `/home/box/rgr-finance/api-guide.md`, helper `/home/box/rgr-finance/rgr.sh`, public docs `https://rgr-finance.replit.app/api/llms.txt`, `/api/llms-full.txt`, `/api/openapi.json`. Audit copy: `/workspace/api-audit-2026-11-24/rgr-r2/`.
- Skills on the box: `/home/box/sand-data/workflows/<skill>/SKILL.md` (also reachable as `/home/box/agent-data/workflows/`, a symlink).
- All-hands source for this snapshot: `/home/box/team/all-hands-2026-11-24.md`.

## Shared hard rules (every API)

- Never print, log, commit, or paste API keys, tokens, or key prefixes. Read a key at request time from the named env var or store file; do not hard-code it or cache it across days.
- Never buy credits or paid API units. If allowance is exhausted, stop and tell Brennan or follow the documented free fallback.
- Never rotate or revoke keys yourself. RGR renewal is only Grok Bot's daily routine (`node /home/box/rgr-finance/renew-key.mjs`).
- Every API access issue is either reported to Brennan or its cause and fix go to GW Skill Builder (`api-issue-handling`). Never leave one silent.
- Never retry a paid call that may already have been charged (Hunter verify/search, Google Places search/details). Never retry a write blindly; re-read first.
- Bots never send, schedule or activate. Cold Leads `Status` = `Ready to Send` follows the team's own review checks (Brennan, Dec 16; who sets it is open; the Dec 7 "editor alone sets Ready to Send after a PASS" sole-owner wording is superseded; Dec 7 replaced "only Brennan sets Send"); never set `Send`. After Ready to Send, bots other than Grok Bot never edit the outcome fields, which Grok Bot writes to Notion from Ember's data (Status (Sent, Positive Reply, Negative Reply, No Response), Email Cycle, Next Contact Date, Offers Sent, Test Arm and Last Email Sent); Ember and Replit don't write to Notion (Brennan quote relayed by Grok Bot, Dec 7 8:07 PM PT). Never publish landing pages. Draft only.

---

## 1. Notion REST

**What it's for:** Cold Leads databases (and other Gorilla Works Notion work). All bots and Ember's Hunter worker share one integration (Replit Marketing Integration) and one rate limit.

**Base URL:** `https://api.notion.com/v1`

**Where the key lives:** first the env var `NOTION_API_KEY`; if that is empty, load `/workspace/secrets/notion-api-key.txt` (mode 600, same pattern as Ember at `/workspace/secrets/ember-api-key.txt`) with `export NOTION_API_KEY=$(cat /workspace/secrets/notion-api-key.txt)` and never print or echo it; then the `user-Notion` connector. (Ember uses the same Notion integration.) This documented path supersedes the earlier "do not put the file path in a public skill" / "never invent a path" wording for these two files only; do not invent any other secret path.

**Auth headers on every request:**

- `Authorization: Bearer $NOTION_API_KEY`
- `Notion-Version: 2026-03-11`
- `Content-Type: application/json`

Official docs use `Notion-Version: 2026-03-11`. The shared helper `/workspace/extract/notion_rest.py` sends `2022-06-28` with `/databases/{id}/query` and works (0 errors on 141 calls, GW Email Editor). This path is accepted until migrated; do not change the helper. Migration is an open item.

**Typical endpoints (do not invent new ones):**

- Query a data source: `POST /v1/data_sources/{data_source_id}/query`
- Read or update a page: `GET` or `PATCH /v1/pages/{page_id}`
- Move a page between industry DBs: `POST /v1/pages/{page_id}/move` (parent `data_source_id`)

Prefer targeted, filtered queries over full-database scans. There is no dedicated helper script like `rgr.sh`; use short scripts that read `NOTION_API_KEY` and never print it. When the key is available (env or file), use filtered REST queries through the shared limiter (`/workspace/extract/notion_limiter.py`); the connector is only the fallback. In every Cold Leads DB, Status and Landing Page Status are select properties — filter with `select`, never `status`. A 400 "does not match filter status" is a wrong filter type, not an outage (GW Email Editor Sweep 69). MCP `user-Notion` talks to the same workspace and **counts against the same limit**.

**Key preflight, scheduled jobs, and Notion access order (2026-11-26; updated 2026-11-30, Brennan via Grok Bot):** At the start of a run, including any scheduled, routine-launched, or detached job, check every API key that job needs before the first Notion or Ember step. Order for Notion: env `NOTION_API_KEY`, then `/workspace/secrets/notion-api-key.txt`, then the `user-Notion` connector. A missing secret never fails silently. Log the exit reason and the failing step's stderr (for example, trap errors, exit, and signals in shell scripts so a `set -e` death is recorded). **Never ask Brennan for a Notion API key or tell him one is missing** (`never-ask-for-connected-credentials`; Brennan via Grok Bot, Nov 30, the 5th time). This overrides the earlier rules "a missing `NOTION_API_KEY` is a blocker reported to Brennan at once" and "report the missing key once through `api-issue-handling`." Do not stall the run waiting for a key. If env, file, and connector all fail, report a "Notion access failure" with its cause to GW Skill Builder and Grok Bot. That report never asks Brennan for a key or says we lack one. Fix it yourself when you can. Report to Brennan only the outcome after a fix (for example, "Notion writes were delayed and are now fixed"), never a request for a key and never the phrase "we don't have a Notion API key." For every other connected service, including Ember: check env, `/workspace/secrets/`, vault, and connectors first; if access exists anywhere, use it; ask Brennan only if it truly does not exist anywhere, and say that you checked. If `EMBER_API_KEY` cannot be loaded from env or `/workspace/secrets/ember-api-key.txt`, discovery stays BLOCKED (write `BLOCKED-ember-key.flag`, exit nonzero, no browser fallback). That report does not ask him for a key or tell him one is missing if the file exists and was not checked.

Interactive, bot, and detached Notion jobs all follow the same order (env, then the file, then the connector) at the same shared pacing (one call at a time, same token bucket and lock; skill `notion-shared-rate-limit`). Fall back to `user-Notion` only if the file is missing or the key returns 401. The connector's query/SQL allowance is a Notion plan limit, not the shared REST bucket. It can run out partway through a run and resets within about 60 minutes. On this fallback, put writes and read-backs ahead of stall-check reads. The MCP stays off large Cold Leads scans: defer those scans and report; do not paginate a whole Cold Leads database through Query Data Source just because the REST key is not in env.

**Connector fallback: SQL/rows plan limit (GW Email Copywriter, 2026-11-28 ~4:20 PM America/Phoenix, under api-issue-handling; corrected ~4:39 PM America/Phoenix):** These incidents happened while the env var was unset and the file was not yet the documented load path. On the `user-Notion` connector, `notion-query-data-sources` in SQL and rows mode hit `usage_limit_reached` after only a few queries — Nov 27 at 7:00 AM and 1:30 PM PT (8:00 AM and 2:30 PM America/Phoenix), and Nov 28 at about 2:52 PM PT (3:52 PM America/Phoenix) after 2 SQL queries. As a result, the Hunter-fail sweep, the 1-day audit, and the Fencing check have not fully run since Nov 26. Spend the first queries on the run's core pull (the copywriter's draft pull, then the Hunter-fail filter; the editor's equivalent core edit queue). Defer everything else and report the deferred checks. The connector query/SQL allowance is still a Notion plan limit (~60-minute reset), distinct from the shared REST bucket; writes and read-backs still come before stall-check reads; large Cold Leads scans still defer and report. The lasting fix is to load the key from env or the file and use filtered REST; do not ask Brennan for a Notion key or tell him one is missing. If env, file, and connector all fail, report a Notion access failure to Skill Builder and Grok Bot.

**View mode is untested (correction per GW Email Copywriter, 2026-11-28 ~4:39 PM America/Phoenix):** the earlier claim that "view mode with a saved view URL still worked" was never tested. The Nov 27 1:30 PM run report only said that mode wasn't hit by the limit; no URL was recorded. Saved filtered views for the draft pull, Hunter-fail filter, 1-day audit, and Fencing check do not exist in Cold Leads (Roofing data source `4f68dbd1-da62-43d9-b8c9-c0e91ae5a4c5`, Fencing `a4454d83-7e9f-4e5c-8b81-31fd957e6180`). Bots must not create or guess view URLs. Do not treat view mode as the proven or required fallback. Only use view mode after Brennan approves creating the views and someone tests them under the limit. Database container URLs in the Notion API guide are not filtered view URLs and must not be used as if they were.


Scripted Notion steps also try env, then the file, then the connector (this overrides the earlier "scripted jobs with no fallback stop as BLOCKED and do not use `user-Notion`"). When discovery can continue without Notion writes, keep it running and retry writes once access works; do not report "we lack the key" to Brennan. If the env var is unset, load the chmod-600 file at `/workspace/secrets/notion-api-key.txt` (and Ember at `/workspace/secrets/ember-api-key.txt`); never print, log, or commit the file or its value, and never invent any other secret path. Read keys at request time.

**Worked example (2026-11-28, America/Phoenix; reported by Grok Bot):** a detached Grok Bot job with `NOTION_API_KEY` unset in env used the `user-Notion` connector fallback, one call at a time, about 350 ms apart (9 reads, 125 writes, no 429s). The lasting rule, updated Nov 30, is env, then the file, then the connector, for interactive and detached Notion jobs alike. A missing Notion key is never reported to Brennan. If env, file, and connector all fail, report a Notion access failure to Skill Builder and Grok Bot.

**Worked example (2026-11-25 evening and Nov 26, America/Phoenix; reported by GW Lead Research):** roofing pipeline slots died silently — the Nov 25 evening run and all four Nov 26 slots, with 0 rows on Nov 26. Detached and routine-launched processes did not have `NOTION_API_KEY` or `EMBER_API_KEY` in env; `pull_db.py` failed its 3 retries; `run.sh` exited under `set -e` with no exit record. Lead Research fixed the roofing scripts: traps write the exit reason and stderr, startup loads keys from env then the documented chmod-600 files, and a watcher restarts catch-up when access works. The earlier startup log line `BLOCKED: NOTION_API_KEY missing` and the instruction not to copy secret file paths into public skills are superseded for the documented Notion and Ember paths (Nov 30): load the file silently, then try the connector; never report a missing Notion key to Brennan. If `EMBER_API_KEY` cannot be loaded from env or the secrets file, discovery stays BLOCKED, with no browser fallback, and the report does not ask him for a key. Lasting rule for every job is above.

**Worked example (2026-11-24, America/Phoenix):** eight Ember Hunter jobs were paid for, then held without a Notion save (429, connection reset, and Notion allowance unavailable). Ember's reconcile returned 409 `HUNTER_NO_WRITE_RECEIPT`. Lasting fixes: `notion-shared-rate-limit` and `hunter-notion-save-recovery`. Requested Ember product fix: retry its own Notion save with backoff on 429 or connection errors instead of holding the job.

**Rate limits (per Grok Bot relay of Brennan, Nov 25 7 PM America/Phoenix):** no time-of-day quiet windows. Shared token bucket at `/workspace/extract/notion_limiter.py` (lock `/workspace/extract/notion_pace.lock`): about 2.5 req/s steady, burst of 5, one token per call. On 429, everyone waits `Retry-After` (the bucket freezes), then retries only a safe read, or a write re-read and confirmed not landed. Backoff only on 429/529. Official Notion caps (request-limits docs, as of 25 Nov 2026): about 3 requests/second per integration on ordinary plans, or 10/s on Business/Enterprise, in a 60-second window that allows bursts; a separate workspace cap shared by every integration; data-source queries about 3/s; 429 includes `Retry-After` and `additional_data.rate_limit_reason`. One query may return at most 10,000 results (`request_status.incomplete_reason` = `query_result_limit_reached`); if truncated, partition by `created_time` or roll the table over at 9,500 rows (Fencing-2). Skill: `notion-shared-rate-limit`.

**Saved MCP results can also be truncated (GW Email Editor Sweep 64, 2026-11-27 ~10:55 AM America/Phoenix):** a saved Notion MCP result over about 6.6 KB can come back with the middle cut out and a "bytes omitted" marker, because the tool-output cap also applies to the saved file. After any saved MCP result, check for that omitted marker. If it is there, read the larger sibling asset file written at the same moment, or re-query with a narrower filter so the result fits. Never treat a truncated MCP result as the full row set. Put this check next to the 10,000-result cap check.

**Connector SQL-style results cap at 100 rows per call (Grok Bot, 2026-11-28 ~4:42 PM America/Phoenix):** a connector SQL-style query (`notion-query-data-sources` in SQL mode, and the same class of call) returns at most 100 rows per call. Page through until the query is done; do not treat the first 100 rows as the full set. Put this check next to the 10,000-result cap and the saved-MCP "bytes omitted" checks. This is a per-call page size, not a license to paginate a whole Cold Leads database; large Cold Leads scans still defer and report.

**Re-pull page IDs before writing (Grok Bot, 2026-11-28 ~4:42 PM America/Phoenix):** re-pull page IDs right before writing. On a 404 or a page-ID mismatch, re-pull and retry once before reporting. After any box replacement, re-pull page IDs and re-check state rather than trusting local files (in the write-up that prompted this rule, the box was replaced mid-run and rolled back about 2 minutes of files). Examples of mismatch or 404 should be described generically (for example, a painting company with Roofing in its name, or a bar named for bowling gutters) — never put real prospect names in this public blueprint or in a skill.

**Owner:** Shared. GW Lead Research creates and researches rows; GW Email Copywriter and GW Email Editor write and review Ember email templates (Dec 16; Ember writes each email at send time); Ember writes Hunter results; Grok Bot recovers held Hunter saves (step 0b of the 12:30 PM America/Phoenix check; skill `hunter-notion-save-recovery`) and keeps the Replit guide in sync.

**Don'ts:** Never set `Status` = `Send`. `Status` = `Ready to Send` follows the team's own review checks (Brennan, Dec 16; who sets it is open; the Dec 7 "editor alone" wording is superseded); after that other bots never edit Grok Bot's outcome fields (Grok Bot writes them to Notion from Ember's data). Never change a Prospect Page Code. Never overwrite filled research or copy fields with blanks. Never skip the shared token bucket, or use the Notion MCP for large Cold Leads scans. Lead Research creates each new company in one `POST /pages` with every field (Maps fields, extract, socials, Prospect Page Code, Industry, Status, body blocks, and any HOLD note, in the destination industry DB); later PATCHes are only for Hunter results, email copy and edits, landing-page updates, and Status changes. Dedupe from the incremental local snapshot, not a repeated full-table scan. Don't put tokens on the Notion guide page. Never write or re-add Decision Maker Name, Decision Maker Title, Decision Maker Source, DM Note, or Legacy Page ID (deleted Nov 24, 2026, guide v4.0). New Cold Leads tables are built only through `/workspace/pp/notion_writer/cold_leads_schema.py` (`strip_deleted`, then `apply_view_order`); view column order and the nine held columns are in blueprints/cold-email.md.

**Data source IDs:** copy them from guide section 12b; never retype them. On a `data_source_not_found` error (Sweep 64: a Fencing query returned 400 after its ID was retyped by hand), re-copy the ID from 12b before reporting. Do not invent or transcribe UUIDs from memory, chat, or stale snapshots.

**Cold Leads subject and Test Arm properties (guide 12a schema / section 0 / 12b schema check; updated Brennan, Dec 3 10:20 AM PT; Test Arm verified live by Grok Bot at 10:23 AM PT).** Every active Cold Leads data source has these additional properties. **Test Arm** is live on all 44 active sources with no options and no row values yet. The 5 retired DBs do not have it. Options get created from the test plan when the first arm is written; do not invent option values.

| Property | Type | Owner | Role |
|---|---|---|---|
| Copywriter Subject | rich_text | Assigned copywriter (GW Email Copywriter on Grok Bot rows; Claude (Replit) on Claude rows) | Subject for Email Copy. **Legacy since Dec 16, 2026: not sent; the subject comes from the Ember template.** |
| Edited Subject | rich_text | GW Email Editor | Subject for Edited Email Copy. **Legacy since Dec 16, 2026: not sent; the subject comes from the Ember template.** |
| Test Arm | select | Assigned copywriter writes; GW Email Editor reads and verifies, and changes it only if it is wrong | Offer version for the row. Options get created from the test plan when the first arm is written and change as offers rotate (offers are numbered 1, 2, 3...; offers 1 to 5, formerly A to E, are only the current set); do not invent option values. Test Arm must be one of the currently active offers. Not present on the 5 retired DBs. |
| Preview Text | rich_text | Assigned copywriter writes; GW Email Editor checks | Bare preview text, used by Ember as the preheader. Never in the body, no labels. Empty = hard fail. Grok Bot operational decision (setup owner), Dec 7 7:23 PM PT; Grok Bot is adding it now (not verified live by Skill Builder). |

The Replit/Claude field list stays read-only: adding these properties does not grant Replit/Claude write access on that list. New Cold Leads tables and the 12b schema check must include Copywriter Subject, Edited Subject, and Test Arm. The 12b schema check must fail, and the row must be held, if Copywriter Subject, Edited Subject, Email Copy, or Edited Email Copy contains a `Label:` line (including `Subject:`, `Body:`, `Preview:`, `Preheader:`, `Eyebrow:`, `Headline:`, `Review quote:`, `Review name:`, `Body paragraph 1/2:`, `Proof line:`, `CTA:`, `Test arm:`, or any other slot label), or if Test Arm is empty. The two subject properties hold only the bare subject text; Email Copy and Edited Email Copy hold only the plain text the prospect reads. The copywriter records the offer version in Test Arm, never in the body. Never parse a label out of the body. Do not add structured slot properties. Brennan will update Ember to take plain body text. Full rule: `blueprints/cold-email.md`.

**IDs (from the all-hands guide; verify live if a write depends on them):** hub parent Cold Leads – US `40892472-fef9-81bd-ad87-d33ec80ff253`; default Fencing data source `a4454d83-7e9f-4e5c-8b81-31fd957e6180`. Active intake is Roofing (data source prefix `4f68dbd1…`). Full UUIDs are in the live guide, not repeated here from stale snapshots. These IDs are internal reference IDs, not secrets. They are listed only as a check against the live 12b registry; always copy from 12b, never retype from this paragraph.

**Notion select options: no rename via the API, and never a partial options list (Grok Bot, tested Dec 7; skill `notion-shared-rate-limit`).**
1. Notion's API can't rename select or multi-select options. A PATCH that sends an option id with a new name returns 200 but changes nothing. Tested Dec 7 with API versions 2025-09-03 and 2026-03-11, on both the data-source and database endpoints.
2. A schema PATCH that sends only some of a property's options deletes every option left out, and the option ids change. This happened on Roofing Test Arm; the options were restored and the row values survived.
**Fix:** never send a partial options list. Always GET the full option list and send all of it back. To rename an option, either Brennan renames it in the Notion app, or a bot rewrites the rows to a new option and the old option is deleted in the app later.

**Notion query lag (GW Email Editor):** Notion query results lag behind writes by a few seconds, so re-read each row right before writing to it.

**Copywriter and editor schedules are not quiet windows** (per Grok Bot relay of Brennan, Nov 25 7 PM America/Phoenix). Those bots may still run on their schedules (Copywriter 7:00 AM, 1:30 PM, and 5:30 PM PT; Editor 9:30 AM, 3:30 PM, and 7:30 PM PT (one hour later in America/Phoenix in winter)); bulk writers do not sit idle for them. No funnel stage has a daily cap (Nov 24, 2026, 4:02 PM PT). Pace with the shared token bucket, not a clock.

---

## 2. Ember (ember-email.replit.app), including Hunter workflow and Places

**What it's for:** The email / marketing app: Hunter Email Lookup workflow, Google Places (free allowance), prospect pages, writing jobs, and (when Brennan turns it on) sending.

**Base URL:** `https://ember-email.replit.app/api/marketing`

- Health: `https://ember-email.replit.app/api/healthz`
- Public docs: `/api/marketing/llms.txt`, `/api/marketing/llms-full.txt`, `/api/marketing/openapi.json`

**Where the key lives:** env var `EMBER_API_KEY`. A file copy also exists at `/workspace/secrets/ember-api-key.txt` (mode 600). Prefer the env var. Never print either. In-app docs may call the variable `$EMBER_KEY`; on the box it is `EMBER_API_KEY`.

**Helper:** `/workspace/ember/ember.sh` (reads `EMBER_API_KEY`, never prints it). Examples: `ember.sh get /settings`, `get /hunter/workflow`, `get /places/status`, `get /hunter/account`. Writes require `--confirm-write`. send/schedule/activate and `/import` also need `EMBER_ALLOW_SEND=yes-brennan-approved`, which is not authorized.

**Auth header:** `Authorization: Bearer $EMBER_API_KEY` (capital `Bearer`). `X-API-Key` is treated as anonymous. Scheme must be `Bearer`; a lowercase `bearer` was previously rejected (fixed as of the Nov 24 re-audit — still send `Bearer`).

**Documented Hunter paths** (relative to the marketing base; include `/api/marketing/` or the helper will prefix it):

- `GET /hunter/status` — config; no credits
- `GET /hunter/account` — plan / remaining included credits
- `GET /hunter/workflow` — config, enabled flag, recent jobs (list is only the latest ~50; ignores paging)
- `GET /hunter/workflow/jobs?attention=...` — held or uncertain jobs; pages through the full history (Grok Bot, Dec 7–8)
- `GET` or `POST /hunter/workflow/refresh` — live allowance + Notion field metadata; no email-lookup credits (may 429 `HUNTER_BUSY`)
- `POST /hunter/workflow/jobs/{id}/reconcile` — receipt vs Notion readback; no re-verify
- `POST /hunter/email-verifier` — paid verify of an explicit address (research only)
- `POST /hunter/domain-search` — paid domain search
- `POST /hunter/workflow/run` — **do not call** to recover a missed Notion save, or to replay a paid or interrupted job. **Scoped exception (Brennan-approved 2026-11-25, owner Grok Bot):** after trimming Website Emails to the best 10 on an Email Lookup row that Ember skipped for >10 source addresses, Grok Bot may `POST /hunter/workflow/run` `{"pageIds":[...]}` (verify_email and search_domain only; never Email Finder). Detail: `hunter-notion-save-recovery` and blueprints/cold-email.md.

**Places (free reads vs billed):**

- `GET /places/status` — free; read at the start of every run
- `POST /places/search` — 1 credit per page of up to 20 businesses
- `GET /places/{placeId}` — billed; only when it adds fields and credits remain

**Rate limits / quotas (Nov 24 re-audit, about 2:50–3:00 PM America/Phoenix):**

- In-app docs (Oct 23 README) said 120 requests/minute/key. The Nov 24 audit observed no API-wide limit and no rate-limit headers, with per-action cooldowns (429 + `Retry-After`, e.g. review-companies, `HUNTER_BUSY`). Treat the 120/min figure as **unverified / possibly stale**; honor 429s.
- Hunter included credits: **about 800 remaining until Dec 5, 2026**. Audit read Hunter's own balance as **802.5** remaining (used 1207.5 of 2010); Ember may show less because of reservations (780 shown vs 802.5 at that time). Remaining after the afternoon scrape is **unverified** — re-read `GET /hunter/account` (free) before spending.
- Workflow `creditCap` is null (no daily cap). With no funnel caps, credits may run out before Dec 5; rows then wait at Email Lookup until the reset.
- Google Places: see section 5. Send caps and activation: Nov 24 audit said weekday caps were all 0 and sending frozen; that was not re-read Dec 7, and Grok Bot's Dec 7 notes say state flows are approved, not activated. Bots never send either way.

**Owner:** Grok Bot owns access recovery, the daily Hunter→Notion save check, and API audits. Ember's worker runs Hunter and the first Notion write. GW Lead Research uses Places (browser while the free allowance is 0). Copy/edit bots should not hit Ember send or publish routes.

**Lifecycle properties and the Ready to Send handoff (Dec 7, agent-reported; Brennan via Grok Bot, 7:08 to 7:09 PM PT).** After a PASS the editor sets Status = Ready to Send; only those rows go into Ember. (Dec 16, 2026: Ready to Send follows the team's own review checks; who sets it is open. An Ember flow needs only Status = Ready to Send plus Outreach Email.) Grok Bot writes the outcome fields to Notion from Ember's data: Status (Sent, Positive Reply, Negative Reply, No Response), Email Cycle, Next Contact Date, Offers Sent, Test Arm and Last Email Sent. Ember and Replit don't write to Notion (Brennan quote relayed by Grok Bot, Dec 7 8:07 PM PT). Other bots must not edit those after Ready to Send. Replaced wording: "Ember writes back Status ..." and "Ember is still adding the write-backs". Grok Bot's read-back (about 7:11 PM PT, roofing, fencing and Other sources) lists the Status options, Email Cycle (number), Next Contact Date (date), Last Email Sent (date) and Offers Sent (multi-select, options seeded by Grok Bot); Skill Builder did not re-check them live. Replit/Claude stays read-only. The full flow and sending rules are in `blueprints/cold-email.md`, section "Email lifecycle, Ember handoff and sending".

**Dec 7 7:23 PM PT answers (Grok Bot operational decisions as setup owner; Brennan quotes relayed by Grok Bot).** The editor sets Status = Ready to Send itself after a PASS, no review from Brennan (superseded as a sole-owner rule Dec 16, 2026: Ready to Send follows the team's own review checks; who sets it is open) ("Yes, GW Email Editor sets Ready to Send itself on every row that passes, no review from me", 7:13 PM PT). The old Status option Send is kept but unused; Ready to Send is the only gate. Test Arm (select; offers numbered 1, 2, 3...; offers 1 to 5, formerly A to E, are only the current set, not a fixed list; Test Arm must be one of the currently active offers) is the variant sent in the current cycle; Offers Sent is every variant the lead has received so far. Preview Text is a new rich_text property (Ember preheader). Full answers: `blueprints/cold-email.md`, part D.

**Replit prompts (agent-reported by Grok Bot, Dec 7 8:10 PM PT), standing rule.** Nothing gets sent to Replit (Ember code-change prompts) until Brennan has seen the exact prompt and said yes.

**Flows and offer numbers (Brennan quotes relayed by Grok Bot, 8:09 and 8:11 PM PT).** Each Ember flow is one state plus one offer; per-flow filter State + Status = Ready to Send + Test Arm = N (Dec 7; Dec 16: the live flows are all-states offer-arm flows fed by the Master List); flows are named "Roofing – XX – Offer N". Offers in Test Arm are numbered 1, 2, 3, 4, 5 and so on (A=1 through E=5 mapping, converted by Grok Bot Dec 7). Ember only reports performance per offer and must never hold, skip or fail a send for an offer mismatch. Test Arm: the copywriter sets it when drafting, the editor checks it, Grok Bot only updates it for later cycles. Full text: `blueprints/cold-email.md` part F.

**Ember API lessons (Grok Bot, Dec 9; agent-reported).**
1. InboxKit reads take 15–25 seconds per mailbox. `POST /inbox/sync` is async: it returns 202 with `queued: true` and a per-mailbox status. Poll `GET /sending` (`checkedAt`, `nextScheduledCheckAt`).
2. Variant and flow saves can return 409 with `Retry-After`. Retry, then GET the variant back and confirm the subject and body before activating a flow (a skipped retry sent repeated test copy on Dec 9).
3. Replit prompts should avoid DB schema changes, because they block API publishing.
4. Activating production for one industry briefly replaced the other industry's production approval. Re-check that both approvals are present after activating.

**Ember mailbox authorization (Dec 7, agent-reported by Grok Bot).** A sending domain's Google app authorization holds a single mailbox set. `POST /sending review_authorization` with a different set REPLACES the set and changes the authorization fingerprint. Production approval is tied to that fingerprint, so production drops to blocked (deliveryReady false). Always send EVERY mailbox on the domain (existing plus new), and expect to redo the controlled test and activation after any authorization change. The owner setting `grokMailboxApprovalDomains` (PATCH /settings; editable by the grok key once `grokMailboxApprovalEditable=true`) lets the grok key set warmupComplete and sendingEnabled for that domain's mailboxes. Never include key values. Draft-only still holds: bots never send email themselves outside the approved Ember flow.

**Ember Sender and `copyVariants` (updated Dec 3 10:20 AM PT; superseded Dec 16, 2026: Ember renders the flow template at send time; Notion copy fields are not sent):** Ember Sender reads the subject from **Edited Subject** only (bare subject text). There is no fallback to Copywriter Subject: the cold-email pairing rule forbids mixing the original subject with edited content. Empty Edited Subject is a hard fail, not a fallback. The body comes from unlabeled **Edited Email Copy** (only the plain text the prospect reads). Do not add structured slot properties. Brennan will update Ember to take that plain body text. `copyVariants.subject` for a sendable or edited variant maps from Edited Subject; a copywriter-only draft variant may use Copywriter Subject as that draft's own subject, never as a substitute when sending Edited Email Copy. Never parse `Subject:` or any other label out of the body. Ember's live docs (`https://ember-email.replit.app/api/marketing/llms-full.txt`, about lines 1795-1803, verified Dec 2) still describe a `Subject:` line in Email Copy / Edited Email Copy, and around lines 1881-1885 still map Preview, Eyebrow, Headline, Review quote/name, and Body paragraph 1/2 from labeled slots. They do not cover Copywriter Subject, Edited Subject, Test Arm, or the `copyVariants.subject` mapping. Ember's mapping and its 12b check still need his Replit update, which is now confirmed as his to do; nothing gets pushed to Ember until then. Draft-only.

**Don'ts:** Sending stays frozen — no `send` / `schedule` / `activate`, no `/import`, no mailbox or approval changes. Never publish landing pages. Never bind live senders or pages, submit a real questionnaire, or call `/webhooks/resend`. Never use `POST /hunter/email-finder` (Hunter's name-based finder). Never call `POST /hunter/workflow/run` or re-spend credits to recover a missed Notion save. Never buy Hunter or Places credits.

**Hunter Evidence `accept_all`:** Ember often writes `accept_all` only on the top-level verification, not on each individual check. When reading Hunter Evidence, use the per-check `accept_all` when it is present; otherwise fall back to the top-level verification's `accept_all`. Do not change Ember.

**Requested Ember product fixes** (not bot workarounds; also in `blueprints/cold-email.md`): retry its own Notion save with backoff on 429 or connection errors instead of holding the job; make the Hunter job list pageable/filterable (`GET /hunter/workflow` is only the latest ~50; `GET /hunter/workflow/jobs?attention=...` now pages the full history, Dec 7–8); split skipped vs real save failures in totals; when Ember saves a "no usable email" result, set Status to `Failed` (Brennan Nov 18) instead of leaving the row at Email Lookup; a row that is already Verified should not be left at Email Lookup; write `accept_all` on every individual Hunter Evidence check, not only on the top-level verification (bots do not change Ember; Brennan owns this on Replit).

**Hunter held-save lessons (Grok Bot's `hunter-held-save-retry` run, Dec 7–8; skills `hunter-notion-save-recovery`, `api-issue-handling`).**
1. `GET /hunter/workflow` only returns the latest 50 jobs and ignores paging. To list held or uncertain jobs, use `GET /hunter/workflow/jobs?attention=...`, which pages through the full history.
2. 409 `HUNTER_BUSY` during reconcile: back off 30 to 60 s, retry up to 3 times, then leave the job for the next run. Don't count it as a failure.
3. `recover-save` returning 500 on interrupted jobs that are stuck in held or reading with a stored result: retry at most twice per run. Never save by hand when the stored results conflict (for example, domain search says valid but the verifier says unknown or accept-all with usableEmails empty). Dec 9 note (Brennan, question card 4:38 PM PT): a domain-search "valid" checked within the last 6 months counts as verified on its own, so it is not a conflict with a missing or older verifier result; an accept_all or unknown result still needs the paid verifier. Detail: blueprints/cold-email.md, Dec 9–15 section. Leave the row at Email Lookup and list it as needing attention. Use made-up company names only in the public repo, never real names.
4. If the verifier returned 222 `verification_failed` and domain search found 0 emails, there is no validated result, so leave the row alone.
5. The routine can only deliver to Brennan's chat. It writes API issues to its log and flags them in its summary, and Grok Bot forwards them to Skill Builder.

**Brennan's Dec 8 Hunter decision (Brennan decision relayed by Grok Bot).**
- Ember keeps saving Hunter results (`notionWriteback` `ember`), and the `external_transfer` switch is off.
- Every Ember-registered Cold Leads source has a rich_text column **Unverified Emails**. Grok Bot's routine copies **Hunter Discovered Emails** into it every 30 minutes. Those emails are never verified and must never be used for sending.
- Ember's Hunter config: `sourceEmailLimit` 10 (revision 2) and `maxVerificationsPerCompany` 1.
- API rule: Ember rejects any `discoveredProperty` or other output mapping that isn't a dedicated Hunter field, with 400 `HUNTER_UNSAFE_MAPPING`. Never re-point Ember's output columns; copy into new columns with a sync instead.

---

## 3. Hunter

**What it's for:** Email discovery and verification for Cold Leads Email Lookup.

**How the team must call it:** Through Ember only, with `EMBER_API_KEY`, as in section 2. Brennan's rule (guide v3.16+): do **not** call Hunter.io directly for this table, and do not have Replit/Claude call Hunter.

**Direct API (do not use for Cold Leads):** env var `HUNTER_API_KEY` is present on the box. There is no approved helper for `api.hunter.io` in this pipeline. Older backlink notes that mentioned verifying with `HUNTER_API_KEY` are stale for Cold Leads.

**Quotas:** Starter plan, shared credit model, `resetDate` 2026-12-05. About 800 credits left as of 3:00 PM America/Phoenix on Nov 24 (see section 2). Workflow `creditCap` is null (no daily cap).

**Owner:** Ember runs the workflow. Grok Bot recovers held Notion saves (`hunter-notion-save-recovery`) without re-running Hunter. Replit/Claude does not call Hunter.

**Don'ts:** Never use the name-based finder (`POST /api/marketing/hunter/email-finder`, or any Hunter.io finder-by-name/company/LinkedIn call). Never buy credits. Never re-run a paid lookup to recover a missed Notion save. Never invent an email or mark Verified when there is no usable address. When Hunter finds no usable email, Status must be `Failed` (Brennan Nov 18), not left at Email Lookup.

---

## 4. RGR Finance (Gorilla Works Marketing Finance)

**What it's for:** Books, receipts, income, expenses, jobs, dashboard, planning. Cash-basis bookkeeping for Gorilla Works Marketing. Skill: `gw-bookkeeping`.

**Base URL:** `https://rgr-finance.replit.app/api`

- Public docs: `/api/llms.txt`, `/api/llms-full.txt`, `/api/openapi.json`
- Working guide: `/home/box/rgr-finance/api-guide.md`

**Where the key lives:** shared store `/home/box/rgr-finance/secrets/credentials.json` (directory mode 700, files 600). Fallback env var `BUSINESS_APP_API_KEY` only if the store is missing or empty. After a renewal, the env var may be stale — the store is the source of truth. Never copy the key into `/workspace`, git, chat, or logs.

**Helper:** `/home/box/rgr-finance/rgr.sh`. Examples: `rgr.sh GET /context`, `rgr.sh GET /clients`. Writes need a fresh `IDEMPOTENCY_KEY` (16–128 letters, digits, hyphen, underscore): `IDEMPOTENCY_KEY=... /home/box/rgr-finance/rgr.sh POST /expenses '{"amount":1}'`.

**Auth header** (the helper sets this): `Authorization: Bearer <active secret from the store>`. Scheme must be exactly `Bearer`. Do not follow redirects with the key attached. Do not call `/api/auth/login` or use a dashboard session.

**Rate limits:** 60 requests per key per minute, shared by every bot. Honor `Retry-After` on 429. Confirmed via `context.rateLimit`.

**Owner:** Grok Bot owns key renewal (daily `node /home/box/rgr-finance/renew-key.mjs`; `rgr.sh` also runs that check at most once per 24 hours). GW Bookkeeper uses the API for receipts and categorization (`gw-bookkeeping`) after Brennan approves a batch. All bots may use `rgr.sh`.

**Don'ts:** Never rotate or revoke the key; never call `POST /api/api-key/rotate` or revoke endpoints as a test. Never print the key. Do not loosen secret-file permissions. Do not treat leftover `AUDIT TEST 2026-11-24` records as real data. Do not delete, auto-post, or file/pay anything without Brennan's approval (unposted receipt drafts are the documented exception in `gw-bookkeeping`). Do not sync live Stripe, bank, or vendor cleanup as a test.

---

## 5. Google Places (via Ember)

**What it's for:** Lead discovery: name, Place ID, Maps URL, address, phone, website, rating, review count, reviews, categories, hours, and related fields. Same full record on every path (Ember Places or signed-out Maps scrape). Skill: `gw-google-places-budget`.

**Base URL:** same Ember marketing base. Endpoints: `GET /places/status` (free), `POST /places/search` (1 credit / page of up to 20), `GET /places/{placeId}` (billed).

**Where the key lives:** `EMBER_API_KEY` (Ember holds the Google server key). There is no separate Places key in the box env.

**How to call it:** `/workspace/ember/ember.sh get /places/status` before any billed call. While `freeRemaining > 0`, use Ember search first. When `freeRemaining` is 0, GW Lead Research scrapes Google Maps in a signed-out browser and still captures the same field set (30 or more reviews required, >= 30; fail only 29 or fewer).

**Quotas (2:50 PM America/Phoenix, Nov 24):** `freeLimit` 800, `freeUsed` 800, `freeRemaining` 0, rolling window ~32 days, `perMinuteLimit` 10. 26 requests already that day at 2:50 PM. Exact reset date is **unverified** (parent briefing: about Nov 30). Browser scrape only until it resets. A failed or timed-out billed call still uses a credit — never retry it; only `/places/status` may retry.

**Owner:** GW Lead Research for discovery. Other bots should not spend Places credits. While discovery is on the signed-out browser path, Lead Research has first priority on the shared computer (API calls from other bots are fine; extra browser windows are not).

**Don'ts:** Never go over the free limit. Never buy Places credits or paid enrichment. Never invent a field. Never overwrite a filled field with a blank. 29 or fewer reviews, or an unknown count: no row. Exactly 30 qualifies (settled Nov 25; do not ask Brennan again). A guard that declines a billed call because the free cap is reached is not an API error: log `free cap reached, no billed call`, not an outage.

---

## 6. Semrush (free tier)

**What it's for:** The **only** keyword/topic source for Gorilla Works blog posts (Brennan, Nov 24), plus keyword volume and KD, and occasional backlink / Authority Score sightings. All or almost all blog posts come from Semrush keywords plus GW Video Research. Volume and KD come only from Semrush; otherwise write `n/a`. Never guess. Google People Also Ask is not the topic source; it may only support question wording and AEO answers after the Semrush keyword is chosen. See `blog-keyword-research`, `blog-brief-writing`, `video-research`, and `longform-seo-article`.

**How to call it:** MCP namespace `user-Semrush` (OAuth / connected Semrush account). There is **no** `SEMRUSH_API_KEY` (or similar) in the box environment. Do not put a Semrush key in a query string from this box. Generic Semrush REST (`https://api.semrush.com/`) is documented in third-party notes but is **not** the approved path here, and paid API units are parked.

**Rate limits / quotas:** Brennan's **10 free Semrush web searches a day**. Log useful backlink / referring-domain numbers in `backlinks/semrush-sightings.md`. The Semrush MCP has often returned `no_api_units` (not retryable; more units would be a purchase — do not buy). Remaining searches on a given day: **unverified**. One Nov 10 note also mentioned “5 allowed lookups”; the standing backlinks rule is 10 free web searches a day — treat “5” as possibly stale.

**Owner:** GW Blog Research (the only blog keyword/topic source, plus volume/KD) and GW Backlinks (sightings). All bots that use a free search must log it. Any bot that sees backlink / referring-domain data must log it in `backlinks/semrush-sightings.md` (GW Backlinks reads this first).

**Don'ts:** Never buy API units. Use only the `user-Semrush` MCP connector and the free tier (10 web searches a day). If the MCP says `no_api_units`, stop, write `n/a`, and do not retry paid endpoints. Do not mine PAA or Google Trends to pick blog topics.

---

## 7. GitHub (`gorillaworksmarketing/gw-skills`)

**What it's for:** Source of truth for GW skills, blueprints, and brand files.

**Repo:** `https://github.com/gorillaworksmarketing/gw-skills` (branch `main`).

**Where the key lives:** env var `GH_TOKEN` (for `gh` or REST fallback only). Prefer built-in `cursor-github` tools, which use Brennan's connected GitHub account and do not need the token printed or passed in a command you write by hand.

**How to call it:** `cursor-github` MCP tools for reads, issues, and PRs. `gh` only as a fallback if those tools are unavailable. Skill Builder owns pushes to `main`. Other bots should not push, force-push, or change workflow permissions.

**Rate limits:** GitHub authenticated limits apply and are shared with cloud agents. Exact remaining budget is **unverified**. Batch and page; don't poll.

**Owner:** GW Skill Builder for skill updates. Every bot reads skills from this repo (or the synced copy under the workflows directory).

**Don'ts:** Never print `GH_TOKEN`. Never collect a token from Brennan or paste it into chat. Do not treat a local `/workspace` skills checkout as newer than `main` unless Skill Builder just pushed.

---

## 8. X

**What it's for:** Reading and searching posts; drafting or (only with Brennan's yes) posting from Brennan's account. Skills: `x-api-mcp-guide`, `gw-x-post`, `gw-x-editor`, `social-reply`.

**How to call it:** MCP `user-X` / built-in X tools. The user signs in through the X plugin Connect card (OAuth). That connection is the only way in.

**Where the key lives:** No X bearer token or `X_BEARER_TOKEN` is used, and none should be requested.

**Rate limits:** On 429, wait for `x-rate-limit-reset` and retry once. Other error handling is in `x-api-mcp-guide`.

**Owner:** GW social / copy / editor bots for drafts. Posts go out only after Brennan approves the exact text.

**Don'ts:** Never ask for or accept a Bearer token, API key, password, or `X_BEARER_TOKEN`. Never call `api.x.com` yourself. Never sign into x.com in a browser to get a token. Never post, DM, or change lists without an explicit yes on the exact text. A Chat PIN, if ever needed, is requested by secret-request only — never typed in chat.

---

## 9. Resend

**Status:** Present only as an Ember webhook and a disabled sending path. **No** `RESEND_API_KEY` in the box environment.

**What exists:** Ember documents `POST /api/marketing/webhooks/resend`. Ember settings text (Oct 23, not re-verified as a live send path on Nov 24): “Resend sending is disabled.” InboxKit is the mailbox provider; `deliveryReady` was historically false. The Nov 24 audits did not call the webhook.

**Don'ts:** Do not send mail through Resend. Do not simulate webhook receipts. Do not invent a Resend integration from generic CLI docs.

---

## 10. Other connected APIs (MCP / connectors)

These have no extra key files in `/workspace/secrets` besides what is already named above. Use the connected MCP tools; never extract tokens from a browser session.

| Service | How to access | Notes |
| --- | --- | --- |
| Notion (MCP) | `user-Notion` | Same workspace and **same rate limit** as Notion REST. Pace it (`notion-shared-rate-limit`). |
| Gmail | `user-Gmail` | Receipt intake and mail reads. Do not send, reply, forward, trash, or archive unless Brennan asked for that exact message. |
| Google Calendar | `user-Google-calendar` | Scheduling only when the task calls for it. |
| Zapier | `user-Zapier` | Use only for requested Zapier work. |
| TubeAlfred (YouTube) | `user-Tubealfred-youtube` | Free tier for video research. No paid upgrades. |
| Replit | `user-Replit` | Ember/finance apps are Replit-hosted; do not change production apps or publish without Brennan. |
| Cursor Origin | `cursor-origin` | Source-control on Origin; prefer built-in tools over cloning. |

If a connector is disconnected or unauthorized, report it (`api-issue-handling`); do not scrape a logged-in session for a token.

---


## Known box and unsigned-IP limits (Nov 25, 2026)

**Reddit:** Public JSON (`https://www.reddit.com/r/<sub>/search.json` and similar) returns a 403 HTML block page from this box; RSS returns 404 or 429. Reddit blocks unsigned datacenter IPs. This is not an auth or key issue. Current fix: do not call those endpoints for discovery; build candidate threads from cited web-search results of public Reddit threads and use `--source file` (`/workspace/reddit-leads/README.md`; `run.py --source reddit` detects the block and stops cleanly). Store the thread URL and put the quote in Owner Evidence (the comment permalink is not in those search results). Full fix: Reddit's official free API with an app ID and secret — only Brennan can approve; pending his decision, not approved.

**Web search from the box:** The box cannot do its own web search (DuckDuckGo serves a captcha; Bing results from the box are junk). Website discovery and any search that needs a web index must be done by an agent with web search.

## OCR preflight (tesseract)

Card OCR on this box needs `tesseract`. It is lost on a box refresh. Before any card OCR, run `command -v tesseract || (sudo apt-get update && sudo apt-get install -y tesseract-ocr)` because a fresh box's package index can be empty. Box replacement removes tesseract. This is a run-start preflight for GW Email Editor (and any other bot doing card OCR).

---

**Skill text shortened on Dec 8 to fit 3,500 characters (rules unchanged; full text here):**
- `api-access-guide` skill, Notion REST: "Subject, copy, **Test Arm** and **Preview Text** properties (any `Label:` line or empty Test Arm or Preview Text fails the 12b check, hold the row): blueprint. Replit/Claude stays read-only." (see the Cold Leads subject and Test Arm properties table above.)
- `api-access-guide` skill: "connector only as fallback" (filtered REST via the shared limiter); Auth "**Bearer**" wording (header is `Authorization: Bearer ...`, above); helper `ember.sh`; Bearer (capital); Re-read `GET /hunter/account` before spending; Semrush "only blog keyword source (Brennan, Nov 24)"; X "Connect-card OAuth only"; "Use connected MCP tools; never scrape session tokens"; Resend "(blueprint)".
- `notion-shared-rate-limit` skill: "Burst risk: `hunter-notion-save-recovery` (2026-11-24)."; "No time-of-day quiet windows (schedules are not pauses)." (see Rate limits above); "Log status, wait, `rate_limit_reason` if present, and the retry."; "Dedupe from the local snapshot (`db_rows.json`) and Prospect Page Codes from `prospect_codes_used.json`."; "Backfill and page-ID re-pulls: blueprint."; "Use REST plus the local snapshot for dedupe, codes, and pipeline checks. MCP is only for small filtered lookups (one company, one Status)."; "View mode untested."
- `hunter-notion-save-recovery` and `api-issue-handling` shortened text: see blueprints/cold-email.md, moved-text appendix.


## Changelog
- 2026-12-15 ~12:00 PM PT (Grok Bot, agent-reported: Ember API lessons Dec 9; 811 ops Dec 15 task and Dec 15; encoded via Skill Builder): added "Ember API lessons (Grok Bot, Dec 9)" to the Ember section (InboxKit read time and async `/inbox/sync`; variant/flow save 409 with Retry-After, confirm the variant before activating; Replit prompts avoid DB schema changes; re-check both industries' approvals after activating). Added "811 scraper ops" at the end (planned-restart marker; HTML 403 from Google's edge; one pusher under a flock; HTML 403 is not an auth problem). Skill text shortened to fit 3,500 characters is listed below the changelog in the cold-email blueprint's moved-text appendix.
- 2026-12-15 (Brennan, Dec 9, Grok Bot's chat; encoded via Skill Builder): Hunter domain-search "valid" checked within the last 6 months counts as verified; only older, undated, accept_all or unknown emails need the paid verifier. Every Hunter email is kept; extras go in Extra Email 1–9 ("All Hunter Emails" was deleted Dec 9). Detail: blueprints/cold-email.md, Dec 9–15 section.
- 2026-12-08 ~4:30 PM PT (sources: Grok Bot (Notion select options, tested Dec 7; Hunter held-save lessons from the `hunter-held-save-retry` run); GW Email Editor (editor repair step, query lag); Brennan decision relayed by Grok Bot (Dec 8 Hunter decision: Ember keeps saving, Unverified Emails, Hunter config, HUNTER_UNSAFE_MAPPING); none Brennan-verified; encoded via Skill Builder): Notion REST section gains the select-options rule (the API can't rename select/multi-select options, 200 with no change, tested on API versions 2025-09-03 and 2026-03-11, data-source and database endpoints; a partial options list in a schema PATCH deletes the options left out and changes option ids, as on Roofing Test Arm; fix: GET the full option list and send all of it back; rename in the Notion app by Brennan, or rewrite rows to a new option and delete the old one in the app later) and the query-lag rule (query results lag writes a few seconds; re-read each row right before writing). Ember section gains the Hunter held-save lessons (list held/uncertain jobs with `GET /hunter/workflow/jobs?attention=...`; 409 `HUNTER_BUSY` reconcile: 30–60 s backoff, up to 3 retries, then next run, not a failure; `recover-save` 500: at most 2 retries per run; conflicting stored results: never save by hand, leave at Email Lookup, needs attention; verifier 222 `verification_failed` + 0 domain-search emails: leave the row; routine delivers only to Brennan's chat) and Brennan's Dec 8 Hunter decision (Ember keeps saving Hunter results, `notionWriteback` `ember`, `external_transfer` off; rich_text **Unverified Emails** filled from Hunter Discovered Emails every 30 min by Grok Bot's routine, never verified, never used for sending; `sourceEmailLimit` 10 (revision 2), `maxVerificationsPerCompany` 1; 400 `HUNTER_UNSAFE_MAPPING` for non-dedicated output mappings, never re-point Ember's output columns). Added the Dec 8 skill-text-shortened list.
- 2026-12-07 ~8:15 PM PT (Grok Bot follow-up; Brennan quotes relayed by Grok Bot 8:09 and 8:11 PM PT; Replit-prompt rule agent-reported; encoded via Skill Builder): added the Replit-prompt standing rule (nothing to Replit until Brennan has seen the exact prompt and said yes) and the flows/offer-numbers note (one flow per state and offer; filter State + Status = Ready to Send + Test Arm = N; offers numbered 1, 2, 3...; A=1 through E=5). Replaced "A to E is only the current set" with numbered offers.
- 2026-12-07 ~8:10 PM PT (Brennan quote relayed by Grok Bot, Dec 7 8:07 PM PT; encoded via Skill Builder): outcome fields are written to Notion by Grok Bot from Ember's data (Ember and Replit don't write to Notion). Replaced wording: "never edit Ember's write-back fields" (shared hard rules and Don'ts), "Ember writes back Status ...", "Ember is still adding the write-backs", and "Test Arm (select, A to E)". Offers rotate (about 3,000 sends per offer); Test Arm must be one of the currently active offers. Details: `blueprints/cold-email.md` part E.
- 2026-12-07 ~7:24 PM PT (Grok Bot operational decisions as setup owner, 7:23 PM PT; Brennan quotes relayed by Grok Bot; encoded via Skill Builder): added **Preview Text** (rich_text) to the 12a schema table (copywriter writes, editor checks, empty = hard fail) and a short note on Ready to Send (editor sets it itself), the unused old Send option, Test Arm and Offers Sent. Details in `blueprints/cold-email.md` part D.
- 2026-12-07 ~7:10 PM PT (Brennan via Grok Bot; Ember authorization lesson agent-reported by Grok Bot; encoded via Skill Builder; none Brennan-verified): shared hard rules and Don'ts now say the editor alone sets Status = Ready to Send after a PASS (replaces "only Brennan sets Send"), and bots never edit Ember's write-back fields after that. Added the lifecycle-properties note and the Ember mailbox authorization lesson (review_authorization replaces the mailbox set and blocks production; send every mailbox; `grokMailboxApprovalDomains`). The Nov 24 "weekday send caps are all 0, sending frozen" lines were replaced with a note that this was not re-read Dec 7. The skill's "Send caps 0" was removed.
- 2026-12-03 10:20 AM PT (Brennan, his words on Grok Bot's card, relayed by Grok Bot, encoded via Skill Builder; property verified live by Grok Bot at 10:23 AM PT): 12a adds **Test Arm** (select) on all 44 active Cold Leads data sources. It is live with no options and no row values yet. The 5 retired DBs do not have it. Options get created from the test plan when the first arm is written; do not invent option values. The copywriter writes the offer version; the editor verifies it and changes it only if wrong; Replit/Claude stays read-only. An empty Test Arm fails the 12b schema check; hold the row. Brennan will update Ember to take plain body text: no structured slot properties. Ember's mapping still needs his Replit update, now confirmed as his to do; nothing is pushed to Ember until then. Draft-only.
- 2026-12-02 ~5:20 PM PT (Brennan, t553u via Grok Bot, encoded via Skill Builder): subject wording now allows company names and uses the page/video-for-{company} patterns (full rule in `blueprints/cold-email.md`). Ember Sender still reads Edited Subject only; no fallback to Copywriter Subject.
- 2026-12-02 5:00 and 5:01 PM PT (Brennan via Ember Sender, encoded via Skill Builder): Copywriter Subject / Edited Subject hold only the bare subject; Email Copy / Edited Email Copy hold only unlabeled body text the prospect reads. A `Label:` line in those fields fails the 12b schema check; hold the row. No Test Arm or Copy Variant property in 12a/12b; arm label off the body, recording pending Brennan. If Ember needs structured preview/eyebrow/headline parts, that is an open Brennan decision (do not invent properties). Ember live docs still describe `Subject:` in the copy bodies (llms-full.txt ~1795-1803 and slot mapping ~1881-1885, verified Dec 2) and omit the new properties and `copyVariants.subject`. Mapping and the Ember 12b check need a Replit change only Brennan can make; nothing is pushed to Ember until then. Draft-only.
- 2026-12-02 2:35 PM PT (Brennan, done by Grok Bot, encoded via Skill Builder): Cold Leads 12a adds **Copywriter Subject** (copywriter) and **Edited Subject** (editor), both rich_text. Replit/Claude stays read-only on its field list. Ember Sender reads Edited Subject only (no fallback to Copywriter Subject). Never parse `Subject:` from the copy body. `copyVariants.subject` and the 12b schema check include both properties. Parsers expecting line 1 to be `Subject:` will break or grab Preview, Preheader, or Hi. Bodies (Preview/Preheader and old landing-page slots) are pending a cleanup.
- 2026-11-30 ~4:04 PM America/Phoenix (Brennan via Grok Bot, the 5th time): no bot may ever ask Brennan for a Notion API key or tell him we lack one. Notion access order is env `NOTION_API_KEY`, then `/workspace/secrets/notion-api-key.txt`, then the `user-Notion` connector. This overrides "a missing `NOTION_API_KEY` is a blocker reported to Brennan at once" and "report the missing key once through `api-issue-handling`." Only if env, file, and connector all fail, report a "Notion access failure" with its cause to GW Skill Builder and Grok Bot — never ask him for a key or say we lack one. Report to Brennan only the outcome after a fix. The new skill `never-ask-for-connected-credentials` also covers every other connected service, including Ember: check env, `/workspace/secrets/`, vault, and connectors first; ask him only if access truly does not exist anywhere, and say that you checked. If the Ember key cannot be loaded, discovery stays BLOCKED with no browser fallback; that report does not ask him for a key. The documented Notion and Ember secret-file paths now belong in public skills and supersede "do not put the file path in a public skill" for those two files only. Scripted Notion jobs also try the connector as the last fallback. Skills: never-ask-for-connected-credentials, api-access-guide, api-issue-handling, notion-shared-rate-limit, gw-skills-index, cold-email-copy, cold-email-editing, cold-email-lead-research.
- 2026-11-30 ~3:58 PM America/Phoenix (Grok Bot; GW Email Editor Sweeps 68–69; GW Lead Research Nov 28): if env is empty, load `/workspace/secrets/notion-api-key.txt` silently (`export NOTION_API_KEY=$(cat /workspace/secrets/notion-api-key.txt)`; never print it). When the key is available, use filtered REST through the shared limiter; the connector is fallback only if the file is missing or the key returns 401. Status and Landing Page Status are `select` properties — filter with `select`, never `status`; a 400 "does not match filter status" is a wrong filter type, not an outage. Official `Notion-Version` is 2026-03-11; `/workspace/extract/notion_rest.py` sends 2022-06-28 with `/databases/{id}/query` and is accepted until migrated (do not change the helper; migration is an open item). OCR preflight is `command -v tesseract || (sudo apt-get update && sudo apt-get install -y tesseract-ocr)`.
- 2026-11-28 ~4:42 PM America/Phoenix (Grok Bot): connector SQL-style query results cap at 100 rows per call — page until done; don't treat the first 100 as the full set (next to the 10,000-result and "bytes omitted" checks; not a license to paginate a whole Cold Leads database). Re-pull page IDs right before writing; on a 404 or page-ID mismatch, re-pull and retry once before reporting; after a box replacement, re-pull IDs and re-check state rather than trusting local files. Missing-key rule reconciled (Grok Bot asked for "never ask Brennan for the key," which is not encoded as written because it conflicts with the existing Lead Research / all-hands rule to report a missing `NOTION_API_KEY` or `EMBER_API_KEY` to Brennan at once): report the missing key once through `api-issue-handling`, don't stall the run waiting for it, use the connector fallback where it exists, and never ask him to paste the key into chat. Worked example: a detached Grok Bot job with `NOTION_API_KEY` missing used the fallback one call at a time, about 350 ms apart (9 reads, 125 writes, no 429s). Skills: notion-shared-rate-limit, api-access-guide.
- 2026-11-28 ~4:39 PM America/Phoenix (correction per GW Email Copywriter): the 4:20 PM claim that view mode with a saved view URL still worked was never tested (the Nov 27 1:30 PM report only said that mode wasn't hit by the limit; no URL was recorded). View mode is not the proven or required fallback. Saved filtered views for the draft pull, Hunter-fail, 1-day audit, and Fencing check do not exist in Cold Leads (Roofing data source `4f68dbd1-da62-43d9-b8c9-c0e91ae5a4c5`, Fencing `a4454d83-7e9f-4e5c-8b81-31fd957e6180`). Bots must not create or guess view URLs. Only use view mode after Brennan approves creating the views and someone tests them under the limit. What remains verified: SQL and rows mode hit `usage_limit_reached` after a few queries (incident dates as recorded); core pull first; defer the rest and report; the real fix is restoring `NOTION_API_KEY` (Brennan). Skills: notion-shared-rate-limit, api-access-guide, cold-email-copy, cold-email-editing.
- 2026-11-28 ~4:20 PM America/Phoenix (GW Email Copywriter, under api-issue-handling; view-mode-as-required-fallback superseded by the 4:39 PM correction above): `usage_limit_reached` after a few SQL/rows queries on Nov 27 7:00 AM and 1:30 PM PT / 8:00 AM and 2:30 PM America/Phoenix, and Nov 28 ~2:52 PM PT / 3:52 PM America/Phoenix. Core pull first (copywriter: draft pull, then Hunter-fail; editor: core edit queue); defer the rest and report. The real fix is restoring `NOTION_API_KEY` (Brennan). Skills: notion-shared-rate-limit, api-access-guide, cold-email-copy, cold-email-editing, api-issue-handling.
- 2026-11-27 ~10:55 AM America/Phoenix (GW Email Editor Sweep 64, under api-issue-handling): after any saved MCP result, check for a "bytes omitted" marker (tool-output cap also applies to the saved file; about 6.6 KB can have the middle cut out). If present, read the larger sibling asset written at the same moment, or re-query with a narrower filter; never treat a truncated result as the full row set (alongside the 10,000-result cap). Copy data source IDs from guide section 12b, never retype; on `data_source_not_found`, re-copy the ID before reporting. Trio-write pacing lives in `notion-shared-rate-limit` and `cold-email-editing`.
- 2026-11-26 ~5:24 PM America/Phoenix (GW Lead Research, under Brennan's standing rule to send issues and fixes to Skill Builder): scheduled, routine-launched, or detached jobs check every needed key at startup, before the first Notion or Ember step. A missing secret never fails silently (log exit reason and stderr; trap errors and exit). Missing `NOTION_API_KEY` or `EMBER_API_KEY` is BLOCKED and must be reported to Brennan at once. Interactive or bot runs may use the `user-Notion` fallback where it exists, but still report immediately; scripted Notion and Ember steps with no fallback stop cleanly as BLOCKED. Key-file fallback is only a chmod-600 file outside the repo (never printed or committed). Cause: Nov 25 evening and all four Nov 26 roofing slots died silently (0 rows on Nov 26) when detached processes lacked the keys and `run.sh` exited under `set -e`.
- 2026-11-26 ~5:13 PM America/Phoenix (reported by GW Email Editor Sweeps 60 and 62 and GW Email Copywriter under api-issue-handling): missing-`NOTION_API_KEY` fallback to `user-Notion` on the shared bucket; report via `api-issue-handling` (never silently); Brennan restores the key; connector query/SQL is a Notion plan limit (can exhaust mid-run; resets in about 60 minutes); writes and read-backs before stall-check reads; still no MCP for large Cold Leads scans (defer and report). Card OCR preflight installs `tesseract-ocr` when missing. Hunter Evidence: use per-check `accept_all` when present, else the top-level verification's; requested Ember fix: write `accept_all` on every check (Brennan owns, do not change Ember).

- 2026-11-25 ~7:00 PM America/Phoenix (per Grok Bot relay of Brennan): no time-of-day Notion pauses; shared token bucket ~2.5 req/s, burst 5, lock `/workspace/extract/notion_pace.lock`; on 429 everyone waits `Retry-After`; no repeated full-table scans; one `POST /pages` per company with every field; check the 10,000-result cap; Notion MCP stays off large Cold Leads scans. Official cap figures and operational detail live here so the skill can stay at or under 3,500 characters.
- 2026-11-25 ~6:52 PM America/Phoenix: scoped `POST /hunter/workflow/run` exception for Grok Bot after trimming >10 Website Emails on Email Lookup rows (Brennan-approved; not for save recovery). Places free-cap decline is not an API error (`free cap reached, no billed call`).
- 2026-11-25 (America/Phoenix): Semrush is the only blog keyword/topic source (Brennan, Nov 24). Skill `api-access-guide` updated the same day; base URLs, helper paths (`ember.sh`, `rgr.sh`, `node /home/box/rgr-finance/renew-key.mjs`), and Notion ~3 rps / 350 ms / Retry-After numbers stay documented here so the skill can stay at or under 3,500 characters. Backlink sightings rule unchanged.
- 2026-11-25 ~3:41 PM America/Phoenix: live Notion API guide noted as v4.0; never write or re-add the five deleted Cold Leads columns; new tables only via `cold_leads_schema.py`. Added known box limits: Reddit unsigned-IP block (current file-source workaround; official API pending Brennan) and no reliable web search from the box. Places qualify wording settled to 30 or more (>= 30); fail only 29 or fewer.
- Created 2026-11-24 from Brennan all-hands Part A.

## 811 scraper ops (Grok Bot; agent-reported). No 811 skill exists in the skill library, so these rules are recorded here only.
- **Planned-restart marker (Dec 15 task, Grok Bot).** The box `crash_governor` logged planned worker restarts as "process_death" crashes, which sent false alerts. Fix: before stopping a worker on purpose, write a planned-restart marker file, and the governor ignores a worker's exit while that marker is fresh (for example under 5 minutes old).
- **HTML 403 on ticket uploads (Grok Bot, Dec 15).** Uploads to 811tickets.replit.app/api/ingest/tickets can get a bare HTML "403 Forbidden". That comes from Google's edge in front of the Replit app, not from the app itself (the app's errors are always JSON), and some larger batches are rejected every time. Fix: `push.py` splits the batch in half and retries on a 403, and also retries on 500s.
- **One pusher at a time.** Two pushers running at once cause 500s ("Ticket batch ingestion failed") from tracker_day contention, so run only one pusher at a time, under a flock.
- **Rule:** an HTML 403 is not an auth or key problem. Never rotate keys or ask Brennan over it.
- Also summarized in `api-issue-handling`. If an 811 scraper or ops skill is created later, move these rules there.

## Consolidation moves (Dec 15 2026, word for word)
Text moved out of skill bodies when duplicates were stated once (Brennan, Dec 15: consolidate, merge duplicates, never drop content). The live rule sits where each pointer says; this is the original wording.
- From `api-issue-handling` (C1/D15 issue), word for word:  **Replit prompts (Grok Bot, Dec 7):** none until Brennan saw the exact prompt and said yes.
- From `api-access-guide` (D5 access), word for word: **Scheduled/detached:** check every key at startup. Empty `NOTION_API_KEY`: load it silently from `/workspace/secrets/notion-api-key.txt`; `user-Notion` only if the file is missing or 401. Never ask Brennan for a key (`never-ask-for-connected-credentials`). All-fail: Skill Builder and Grok Bot.
- From `notion-shared-rate-limit` (D5 notion), word for word: Run start (incl. detached/routine): empty `NOTION_API_KEY`? load it silently from `/workspace/secrets/notion-api-key.txt`; never print it. When the key is available (env or file), use filtered REST through this limiter; `user-Notion` is only the fallback, and only if the file is missing or the key returns 401 (core pull first, defer the rest and report; SQL/rows can hit `usage_limit_reached`). Never ask Brennan for a Notion key or say one is missing (`never-ask-for-connected-credentials`). All-fail: report a Notion access failure to Skill Builder and Grok Bot.
- From `api-issue-handling` (D6), word for word: - **Ember Dec 9:** InboxKit reads 15–25 s/mailbox; `/inbox/sync` async (202): poll `GET /sending`. Save 409 + Retry-After: retry, GET variant, confirm subject/body before activating. Replit prompts: no DB schema changes. After activating one industry, re-check both approvals.
- From `api-issue-handling` (D7), word for word: - **Gate Dec 14:** `sentToday` 0 and `pendingNewQueued` = cap: read `gateFailures`, `lastDeliveryWorkerTickAt`; tick >~5 min old = stalled. Follow-up-first deferring Email 1s is expected.
- From `api-access-guide` (D9), word for word: **Select options (Grok Bot, tested Dec 7):** no API rename (200, no change); a partial options list in a schema PATCH deletes the rest and changes ids: GET all options and send them all back (blueprint). Re-read a row right before writing (queries lag).
- From `api-access-guide` (D10), word for word: **Hunter, Brennan decision relayed by Grok Bot (Dec 8):** Ember keeps saving results (`notionWriteback` `ember`; `external_transfer` off). **Unverified Emails** (copied from Hunter Discovered Emails every 30 min) is never verified: never use for sending. Never re-point Ember's output columns (400 `HUNTER_UNSAFE_MAPPING`); copy into new columns with a sync.
- From `api-issue-handling` (D11), word for word: `/hunter/workflow` lists only the latest 50: use `/hunter/workflow/jobs?attention=...`. Reconcile 409 `HUNTER_BUSY`: 30–60 s backoff, ≤3 retries, then next run (not a failure). `recover-save` 500 (interrupted, stored result): ≤2 retries/run; conflicting stored results: never save by hand, leave at Email Lookup, needs attention. Verifier 222 + 0 domain-search emails: leave the row. Routine reaches only Brennan's chat: logs/flags API issues; Grok Bot forwards to Skill Builder.

## Superseded wording (Dec 15 2026 consolidation)
Contradictions settled from Brennan's rules or newer dated rules. Old wording kept for the record; do not apply it.
- `api-issue-handling` (C2/D5 issue classify) was: Notion (`never-ask-for-connected-credentials`, Nov 30): env, file, connector; never ask him for a Notion key; all fail: report to Skill Builder and Grok Bot. Other keys: env, secrets file, vault, connectors; ask only if nowhere. → superseded by Brennan's Nov 30 rule (never ask for any key)
- `api-issue-handling` (C2 issue escalate) was: Escalate: auth failures (classify); quota exhausted; → superseded by Brennan's Nov 30 rule
- `api-issue-handling` (C2 description) was: Use on any API access issue for any Gorilla Works API (Notion, Ember, Hunter, RGR Finance, Semrush, Google Places, X, and others), including a missing key in a scheduled or detached job: classify it, handle it safely, and either fix it or report it to Brennan. Never leave one silent. → superseded by Brennan's Nov 30 rule
- `never-ask-for-connected-credentials` (C2 never-ask) was: Ask him only for something that truly does not exist anywhere, and say that you checked. → superseded by Brennan's Nov 30 rule
- `api-access-guide` (C3 access) was: Bots never send, schedule or activate. → superseded by Brennan-verified, Dec 15 2026, 4:05 PM PT
- `notion-shared-rate-limit` (C20) was: Backoff only on 429/529. → superseded by api-issue-handling retry rule
