---
name: gw-google-places-budget
description: >-
  HARD REQUIREMENT for every Gorilla Works lead lookup (discovery, review count,
  rating, reviews, address, Place ID): use up the free Google Places allowance
  (via Ember) before any browser or signed-out Maps scrape, every month, without
  ever going over, and capture the same full field set whichever path is used.
---
# Google Places budget: allowance first, browser second (HARD RULE)
Brennan's rule (Nov 13, 2026): **use all of the free Google Places allowance each month before the browser.** Detail: blueprints/google-places-budget.md.

## Same full record on every path (HARD RULE, Nov 13)
Every path (Ember Places, signed-out browser, or both) gives the same complete record:
- Business name, Google Place ID (dedupe on insert), Maps listing URL, full address, city and state, service-area flag
- Phone and website; rating and live review count
- Reviews: every first-page review at create and enrich, no cap (Dec 4 4:11 PM PT; supersedes Dec 1), with screenshot proof
- Description (Google editorial or Maps), primary and other categories
- Hours, business status, price level, photo count, attributes when shown
- From the company website: every published email, extracted text, business LinkedIn and Facebook links

If a path misses a field, fill it from the other path or the site. A row is complete only when every field is filled or marked not available. Never overwrite a filled field with a blank, invent a value, or pay for enrichment (v3.22 0.5).

## Source of truth
- Places runs through Ember (`EMBER_API_KEY`; base URL: blueprint). Never print the key. Check the key before discovery; if missing, stop with a BLOCKED flag and report (`api-issue-handling`); do not fall back to the browser.
- `GET /places/status` is free (fields: blueprint). Read it at the start of every run and before each batch. Ember's rolling ~32-day window is the binding limit, not the month.
- Keep a ledger of every billed call (date, endpoint, result); `/places/status` wins.

## Order of lookups
1. **Places first.** While `freeRemaining > 0`, use `POST /places/search` (up to 20 businesses = 1 credit; fields: blueprint). `GET /places/{placeId}` only when it adds a field and credits allow.
2. Max value per credit: full pages of qualifying businesses (trade plus zip, >= 30 reviews; settled Nov 25). Search every ZIP, one at a time (`cold-email-lead-research`); never re-search an exhausted zip or variant.
3. **Browser second:** signed-out Maps scrape only after `/places/status` shows `freeRemaining` is 0; log the reason. A missing `EMBER_API_KEY` is a blocker, not scrape permission.
4. Browser use where Places can't do the job (review screenshots, missing fields, first-page review gaps) is not a fallback.

**Reviews (Dec 4 4:11 PM PT; supersedes Dec 1 up-to-10):** at create and enrich, copy every first-page review, any stars, no filter, no cap; no More reviews, next page, or Search dialog. A short set (1–3) is never Failed. 30+ gate and blank-Reviews hold stay. Never sign in. (blueprint)

## Never go over
- Before each billed call, check it fits `freeRemaining`; never go past the free limit; respect perMinuteLimit. 300/day does not override this cap.
- Never retry a failed or timed-out Places call (it still uses a credit) and do not switch to the browser: log it, read back `/places/status` and the ledger. Only free `/places/status` reads may retry (429 Retry-After; 409/5xx up to 3).
- Over the free limit: tell Brennan right away (usage vs. limit) and stop billed calls.
- A guard that declines a billed call at the free cap is not an API error: log `free cap reached, no billed call`, not an outage (`api-issue-handling`).
- Use every free credit by 1 day before expiry (pacing: blueprint).

**Report:** every run logs credits used and remaining, plus browser lookups and why. Weekly: blueprint.
