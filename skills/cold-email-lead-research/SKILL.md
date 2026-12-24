---
name: cold-email-lead-research
description: >-
  Use when GW Lead Research finds fencing, roofing, home service, or B2B
  prospects and builds account briefs and CRM rows for cold email: Google Maps
  (one zip code at a time) plus website scrapes, dated signals, Hunter
  verification via Ember, 3-layer research, and 3-5 verified hooks with source
  URLs. Holds leads with no hook. Use it even if the request just says "find me
  20 fence companies".
---
# Cold email lead research
Detail: blueprints/cold-email.md. Never invent, guess, pay to enrich or send.

## Scope
**Focus:** only the named industry (Roofing), plus 12b 2-9 backfill (Fencing too, skip failed). **Order:** WA, AZ, OR, CA, then west-to-east; never skip ahead. 12b DBs only; if none: hold, flag, never write into Fencing. New DBs (v4.0): blueprint.
**Daily + discovery (Brennan, Dec 4 3:59 PM PT):** 300/day. Every ZIP via `zip_discover.py`. No even pacing; never exceed the free Places cap; if 300 would go over, stop billed calls and report.


## Pipeline
1. **Find** one listing at a time. **Sources (Nov 25):** Google Maps and the company website only (forbidden sources: blueprint).
2. **Dedupe** the incremental snapshot (`last_edited_time`; no full rescans) by Place ID (insert: snapshot + live lookup; skip/merge; never a duplicate), then root domain, name, and phone (blueprint).
2b. **Website + industry check (Nov 20), at create, not after copy:** never qualify on the name alone; check Maps category and website lead-in vs 12b before any row or Hunter. Vehicle/auto-glass: Other + HOLD (blueprint).
3. **Qualify (Nov 25):** 30+ Maps reviews; fail only 29 or fewer or unknown (skip, no row). 
   **Limited view (Brennan-verified Dec 15, 2026):** When a Google Maps listing shows only a limited view, lead research may read the business's review count from Google Search. Copy the number exactly, the same as any review data.
4. **Prospect Page Code:** 12-char (blueprint), unique across 12b; collision: hold, report, never re-code; none on failed rows.
5. **Research, then create:** finish required fields, then one `POST /pages` with every field. **Reviews (Dec 4):** every first-page review at create and enrich, no cap, never ending in "…" (full rule: `gw-google-places-budget`). Maps Address/City/State. No Ready for Summary with Reviews blank (a research check, not a copy step); prior-day backfill before new creates.
5b. **Qualify before enrich:** 30+ reviews, industry, and brief/hooks (or HOLD) before Hunter; never name-based Email Finder; never delete a row to clean a pull.
Before discovery, check `EMBER_API_KEY` (env or secrets file); if unloaded, write `BLOCKED-ember-key.flag`, exit nonzero, report (never ask for a key); no discovery or browser fallback (blueprint).

## Failed, complete, brief
**Failed check:** Failed / Failed - Website / Bad match / Drop; unusable Hunter; active HOLD/FAIL (blueprint); stale NQR: recopy; 29 or fewer reviews (backfill Failed, "review count 29 or fewer"). Never work them; report why. **Website won't load (Dec 4 4:12 PM PT; supersedes 4:10):** Website Retry, not Failed first; one retry after ≥1 day (1–2 days; cap 1 in code); then Email Lookup or Failed - Website. **Duplicates:** keep the most complete (blueprint); others Drop, never delete.
**Complete every step:** dedupe first, then every pipeline field; missing fields to their owner; a failure fails the row and stops.
**Handoff (Dec 7; updated for Brennan's Dec 16 send-time rule):** Maps, Hunter (Ember), the team's own review checks, then Ready to Send. Ember writes the email at send time from its templates; no per-lead Notion copy. Never edit a row after it or Grok Bot's outcome fields (blueprint).
**Account brief:** 3 layers, hooks, angle (blueprint). Facts only, no guesses; conflicting [U]. **No hook: HOLD.**
