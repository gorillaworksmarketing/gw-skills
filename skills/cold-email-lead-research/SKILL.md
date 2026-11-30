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
Detail: blueprints/cold-email.md; v3.22 §0. Places: `gw-google-places-budget`. Never invent, guess, pay to enrich or send.

## Scope
**Focus:** only the named industry (Roofing), plus 12b 2-9 backfill (Fencing too, skip failed). 12b systems never widen it. **Order:** WA, AZ, OR, CA, then west-to-east; finish the current state (now CA) first; never skip ahead. DBs from **12b** only; if none: hold, flag, never write into Fencing.
**New DBs (v4.0):** schema script only; never the 5 deleted columns (blueprint).
**Daily target (Nov 25):** 200/day FLOOR + shortfall through Dec 4 (Thanksgiving included; use Hunter credits by then); 200/day cap from Dec 5. Tests must assert it.
**City / CDPs / aliases:** skip under ~30,000 unless a hub or county seat; skip CDPs unless 30,000+ or seat or anchor (aliases: blueprint). **Deep search:** one zip at a time.

## Pipeline
1. **Find** one listing at a time. **Sources (Nov 25):** Google Maps and the company website only (forbidden sources: blueprint). No login. Save the real Maps category (2b).
2. **Dedupe immediately** against the incremental snapshot (`last_edited_time`; no full-table re-scans) by root domain, name, then phone or Place ID (blueprint). Found: no row. One row per location. Vendor addresses are never usable (blueprint).
2b. **Website + industry check (Nov 20), at create (not after copy):** never qualify on the name alone (never a name or substring); check Maps primary category and what the website leads with, vs 12b, before any row or Hunter. ★5 reviews must be about roof or gutter work (blueprint).
3. **Qualify (Nov 25):** 30+ Maps reviews (incl. 30); fail only 29 or fewer or unknown (skip, no row). Do not ask again.
4. **Prospect Page Code:** 12-char (blueprint), unique across 12b; collision: hold, report, never re-code or change a code; none on failed rows.
5. **Research, then create:** finish required fields locally (blueprint), then one `POST /pages` with every field. No qualifier: Failed after 10 unique checked, else HOLD (code; Nov 13 conflict: blueprint). Address, City, State from Maps (no Timezone). No Ready for Summary with Reviews blank; backfill prior-day empties before new creates; log and report an enrich budget overrun.
5b. **Qualify before enrich:** 30+ reviews, industry, and brief/hooks (or HOLD) before Hunter; never a name-based Email Finder; never delete a row to clean a pull. Hunter only via Ember.
Check `EMBER_API_KEY` (env or secrets file) before discovery; if it cannot be loaded, write `BLOCKED-ember-key.flag`, exit nonzero, report without asking him for a key — no discovery, no browser fallback (blueprint). Playwright in asyncio: async API, or sync in a separate process.

## Failed, complete, brief
**Failed check:** Status Failed, Bad match, Drop; Hunter not usable; active HOLD/FAIL (blueprint); NO QUALIFYING REVIEW (checked YYYY-MM-DD) (after 10 checked); 29 or fewer reviews (backfill: Failed, "review count 29 or fewer"). Never work them; report why. **Duplicates:** keep the most complete (tie-break: blueprint); others Drop, never delete.
**Complete every step:** dedupe first, then every pipeline field; missing fields to their owner; a failure fails the row and stops. Notion: env, then file, then connector (`never-ask-for-connected-credentials`). All-fail: Skill Builder and Grok Bot.
**Account brief:** 3 layers, hooks, angle (blueprint). Facts only, no guesses; conflicting numbers [U]. **No hook: HOLD.** 1-day and weekly loop: blueprint.
