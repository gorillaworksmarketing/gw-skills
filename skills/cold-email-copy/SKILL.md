---
name: cold-email-copy
description: >-
  Use whenever a Gorilla Works bot writes a cold email: the reply-first offer
  email 1 (no link), its test arms, subject and the single day-3 follow-up.
  Short permission-ask offer emails; the landing page and video come only after
  a reply. Roofing first, then other trades. Email only, no LinkedIn. Use it
  even if the request just says "write the emails for these leads".
---
# Cold email copy
Spec: blueprint. Apply `gw-brand-guidelines` (`brand_check.py --channel cold-email`), `gw-content-rules`, `gw-claims-guardrails`, `gw-fact-check`; hand to `cold-email-editing`.
**Resumed** (Brennan quote relayed by Grok Bot, Dec 7 7:23 PM PT: "Yes, resume cold email copywriting now").
## Goal
Email 1 earns a **reply**. Never a link, meeting ask, or page click. Video and page are built only after a reply. **Never send an email that contains a link to anyone who has not replied (Brennan, Dec 1).** No URL, domain, `{{page_link}}` or google.com/url wrapper in email 1 or the follow-up.
## Before writing
DBs from **12b**, no hardcoded IDs. Roofing first, plus 12b backfill. Write only where Copywriter = Grok Bot; never touch Claude (Replit) originals. Dedupe first (by email, never company name), then every pipeline field; missing research, Reviews, count, code, or Hunter goes to its owner. Blank Reviews: hold, do not draft. Never on a failed row. **Preflight:** `api-access-guide`. No key asks (`never-ask-for-connected-credentials`). All-fail: Skill Builder and Grok Bot.
## Inputs, format, and rules
- **Offer:** approved Ember Offers & Proof only; an approved offer overrides the no-price and no-offer-amount rules **for that offer only**. Until it exists, only the Dec 1 video-and-page offer, claimed by replying. Never invent or reword; none: hold.
- **Proof:** approved proof from that section only. Until it exists, only the RGR proof line (exact text: blueprint), nothing reworded; number-rule exempt. No other results, names, or numbers.
- **Hook:** targeting, the offer, one verified hook from the website or copied reviews. No AI first-line personalization. Callout arm with no hook: hold that arm.
- **Review quote** (if used): from the copied Reviews, word for word; never a line ending in "…" (pick a full one or hold); cut only with "..."; never reword, fix typo, or merge; max 20 words (pending); name as shown.
- **Copywriter Subject:** only the bare subject (page/video-for-{company} patterns; lowercase except the company name; drop LLC/Inc; 2–5 words plus the name; no labels; blueprint). **Email Copy:** only the plain text the prospect reads (greeting, body, sign-off, optional P.S.). No field labels (blueprint). One offer, one permission-ask CTA; about 30 or 60 words per the arm. Set **Test Arm** on drafting: one of the currently active offers (blueprint).
- Cut: free, guaranteed, discount, click here, sign up. Permission ask, never a meeting ask. "100k" not "100,000"; "$" never touches a number except an approved Ember offer, the exact approved proof line, or a verbatim review quote. No "thousands of other customers", hashtags, em dashes, or AI tells; grade 6-7. Draft only: set Editing; never Ready to Send (editor only), Send, schedule, activate, or mark Published/Building/Built. Attach the `gw-fact-check` table.
- Tests: 3–5 offer versions, only the offer line changes (blueprint).
**Failed check:** Status Failed, Failed - Website, Website Retry, Bad match, or Drop; Hunter-verified only (no catch-all or unknown); active HOLD/FAIL; NQR: recopy; 29 or fewer reviews (>= 30, incl. 30). Continental US only. Never work it.
One threaded day-3 follow-up from the same mailbox if no reply, then stop. Skip on reply, bounce, or unsubscribe. No link. Drafts only. After Ready to Send, never edit the row or Grok Bot's outcome fields (blueprint). **Preview Text** (rich_text; Ember preheader): write the bare preview there, never in the body.
