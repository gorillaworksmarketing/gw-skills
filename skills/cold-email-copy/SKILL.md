---
name: cold-email-copy
description: >-
  Use whenever GW Email Copywriter writes a Gorilla Works cold email: the
  roofing landing-page email (personal page click), subject and preview,
  follow-ups, or objection replies (roofing first, then other trades). Built on
  Brennan's format spec, cold-email training and videos. Email only, no
  LinkedIn. Use it even if the request just says "write the emails for these
  leads".
---
# Cold email copy
Spec: blueprints/cold-email.md. Apply `gw-brand-guidelines` (`brand_check.py --channel cold-email`), `gw-content-rules`, `gw-claims-guardrails`, `gw-fact-check`; hand to `cold-email-editing`. Brennan sends.
## Goal
One job: a click to the company's personal page. No call booking, "reply yes", or offer amounts. Never greeting, checklist, channel strip, signature, or footer (Ember HTML).
## Before writing
Brief from lead research. **No hook: hold, say why.** DBs from **12b**, no hardcoded IDs. Draft only for the named industry (currently Roofing), plus 12b backfill. Missing 12b email template: hold only that industry's rows; flag once.
**Roles (0.8):** write only where Copywriter = Grok Bot; never touch Claude (Replit) originals. Editor edits both.
**Complete every step:** dedupe first, then every pipeline field; missing research, Reviews, count, code, or Hunter goes to its owner first. Blank Reviews: hold, do not draft. Never on a failed row; a failure fails the row and stops.
**Preflight:** if `NOTION_API_KEY` is empty, load `/workspace/secrets/notion-api-key.txt` silently (never print it; see `api-access-guide`). When the key is available, use filtered REST through the shared limiter; `user-Notion` only if the file is missing or the key returns 401. Never ask Brennan for a Notion key (`never-ask-for-connected-credentials`). All-fail: Skill Builder and Grok Bot. Fallback: core draft pull, then Hunter-fail; defer and report the rest. View mode untested.
## Slots
**Email Copy**, plain text, one labeled line per slot, in order:
1. **Subject:** short, with the company name. No fake Re:, urgency, or pitch words.
2. **Preview:** under 90 characters.
3. **Eyebrow:** "<Review Count> Google reviews at <Rating, 1 decimal>".
4. **Headline:** 3-8 words, verified hook.
5. **Review quote:** complete ★5 only (`★5 |`), word for word; never "…" text; cut only with "..."; never reword, fix typo, or merge. Max 20 words.
6. **Review name:** exactly as the source shows it.
7. **Body paragraph 1:** 25-40 words: verified details, then nearby homes needing that work.
8. **Body paragraph 2:** fixed sentence; only the short company name changes.
9. **Proof line:** exactly `Real Great Roofing: "$90,000 in leads from just one mail drop."`, nothing added.
10. **CTA:** `See my page -> {{page_link}}`; confirmed Ember URL only; never invent a URL; no google.com/url wrapper. Other trades: no email-1 link.
## Hard rules
- No price or cost wording (examples: blueprint); only the proof line has a dollar figure; review quote exempt.
- Never "thousands of other customers".
- No hashtags, em dashes, AI tells, clichés; grade 6-7
- Draft only. Never Status = Send or Ember send settings. Set Editing; no other workflow field.
- Chris format (blueprint): no AI first-line personalization; verified facts as variables. Roofing email 1 keeps these slots.
- Coherence check; attach the `gw-fact-check` table.
## Failed rows
**Failed check:** Status Failed, Bad match, Drop (incl. duplicates); Hunter invalid or no usable verified email; active editor HOLD/FAIL (blueprint); NO QUALIFYING REVIEW; 29 or fewer reviews (Nov 25: >= 30, incl. 30; do not ask again). Never work it; report why. Others: 1-day stall reports (blueprint); Grok Bot fixes.
## Follow-ups
Follow-ups: one day-3 email if no reply, then stop. Skip on reply, bounce, or unsubscribe. Drafts only; never auto-send or Status = Send. No reply-handling. Day-3, Fencing, weekly loop: blueprint. Do not judge on opens.
