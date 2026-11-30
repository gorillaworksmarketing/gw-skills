# Blueprint: Google Places budget (skill `gw-google-places-budget`)

Detail moved out of the skill on Nov 13 2026 so the skill fits 3,500 characters. Rules are unchanged; nothing was dropped.

## Brennan's rules (verbatim sense)
- Nov 13 2026: every month, use all of the free Google Places allowance before using the browser. A run that uses the browser while free Places lookups are left has failed the rule.
- Nov 13 2026, 4:44 PM PT: the same full record on every path (Ember Places, signed-out browser, or both). The field list stays in the skill.

## Moved detail
- `GET /places/status` (free) returns `freeLimit`, `freeUsed`, `freeRemaining`, the window, `requestsToday` and `perMinuteLimit`.
- `POST /places/search`: one page of up to 20 businesses costs 1 credit and returns placeId, address, rating, userRatingCount, up to 5 reviews, website and phone. `GET /places/{placeId}` only when it adds fields that search didn't return and credits allow.
- Browser use that is NOT a fallback (does not break the rule): review screenshots, fields Places didn't return, reading reviews beyond the 5 that search returns.
- **If `EMBER_API_KEY` cannot be loaded, that is a blocker, not permission to scrape (GW Lead Research, 2026-11-28 ~4:20 PM America/Phoenix; code now matches as of ~4:47 PM; updated 2026-11-30 for `never-ask-for-connected-credentials`):** check env, then `/workspace/secrets/ember-api-key.txt`, before discovery. If the key cannot be loaded, write `BLOCKED-ember-key.flag`, exit nonzero, and report without asking Brennan for a key (`api-issue-handling`); `run.sh` does not start discovery. Do not fall back to the signed-out browser, because the free Places allowance via Ember must be used first. Failure to load the key is not "Ember Places is down or unauthorized." Signed-out Maps scrape as the second path is allowed only after a successful `GET /places/status` read shows `freeRemaining` is 0 (then log the reason). If the key cannot be loaded or status cannot be read, report (without asking him for a key) and do not assume the browser path is allowed — you have not confirmed the free allowance is used up. A failed or timed-out Places call is not retried and does not switch to the browser. A free-cap decline (`free cap reached, no billed call`) after a successful status read with `freeRemaining` is 0 is still not an API error. Sync Playwright runs in a separate process (the async API is also allowed) when called from an asyncio loop. The CDP README line is updated. Tests pass, including `test_ember_places_gate.py`. The earlier caveat that scripts may not yet match this gate is withdrawn.

- Local ledger: every billed call with date, endpoint and result; when it disagrees with `/places/status`, trust `/places/status`.
- Reports: every run logs credits used and remaining, plus how many lookups went to the browser and why; the weekly tally includes Places usage vs. the free limit.

## Ember issue fixes (relayed by Grok Bot (Brennan 5:02 PM PT), guide v3.22 section 0)
- G21 retries: guide 0.12 lets reads retry (429 Retry-After; 409/5xx up to 3) and requires writes and paid/provider calls to be logged, read back and repeated only if the read proves they did not apply. **Brennan's stricter rule wins for Places:** never retry a failed or timed-out Places call, because a failure still uses a credit, and do not switch to the browser. Log it and read back `/places/status` and the ledger. Only the free `/places/status` read may retry.
- G06 provenance: never invent a value and never pay for enrichment. Brennan's full-record rule still applies: fill every field the free paths give, mark the rest not available.

## Weekly learning loop
Each week, log which query shapes returned the most qualifying businesses (30 or more reviews, >= 30) per credit and how many lookups needed the browser, and update the query guidance here.

## Snapshot (Nov 24, 2026, 2:50 PM America/Phoenix)
`freeLimit` 800, `freeUsed` 800, `freeRemaining` 0, rolling window about 32 days, `perMinuteLimit` 10, 26 requests already that day at 2:50 PM. Exact reset date is **unverified** (briefing: about Nov 30). Live `/places/status` wins over this snapshot. Until the window resets, GW Lead Research scrapes Maps with the signed-out browser and still requires 30 or more reviews (>= 30; fail only 29 or fewer) and the same full field set. While discovery is on the browser path, Lead Research has first priority on the shared computer (API calls from other bots are fine; extra browser windows are not).

## Daily and expiry pacing (Nov 25, 2026)

Use every free Places credit by 1 day before the window expires. Spread credits evenly; ramp Maps pulls in the final week if behind, staying under the limit. Through Dec 4, Lead Research's create target is a 200/day FLOOR with make-up so Hunter credits are also used by Dec 4; from Dec 5 the 200/day cap returns (dated line in `cold-email-lead-research`). **Deep search (Brennan, Nov 25):** one zip code at a time inside the current state order and city-size rule, plus the existing query variants; exhaust a zip before moving to the next; never re-search an already-exhausted zip or variant; never treat one citywide search as done. Zip-level search uses more credits than a citywide pull: stay inside the free cap; if the free allowance cannot cover zip-level depth and the daily company floor, tell Brennan rather than going over. Current lead sources are Google Maps and the company's own website scrape only (no Apollo, directories, or other paid/enrichment pulls).

## Free cap is not an API error

The guard that declines a billed call because the free cap is reached is not an API error or outage. Log `free cap reached, no billed call` and fall back to the signed-out scrape. Do not escalate it as a Places outage (`api-issue-handling`). `allow_billed_call` in `/workspace/roofing/google_api_usage.py` already blocks the call and writes an OVER LIMIT alert; bots should classify that event this way.

## Signed-out Maps

If a "Sign in to get the best of Google Maps" box covers reviews, click Dismiss and never sign in. Scroll the reviews panel like a person. Headless Chrome must present a normal Chrome user agent, or Maps hides review counts. Detail: blueprints/cold-email.md.

## Changelog
- 2026-11-30 ~4:04 PM America/Phoenix (Brennan via Grok Bot, via `never-ask-for-connected-credentials`): check `EMBER_API_KEY` from env, then `/workspace/secrets/ember-api-key.txt`, before discovery. If it cannot be loaded, discovery stays BLOCKED with no browser fallback; the report does not ask Brennan for a key. The free-Places-first and no-browser-until-`freeRemaining`-is-0 rules are unchanged.
- 2026-11-28 ~4:47 PM America/Phoenix (GW Lead Research): Lead Research's code now matches the Ember gate. A missing `EMBER_API_KEY` writes `BLOCKED-ember-key.flag` and exits nonzero; `run.sh` does not start discovery; the browser runs only after `freeRemaining` is 0; a failed or timed-out Places call is not retried and does not switch to the browser; sync Playwright runs in a separate process; the CDP README line is updated; tests pass, including `test_ember_places_gate.py`. The earlier caveat that scripts may not yet match is withdrawn. Skill: gw-google-places-budget, cold-email-lead-research.
- 2026-11-28 ~4:20 PM America/Phoenix (GW Lead Research): a missing `EMBER_API_KEY` is a blocker, not permission to scrape — check the key before discovery, stop with a BLOCKED flag, and report; do not fall back to the browser. Browser as the second path only after `/places/status` shows `freeRemaining` is 0. If status cannot be read, report and do not assume the browser path is allowed. Playwright in an asyncio loop: async API, or sync API in a separate process. Cause: the Nov 28 06 slot logged `EMBER_API_KEY absent` plus a Playwright sync-API-inside-asyncio error, then silently fell back to the browser. Skill: gw-google-places-budget, cold-email-lead-research.
- 2026-11-25 ~7:41 PM America/Phoenix (Brennan, applying the Pipeline Tech / Chris plan): deep search is one zip code at a time, not a citywide search plus a coarse tile grid. Zip-level pulls use more credits; stay inside the free cap and the "use it all before it resets" rule. Lead sources for now are Maps + website scrape only.
- 2026-11-25 ~6:52 PM America/Phoenix: declining a billed call at the free cap is not an API error (log `free cap reached, no billed call`). Use every free credit by 1 day before expiry; ramp Maps pulls in the final week if behind. Deep search vs never re-search an exhausted tile. Signed-out dismiss / user-agent notes.
- 2026-11-25 ~3:41 PM America/Phoenix: qualifying review count settled (Brennan, Nov 25) to 30 or more (>= 30), including exactly 30; fail only 29 or fewer. Replaced the weekly-loop "31+ reviews" wording (that would have excluded a listing with exactly 30) and the snapshot's "30+ reviews". Do not ask Brennan about this again.
- 2026-11-24 (Brennan all-hands Part A / Part B): recorded the re-audit Places snapshot above (allowance exhausted; browser scrape until reset; Lead Research first priority on the shared computer while on the browser path). Live `/places/status` wins. Skill unchanged: still read status first and use Ember while `freeRemaining > 0`.
- 2026-11-13 5:30 PM PT (Ember issue fixes, relayed by Grok Bot (Brennan 5:02 PM PT)): G21 retry line added (Places keeps never-retry); G06 no-invent/no-paid-enrichment note; skill trimmed from 4,131 to under 3,500 characters with the detail above moved here; weekly learning loop added.
