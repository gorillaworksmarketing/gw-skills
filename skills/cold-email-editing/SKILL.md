---
name: cold-email-editing
description: >-
  Use whenever a Gorilla Works editor bot reviews, edits, scores, or approves a
  cold email: reply-first offer email 1 (no link), its test arm, subject,
  follow-up, or any later email before it goes to Brennan. Runs hard fails (no
  link before a reply, word count, subject format, banned words, approved
  offer), Seven Sweeps for email, AI-tell removal, claims and fact checks, a
  1-10 panel score, and the Outreach Email handoff plus the daily stall report,
  then outputs PASS or FAIL with a change log. Use it even if the request just
  says "check these emails".
---
# Cold email editing
Spec: blueprints/cold-email.md; `cold-email-copy` is the rule source for email 1. Apply `gw-brand-guidelines`, `gw-claims-guardrails`, `gw-fact-check`, `gw-qa-gate`. Never send.
**Paused (Brennan, Nov 30):** edit no copy until he says resume.
Work only the named industry (Roofing first), plus 12b backfill. **Roles:** edit both writers' rows (Claude (Replit), Grok Bot); never change Copywriter or Email Copy.
**Preflight:** Notion and filtered REST: `api-access-guide`. Never ask Brennan for a Notion key (`never-ask-for-connected-credentials`). All-fail: Skill Builder and Grok Bot. Status / Landing Page Status: `select`. OCR: `api-access-guide`.
**Data source IDs:** copy from guide 12b; never retype. `data_source_not_found`: re-copy the ID, then report.
## Pass 1: hard fails
Any broken `cold-email-copy` rule or format. Also:
- Any `Label:` line in a subject or copy field (blueprint). Hold the row. Empty subject, or a subject that breaks the pattern rule. An empty **Test Arm** is a hard fail.
- **Any link before a reply** (URL, domain, `{{page_link}}`, calendar link, or google.com/url wrapper) in email 1 or the follow-up. Open-tracking pixel (stays off, pending Brennan).
- **Word count:** mechanical count of the body. Provisional ±10 words, pending Brennan. Every spintax variant must stay in range. Check the count against **Test Arm**.
- **Review quote** (if used): word-for-word, 20-word, and no-line-ending-in-"…" rules in `cold-email-copy` (screenshot optional).
- Unsourced/wrong fact, guarantees, ROI, unapproved claims (`[NEED: ...]`); `brand_check.py --channel cold-email` fail.
- Status = Send, fields beyond the handoff list, no claim table, more than one follow-up or a non-day-3 follow-up. Generic drafts go back.
## Pass 2-4
Sweeps, panel, retry (blueprint): all 7+, avg 8+; note lowest. Max 2 rewrites, then escalate.
## Final copy and handoff
Write only the bare subject to **Edited Subject**; Edited Email Copy is only the plain text the prospect reads (no labels). Verify **Test Arm** (fix if wrong). Never pair originals (no fallback to Copywriter Subject). Re-read the row before a write.
1. **Outreach Email:** one Hunter usable address (Verified, valid, deliverable, `accept_all` false; per-check if present, else top-level; not disposable). None: failed, reason in Editor Notes; keep copy.
2. **Landing pages are built only after a reply.** Do not set the Ready trio on first edit. Never write landing-page output fields or Send; never mark Published, Building or Built; never rebuild a live page. (Rows already Ready stay as they are.)
Writes one at a time, ~350 ms apart, never in parallel, then a read-back. Status stays Editing; Ready never permits a send.
## Failed rows, steps, stalls
**Failed check:** Status Failed, Failed - Website, Website Retry, Bad match, Drop (duplicates too); Hunter not usable; active HOLD/FAIL; NQR: recopy; blank Reviews (hold, do not edit); 29 or fewer reviews (>= 30, incl. 30); outside the continental US. Never work it.
**Complete every step (Brennan):** dedupe first; missing fields: run if yours, else hand to the owner. A failure fails the row and stops.
**1-day rule:** edit in 1 day while copy is not paused. Stall report (blueprint); never move Status.
## Follow-ups, output, loop
One day-3 follow-up, no link, then stop; drafts only. Day-3 wording and test checks: `cold-email-copy`. No reply-handling. Output: PASS/FAIL, changes, claims, scores, skip/fail reasons; never report Ember outputs.
