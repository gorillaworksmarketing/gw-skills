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
Detail: blueprints/cold-email.md. Places: `gw-google-places-budget`. Never invent, guess, pay to enrich or send.

## Scope
**Focus:** only the named industry (Roofing), plus 12b 2-9 backfill (Fencing too, skip failed); 12b systems never widen it. **Order:** WA, AZ, OR, CA, then west-to-east; finish the current state first; metro-first in-state (Dec 3; blueprint); never skip ahead. 12b DBs only; if none: hold, flag, never write into Fencing. New DBs (v4.0): blueprint.
**Daily + discovery (Brennan, Dec 4 3:59 PM PT):** 300/day, no carry-over (every slot until 300; last until midnight PT). Every ZIP via `zip_discover.py` (exhaust each; blueprint). Supersedes Nov 25 200/day and under-~30k/CDP skips. No even pacing; never exceed the free Places cap; if 300 would go over, stop billed calls and report.

## Pipeline
1. **Find** one listing at a time. **Sources (Nov 25):** Google Maps and the company website only (forbidden sources: blueprint). No login. Save the real Maps category (2b).
2. **Dedupe** the incremental snapshot (`last_edited_time`; no full rescans) by Place ID (insert: snapshot + live lookup; skip/merge; never a duplicate), then root domain, name, and phone (blueprint). One row per location. Vendor addresses are never usable.
2b. **Website + industry check (Nov 20), at create, not after copy:** never qualify on the name alone; check Maps category and website lead-in vs 12b before any row or Hunter. Vehicle/auto-glass: Other + HOLD (blueprint).
3. **Qualify (Nov 25):** 30+ Maps reviews; fail only 29 or fewer or unknown (skip, no row). 
4. **Prospect Page Code:** 12-char (blueprint), unique across 12b; collision: hold, report, never re-code; none on failed rows.
5. **Research, then create:** finish required fields, then one `POST /pages` with every field. **Reviews (Dec 4 4:11 PM PT; supersedes Dec 1 up-to-10):** create+enrich, every first-page review, any stars, no filter, no cap; no "See more reviews" or paging; expand each card in place; never end in "…". Short set never Failed; Places API ≤5. 30+ gate and blank-Reviews hold stay. Maps Address/City/State (no Timezone). No Ready for Summary with Reviews blank; prior-day backfill before new creates; log overruns.
5b. **Qualify before enrich:** 30+ reviews, industry, and brief/hooks (or HOLD) before Hunter; never name-based Email Finder; never delete a row to clean a pull. Hunter only via Ember.
Before discovery, check `EMBER_API_KEY` (env or secrets file); if unloaded, write `BLOCKED-ember-key.flag`, exit nonzero, report (never ask for a key); no discovery or browser fallback (blueprint). Playwright in asyncio: blueprint.

## Failed, complete, brief
**Failed check:** Failed / Failed - Website / Bad match / Drop; unusable Hunter; active HOLD/FAIL (blueprint); stale NQR: recopy; 29 or fewer reviews (backfill Failed, "review count 29 or fewer"). Never work them; report why. **Website won't load (Dec 4 4:12 PM PT; supersedes 4:10):** Website Retry, not Failed first; one retry after ≥1 day (Brennan: 1–2 days; cap 1 in code); then Email Lookup or Failed - Website. **Duplicates:** keep the most complete (tie-break: blueprint); others Drop, never delete.
**Complete every step:** dedupe first, then every pipeline field; missing fields to their owner; a failure fails the row and stops. Notion keys and all-fail: blueprint.
**Account brief:** 3 layers, hooks, angle (blueprint). Facts only, no guesses; conflicting [U]. **No hook: HOLD.** 1-day/weekly loop: blueprint.
