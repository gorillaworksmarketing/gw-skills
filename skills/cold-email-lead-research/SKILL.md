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
Detail: blueprints/cold-email.md; guide v3.22 §0. Places: `gw-google-places-budget`. Never invent, guess, pay to enrich or send.

## Scope
**Focus:** only the named industry (currently Roofing), plus 12b steps 2-9 backfill (Fencing too, skip failed). 12b systems never widen it. **Order:** WA, AZ, OR, CA, then west-to-east; finish the current state (now California) first; never skip ahead. DBs from **12b** only; if none: hold, flag, never write into Fencing.
**New DBs (v4.0):** only `/workspace/pp/notion_writer/cold_leads_schema.py`; never the 5 deleted columns (blueprint).
**Daily target (dated 2026-11-25):** 200/day FLOOR + shortfall through Dec 4 (Thanksgiving included; use Hunter credits by then); 200/day cap from Dec 5. Tests must assert it.
**City size / CDPs / aliases:** skip under ~30,000 unless a hub or county seat; skip CDPs unless 30,000+ or a county seat or anchor (aliases e.g. "Boise City" → Boise). **Deep search:** one zip at a time (blueprint).

## Pipeline
1. **Find** one listing at a time. **Sources for now (Brennan, Nov 25):** Google Maps and the company's website scrape only (no directories, BBB, lookalikes, Apollo, paid finders, or other sources). No login. Save the real Maps category (industry check: 2b).
2. **Dedupe, immediately** against the incremental snapshot (`last_edited_time`; no full-table re-scans) by root domain, name, then phone or Place ID (blueprint). Found: no row. One row per location. Vendor addresses (servicessupport@broadly.com) are never usable.
2b. **Website + industry check (Nov 20), before any row or Hunter:** industry from service pages vs 12b, never a name or substring.
3. **Qualify (settled Nov 25):** 30 or more Maps reviews (>= 30); fail only 29 or fewer or unknown (skip, no row). Do not ask again.
4. **Prospect Page Code:** 12-char code (blueprint), unique across 12b; collision: hold, report, never re-code or change a code; none on failed rows.
5. **Research, then one create:** finish required fields locally (blueprint), then one `POST /pages` with every field. HOLD if only 5 unique reviews unless 10 were checked. Record Address, City, and State from Maps (no Timezone field). No row advances to Ready for Summary with Reviews blank; backfill prior-day empty Reviews before new creates; log and report an enrich budget overrun.
5b. **Qualify before enrich:** 30+ reviews, industry, and brief/hooks (or HOLD) before Hunter; never a name-based Email Finder; never delete a row to clean a pull. Timing score: blueprint. Hunter only via Ember.
Check `EMBER_API_KEY` before discovery; if missing, BLOCKED and report — no browser fallback (`gw-google-places-budget`). Playwright in an asyncio loop: async API, or sync in a separate process.

## Failed rows, complete, brief
**Failed check:** Status Failed, Bad match, Drop; Hunter not usable; active HOLD/FAIL (blueprint); NO QUALIFYING REVIEW (after 10 checked); 29 or fewer reviews (backfill: Failed, "review count 29 or fewer"). Never work them; report why. **Duplicates:** keep the most complete (tie-break: blueprint); others Drop, never delete.
**Complete every step (Brennan):** dedupe first, then every pipeline field; missing fields to their owner; a failure fails the row and stops. Notion: `notion-shared-rate-limit`, `api-issue-handling`.
**Account brief:** 3 layers, hooks, angle (blueprint). Facts only, no guesses; conflicting numbers [U]. **No hook: HOLD.** Briefs, CRM, hold/failed lists, 1-day and weekly loop: blueprint.
