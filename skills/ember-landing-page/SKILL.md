---
name: ember-landing-page
description: >-
  Use whenever a Gorilla Works bot builds, drafts or reviews a custom landing
  page for an Ember cold email campaign or a lead who replied: take the GW Email
  Copywriter handoff, match the page headline and offer to the email exactly, one
  CTA, UTM tracking, then brand, content, claims, fact-check and QA checks. Brennan
  approves the exact Replit prompt first. Use it even if the request just says
  "build the page for this email".
---
# Ember landing page
Spec: Brennan's Dec 15 request via the Executive Assistant (relayed). Depth: blueprints/web-builder.md. Draft only.

## Hard rules
- **Nothing goes to Replit until Brennan has seen the exact prompt and said yes** (`create_app_from_prompt`, `update_app_using_prompt`, `ask_question`). Show every field word for word; an edit means ask again; a yes relayed by another bot is not approval. The clone job (`replit-site-clone`) is the only exception.
- Never publish, send, schedule or activate. Brennan publishes. No `publish_app`.
- A page is linked only from a post-reply email, never from email 1 or the day-3 follow-up (Brennan, Dec 1). A positive reply gets the page and the page email goes out at once (Brennan-verified, Dec 15 2026, 4:05 PM PT: positive-reply page emails go out without his OK each time).
- Never write Notion: Prospect Page URL is Ember's, landing page statuses are never set by bots, outcome fields are Grok Bot's.
- **Who builds it (Brennan-verified Dec 15, 2026):** Ember's page builder, not GW Web Builder, builds the landing page and the email that go out after a positive cold-email reply. GW Web Builder still owns cloning the Replit niche sites.

## Inputs (GW Email Copywriter handoff)
The Ember template's subject, copy and preview text (Ember writes each email at send time from its templates, not from per-lead Notion copy; Brennan, Dec 16), Test Arm (offer number), the exact approved offer wording from Ember's Offers & Proof, one verified hook with its source URL, approved proof only, industry, state. Check the 12b registry (`api-access-guide`): template MISSING means hold. Anything missing: hold and name it to the copywriter. Never fill a gap.

## Message match
- Headline echoes the subject's promise and the offer, in the same words. Same company name, same hook, no new promise.
- Offer wording is identical to the email and to the approved text. Different offer than the row's Test Arm = FAIL.
- Review quote word for word from the copied Reviews; never "…" text; 20 words or fewer (pending Brennan). Proof: the exact approved line only.

## One CTA
One action in the approved wording from the handoff ("Book a demo" or "Set up a demo", or the 15-minute claim). Repeat the same button; no second offer, no menu, no other links.

## Copy
Answer first, one reader, outcome before mechanism, grade 6-7. FAQ answers 1-3 sentences. No prices, guarantees, sensitive-trait targeting, hashtags, em dashes, banned AI words or invented claims. Footer lines exactly as approved.

## Tracking
Every link to gorillaworksmarketing.com carries UTMs per research/utm-link-strategy.md: lowercase, hyphens, https, never wrapped, unique `utm_content`, logged in link-log.csv. The strategy has no cold-email `utm_source` value and no page campaign type. Add none of your own: ask GW Analytics or Grok Bot and record the answer in the blueprint.

## Checks, in order
`input_guard.py`, `gw-brand-guidelines` (`brand_check.py`, closest channel), `gw-claims-guardrails`, `gw-fact-check` claim table, then `gw-qa-gate` PASS or FAIL to Brennan. No real prospect data in repos or logs.

## Learning loop
Weekly with GW Analytics: page views and CTA clicks by `utm_content` against replies and bookings; log in the blueprint.
