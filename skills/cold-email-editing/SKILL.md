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
Spec: blueprint; rule source: `cold-email-copy`. Apply `gw-brand-guidelines`, `gw-claims-guardrails`, `gw-fact-check`, `gw-qa-gate`. Never send, schedule or activate.
Named industry (Roofing first) plus backfill only. **Roles:** review Ember templates and rendered send-time samples; never change Copywriter or Email Copy.
**Preflight:** Notion, filtered REST, data source IDs (12b), key rules: blueprint.
## Pass 1: hard fails
Any broken `cold-email-copy` rule or format. Also:
- Any `Label:` line in a subject or copy field (blueprint): hold the row. Empty subject or one breaking the pattern rule; empty **Test Arm** or template preview text = hard fail. Check the template's slot guardrails.
- **Any link before a reply** (URL, domain, `{{page_link}}`, calendar link, or google.com/url wrapper) in email 1 or the follow-up. Open-tracking pixel (stays off).
- **Word count:** mechanical body count; provisional ±10 words, pending Brennan. Every spintax variant must stay in range. Count against **Test Arm**.
- **Review quote** (if used): `cold-email-copy` rules.
- Unsourced/wrong fact, guarantees, ROI, unapproved claims (`[NEED: ...]`); `brand_check.py --channel cold-email` fail.
- Bot-set Status = Send, fields beyond the handoff list, no claim table, more than one follow-up or a non-day-3 follow-up. Generic drafts go back.
**Pass 2-4:** sweeps, panel, retry (blueprint): all 7+, avg 8+; note lowest; max 2 rewrites, then escalate.
## Final copy and handoff
Record the verdict on the template; never write per-lead Edited fields. The template subject is only the bare subject; the template body is only the plain text the prospect reads (no labels). Check **Test Arm** is a currently active offer (fix if wrong) and the template preview text. No fallback to older copy fields. Re-read before writing (queries lag writes a few seconds).
1. **Outreach Email:** one Hunter usable address (Evidence valid ≤6 mo or verifier-deliverable; accept_all false; judge Evidence; blueprint). None: failed (Editor Notes); keep copy.
2. **Landing pages are built only after a reply.** Do not set the Ready trio on first edit. Never write landing-page output fields or Send; never mark Published, Building or Built; never rebuild a live page. (Existing Ready rows stay.)
Writes one at a time, ~350 ms apart, then read back. Status = **Ready to Send** follows the team's own review checks (who sets it is an open question to Brennan); Ember writes each email at send time from its template. An Ember flow needs only Status = Ready to Send plus an Outreach Email; Ember has no edited-copy, review-count (>= 30) or Hunter gate. Held/FAIL templates are not passed. After it, never edit the row or Grok Bot's outcome fields (Status Sent/Positive Reply/Negative Reply/No Response, Email Cycle, Next Contact Date, Offers Sent, Test Arm, Last Email Sent; blueprint).
## Failed rows, steps, stalls
**Failed check:** the `cold-email-copy` list, plus duplicates, and blank Reviews (hold, do not edit). Never work it.
**Complete every step (Brennan):** dedupe first; missing fields: yours, run; else hand to owner. A failure fails the row and stops.
**1-day rule:** edit in 1 day. Stall report (blueprint); never move Status (except the Ready to Send handoff after the team's review checks).
**Follow-ups and output:** One threaded day-3 follow-up, no link, then stop; drafts only. Wording: `cold-email-copy`. No reply-handling. Output: PASS/FAIL, changes, claims, scores, reasons.
