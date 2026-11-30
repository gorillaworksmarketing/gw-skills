# Skills index blueprint

Detail moved out of `gw-skills-index` to keep it at or under 3,500 characters. Nothing here was dropped; these are the full versions of the index entries that point here.

## Standing rule (2): new training files
New training files arrive in `cold-email/` and `lead-gen/` (video notes: `cold-email/brennan-video-notes.md`). At session start, merge each into the matching email or lead-gen skill and its blueprint. Do not create a blueprint per source.

## Standing rule (4): depth file pointers
SEO/GEO basics: blueprints/blog.md; email copy depth: blueprints/email-copy-frameworks.md.

## Standing rule (6): source of truth
Source of truth is `gorillaworksmarketing/gw-skills`, `skills/<slug>/SKILL.md`. GW Skill Builder pushes changes. Do not treat a local `/workspace` checkout as newer than `main` unless Skill Builder just pushed.

## Blog and long-form (when-to-use)
- `blog-keyword-research`: GW Blog Research. Find, qualify, and prioritize blog topics. Semrush is the only keyword research source (Brennan, Nov 24): use only the `user-Semrush` MCP connector, the free tier (10 web searches a day), and buy no units. All or almost all posts come from Semrush keywords plus GW Video Research. PAA is not the topic source; it may support question wording and AEO answers after the keyword is chosen. Depth: blueprints/blog.md.
- `blog-brief-writing`: GW Blog Research / Copywriter. Turn a qualified Semrush keyword plus Video Research notes into a brief or refresh brief. Video Research is a main input for every brief, not an add-on.
- `video-research`: GW Video Research / Blog Research. Main brief input. Transcripts to information-gain notes and briefs for a Semrush keyword (or a pasted link, or library building). Do not take topics from PAA or Google Trends.

## Shared: `gw-brand-guidelines`
Every bot, every piece: input guard, persona reset, voice, words, inline citations, visuals, editor retry loop. Files: `brand/brand-guidelines.md`, `scripts/`.

## Finance: `gw-bookkeeping`
- **Who:** Bookkeeper, Expense Manager, Grok Bot (and any bot touching Gorilla Works money records).
- **When:** categorizing receipts, bank or card lines, or Stripe activity; "what category is this"; month-end close and reconciliation; client campaign costs (printing, postage, lists, client ad spend) and client prepayments (booked in full as agency services income); 1099-NEC contractor tracking; Schedule C mapping; learning how Brennan categorizes from his finance app (Gorilla Works Marketing Finance API) history.
- **Depth:** `blueprints/bookkeeping.md` (cash-basis rules, agency chart of accounts, decision tree, month-end close, 1099s, learn-from-history procedure, sources).
- **Private data:** learned category rules, corrections and any real transaction data live only in the private store `finance/` folder, never in the public gw-skills repo.
- **Entity:** Gorilla Works Marketing, LLC, single-member LLC filing Schedule C; the blueprint chart is the standard (Brennan, Nov 23, 2026).
- **Batch flow:** suggest categories per batch; after Brennan approves a batch, post exactly that batch to the app.
- **Never:** file, pay, submit or sign anything; write to the finance app without Brennan's approval of the batch.

## Analytics (GW Analytics)
- Uses `gw-lead-generation` (leading vs lagging, UTM conversion) and each blueprint's learning loop.

## Cold email: Guide v3.22 §0 contract
- Guide v3.22 §0 = Ember/landing-page contract (scope, roles, retries, receipts); Brennan's direct rules win.

## Operations: `gw-executive-assistant`
- **Who:** Grok Bot and the Executive Assistant bot.
- **When:** capturing, dictating or updating Brennan's operations tasks and to-dos (relative dates, importance, status, blocked and waiting-on items, recurring to-dos); "what do I have today", "what's my week", "what's overdue"; "done with X", "push X to Friday"; Monday weekly view and Friday progress report ("how am I doing"); meeting follow-ups; an empty chat opener (today's view).
- **Where tasks live:** the planning workspace in the Gorilla Works Marketing Finance API (`GET /api/planning`, `POST /api/planning/commands`); there is no `/tasks` path.
- **Depth:** `blueprints/executive-assistant.md` (Brennan's outline rules marked [B], which win; field and status mapping, `ea:` notes footer, write protocol and errors, ranking, daily/weekly/progress formats, habits, routines, guardrails, examples).
- **Never:** read, create, edit or delete finance data (that is `gw-bookkeeping`); reveal or log the API key; delete a task without his explicit yes; invent tasks, dates or completion status; send email or messages; write calendar events.


## Section owners (moved out of the index headings)
- Blog and long-form: GW Blog Research, Copywriter, Editor.
- Social: GW Social Research, Copywriter, Editor.
- Engagement: GW Engagement.
- Backlinks: GW Backlinks.
- Analytics: GW Analytics.
- Cold email: GW Lead Research, Email Copywriter, Email Editor; Grok Bot owns `hunter-notion-save-recovery` and shares deliverability.
- Finance: Bookkeeper, Expense Manager, Grok Bot.
- Operations: Grok Bot, Executive Assistant.

## Shared: `never-ask-for-connected-credentials` (always-on; every bot, at run start)
Load at every run start, and before mentioning a missing key. Never ask Brennan for a credential the bots already have, and never tell him one is missing (Brennan via Grok Bot, Nov 30, the 5th time). Notion access order is env `NOTION_API_KEY`, then `/workspace/secrets/notion-api-key.txt`, then the `user-Notion` connector. A missing Notion key is never reported to Brennan and he is never asked for it. Only if env, file, and connector all fail, report a "Notion access failure" with its cause to GW Skill Builder and Grok Bot; that report never asks him for a key or says we lack one. The same rule covers every other connected service, including Ember: check env, `/workspace/secrets/`, vault, and connectors first; if access exists anywhere, use it; ask him only if it truly does not exist anywhere, and say that you checked.

## Shared: `api-access-guide` (always-on)
Use before any Gorilla Works bot calls a Gorilla Works API or connector (Notion, Ember, Hunter, Google Places, RGR Finance, Semrush, GitHub, X, Resend, or other connected MCP tools), and at run start — including scheduled, routine-launched, or detached jobs — to confirm required keys and the card-OCR tesseract preflight. A missing secret never fails silently. Notion order is env, then the file, then the connector (`never-ask-for-connected-credentials`). If `EMBER_API_KEY` cannot be loaded from env or the secrets file, discovery stays BLOCKED with no browser fallback; that report does not ask Brennan for a key. Shared hard rules, then one compact entry per API: what it's for, base URL, where the key lives (env var or the documented file path), the helper, the auth header, rate limits, the owner, and key don'ts. Depth, endpoints, re-audit quotas, IDs, and paths: `blueprints/api-access-guide.md`. Live docs win over that snapshot. Related: `never-ask-for-connected-credentials`, `api-issue-handling`, `notion-shared-rate-limit`, `hunter-notion-save-recovery`, `gw-google-places-budget`, `gw-bookkeeping`, `x-api-mcp-guide`.

## Shared: `api-issue-handling` (always-on)
Use on any API access issue for any Gorilla Works API (Notion, Ember, Hunter, RGR Finance, Semrush, Google Places, X, and others). Brennan's rule (2026-11-24, America/Phoenix): every API access issue must be reported to Brennan or handled with a documented fix captured in the skills, except a missing Notion key is never reported to him (`never-ask-for-connected-credentials`, Brennan via Grok Bot, Nov 30). Never leave one silent.
- Classify: auth 401/403 or a required key unset. Notion: env, then the file, then the connector; never ask Brennan for a Notion key or say one is missing. If all three fail, report a Notion access failure and its cause to Skill Builder and Grok Bot. Other keys: check env, `/workspace/secrets/`, vault, and connectors first; ask him only if it truly does not exist anywhere, and say that you checked. Scheduled, routine-launched, or detached jobs check keys at startup and never fail silently (log the exit reason and stderr; trap errors and exit). Also: rate limit 429; quota or allowance; timeout or connection; 4xx bad input (a 400 "does not match filter status" is a wrong `select` vs `status` type, not an outage); 5xx server.
- Retry with backoff on 429 (wait `Retry-After`), 5xx, and timeouts only when the call is safe to repeat (a free read, or a write with an Idempotency-Key or a confirmed not-landed check). Never retry a write blindly. Never retry a paid call that may already have been charged (Places, Hunter). Never rotate or revoke keys; no credit purchases; never print keys.
- Escalate to Brennan on auth failure (except a missing Notion key, which goes to Skill Builder and Grok Bot as a Notion access failure), quota exhausted, a bug in his apps, or data lost or held.
- After a fix, send the cause and the fix to GW Skill Builder so the relevant skill is updated. Log the incident with times in America/Phoenix.
- Worked example: the 2026-11-24 Ember Hunter held-save incident; lasting skills `notion-shared-rate-limit` and `hunter-notion-save-recovery`.

## Shared: `notion-shared-rate-limit` (always-on for any Notion read or write)
Every Gorilla Works bot and Ember use the same Notion integration (Replit Marketing Integration) and share one Notion rate limit. Per Grok Bot relay of Brennan, Nov 25 7 PM America/Phoenix: no time-of-day quiet windows. Shared token bucket at `/workspace/extract/notion_limiter.py` (lock `/workspace/extract/notion_pace.lock`): about 2.5 req/s steady, burst of 5. On 429, everyone waits `Retry-After`. No repeated full-database scans: dedupe from the local snapshot, refreshed incrementally by `last_edited_time`. Lead Research creates each company in one `POST /pages` with every field; later PATCHes only for Hunter results, email copy and edits, landing-page updates, and Status changes. Check every query for the 10,000-result cap. After any saved MCP result, check for a "bytes omitted" marker (about 6.6 KB tool-output cap on the saved file); if present, read the larger sibling asset written at the same moment, or re-query with a narrower filter, and never treat the truncated result as the full row set. Trio writes go one at a time, about 350 ms apart through the shared bucket, never in parallel, then a read-back. Keep the Notion MCP off large Cold Leads scans. Notion access is env, then `/workspace/secrets/notion-api-key.txt`, then `user-Notion` on this same bucket (one call at a time). Never ask Brennan for a Notion key or say one is missing (`never-ask-for-connected-credentials`). If env, file, and connector all fail, report a Notion access failure to Skill Builder and Grok Bot. When the key is available, use filtered REST through this limiter; the connector is fallback only if the file is missing or the key returns 401. The connector's query/SQL allowance is a Notion plan limit (can exhaust mid-run; resets in about 60 minutes). Put writes and read-backs ahead of stall-check reads. Large scans stay deferred and reported. Copywriter and editor may still run on their schedules; bulk writers do not sit idle for them. No stage has a daily cap (2026-11-24 4:02 PM PT). Log request counts. See blueprints/cold-email.md, blueprints/api-access-guide.md, and `hunter-notion-save-recovery`.

## Cold email: `hunter-notion-save-recovery`
Owner: Grok Bot. Pipeline step 7b after Ember Hunter, and step 0b of the daily 12:30 PM America/Phoenix cold-email check. Recovers already-paid Hunter results when Ember holds or fails the Notion save. Try reconcile first; on 409 `HUNTER_NO_WRITE_RECEIPT`, write Ember's field format only if the row is still at Email Lookup with empty Hunter fields. Usable verified email → Ready for Summary; no usable email → Failed (Brennan, Nov 18); Hunter never ran → leave for Ember's next scan. Never re-run Hunter or spend credits. Exact Evidence JSON: blueprints/cold-email.md.

## Changelog
- 2026-11-30 ~4:04 PM America/Phoenix (Brennan via Grok Bot, the 5th time): added `never-ask-for-connected-credentials` as a run-start must-read for every bot. A missing Notion key is never reported to Brennan. Notion order is env, then the file, then the connector; all-fail reports a Notion access failure to Skill Builder and Grok Bot. The skill also covers other connected services, including Ember. This overrides the earlier index wording that a missing `NOTION_API_KEY` is reported to Brennan at once, or that scripted jobs with no fallback stop as BLOCKED without trying the connector. The Nov 28 ~4:42 PM "reconciled missing-key rule" is superseded.
- 2026-11-30 ~3:58 PM America/Phoenix (Grok Bot; GW Email Editor Sweeps 68–69): `api-access-guide` records the load-from-file command, filtered REST when the key is available, `select` vs `status` on Status and Landing Page Status, the 2022-06-28 helper path as accepted until migrated, and OCR `apt-get update` before install.
- 2026-11-28 ~4:47 PM America/Phoenix (GW Lead Research): `cold-email-lead-research` step 2b never qualifies a row on its name alone; the trade check runs at create time (Maps primary category and what the website leads with), not after copy; ★5 reviews must be about roof or gutter work (merged with existing review/trade rules; generic examples only). Lead Research's code now matches the Ember gate (`BLOCKED-ember-key.flag`, no discovery without the key, no browser until `freeRemaining` is 0, no retry-or-switch on a failed Places call, sync Playwright in a separate process, CDP README updated, `test_ember_places_gate.py` passes). The earlier scripts-may-not-yet-match caveat is withdrawn.
- 2026-11-28 ~4:42 PM America/Phoenix (Grok Bot): `notion-shared-rate-limit` and `api-access-guide` add the connector 100-row page-until-done cap (next to other truncation checks), page-ID re-pulls before writing (404 or mismatch: retry once; after a box replacement, re-check state), and a reconciled missing-key rule (report once through `api-issue-handling`, don't stall, use the fallback where it exists, never ask him to paste the key into chat — not "never ask Brennan for the key"). Live index triggers unchanged.
- 2026-11-28 ~4:39 PM America/Phoenix (correction per GW Email Copywriter): view mode is untested and is not the required fallback; saved filtered views for the draft pull, Hunter-fail, 1-day audit, and Fencing check do not exist; bots must not create or guess view URLs. Verified `user-Notion` rule remains: SQL/rows can hit `usage_limit_reached` after a few queries; core pull first; defer and report; Brennan restores `NOTION_API_KEY`. Live index triggers unchanged.
- 2026-11-28 ~4:20 PM America/Phoenix: `notion-shared-rate-limit` and `api-access-guide` recorded the `user-Notion` SQL/rows `usage_limit_reached` incidents and the core-pull-first defer-and-report rule (GW Email Copywriter; the view-mode-as-required-fallback wording is superseded by the 4:39 PM correction above). `cold-email-lead-research` and `gw-google-places-budget`: no Ready for Summary with Reviews blank; backfill empty Reviews before new creates; missing `EMBER_API_KEY` is BLOCKED, not scrape permission (GW Lead Research). Live index triggers unchanged.
- 2026-11-27 ~10:55 AM America/Phoenix (GW Email Editor Sweep 64): `notion-shared-rate-limit` and `api-access-guide` add the saved-MCP "bytes omitted" check next to the 10,000-result cap. `api-access-guide` and `cold-email-editing` require data source IDs to be copied from guide 12b (never retyped) and re-copied on `data_source_not_found` before reporting. Trio writes are one at a time, about 350 ms apart, never in parallel, then a read-back.
- 2026-11-26 ~5:24 PM America/Phoenix: `api-access-guide` and `api-issue-handling` also cover scheduled, routine-launched, or detached jobs: key preflight at startup, never a silent missing-secret exit, report `NOTION_API_KEY` or `EMBER_API_KEY` as BLOCKED, reconcile with the interactive `user-Notion` fallback. `cold-email-lead-research` city-size rule skips CDPs unless 30,000+ or a county seat or anchor city, and maps Census aliases to common names.
- 2026-11-26 ~5:13 PM America/Phoenix: `api-access-guide` also used at run start for the `NOTION_API_KEY` check and tesseract OCR preflight. `api-issue-handling` classifies a missing required key as an access issue (report, never silent; Brennan restores it). `notion-shared-rate-limit` documents the `user-Notion` fallback at the same shared pacing, with large Cold Leads scans still deferred.
