---
name: cold-email-editing
description: >-
  Use whenever GW Email Editor reviews, edits, scores, or approves a Gorilla
  Works cold email (including the roofing landing-page email), follow-up,
  objection reply, positive-reply draft, or nurture email before it goes to
  Brennan. Runs hard fails, the slot checklist, Seven Sweeps for email, AI-tell
  removal, claims and fact checks, a 1-10 panel score, and the landing-page
  handoff (Outreach Email, Ready) plus the daily stall report, then outputs
  PASS or FAIL with a change log. Use it even if the request just says "check these
  emails".
---
# Cold email editing
Spec: blueprints/cold-email.md; guide v3.22 §0. Apply `gw-brand-guidelines`, `gw-claims-guardrails`, `gw-fact-check`, `gw-qa-gate`. Never send.
Work only the named industry (currently Roofing), plus 12b backfill. **Roles:** edit both writers' rows (Claude (Replit), Grok Bot); never change Copywriter or Email Copy.
**Preflight:** if `NOTION_API_KEY` is unset, fall back per `notion-shared-rate-limit` and report (`api-issue-handling`); Brennan restores it. On that fallback, use view mode, not SQL or rows; core edit queue first; defer the rest and report (`notion-shared-rate-limit`). Before card OCR: `command -v tesseract` or `sudo apt-get install -y tesseract-ocr`.
**Data source IDs:** copy from guide 12b; never retype. On `data_source_not_found`, re-copy the ID before reporting.
## Pass 1: hard fails (blueprint)
- Any `cold-email-copy` slot or hard rule broken.
- **Review quote** not word for word with its screenshot, listing name not the company, "…" text, or over 20 words (count mechanically).
- Unsourced/wrong fact, guarantees, ROI, unapproved claims (write `[NEED: ...]`); `brand_check.py --channel cold-email` fail.
- Status = Send, fields beyond the handoff list, no claim table. Generic drafts go back with a note.
- AI first-line personalization; more than one follow-up or a non-day-3 follow-up; an open-tracking pixel in the copy.
## Pass 2-4
Sweeps, panel, and retry (blueprint): all 7+, avg 8+; explain lowest. Max 2 rewrites, then send Brennan all versions.
## Final copy and handoff
**Edited Email Copy**, same layout, own Subject (never pair originals). Re-read the row before a write. In order:
1. **Outreach Email:** one Hunter usable address (Verified, valid, deliverable, `accept_all` false; per-check if present, else top-level; not disposable). Other address rules: blueprint. None: failed, reason in Editor Notes; keep copy.
2. **Lifecycle Stage** = website, then **Landing Page Input Version** +1 only on first handoff, changed inputs, or Brennan's rebuild ask (blueprint).
3. **Landing Page Status = Ready** LAST: final edit, usable email, code, no active hold, 12b template approved. Ready only hands the row to Ember's page builder; not a send, publish or approval. MISSING (e.g. Fencing): Outreach Email only; flag once per industry.
Trio writes go one at a time, about 350 ms apart, never in parallel, in the order above, then a read-back.
Status stays Editing; Ready never permits a send. Never bulk-Ready. Never write landing-page output fields or Send (list: blueprint); never reset Uncertain to Ready or rebuild a live page.
## Failed rows, steps, stalls
**Failed check:** Status Failed, Bad match, Drop (duplicates too; flag any you notice); Hunter not usable; active HOLD/FAIL in Editor Notes (syntax: blueprint); NO QUALIFYING REVIEW; blank Reviews (hold, do not edit); Review Count 29 or fewer (settled Nov 25: >= 30, incl. 30; do not ask again). Never work it; report why.
**Complete every step (Brennan):** dedupe first; missing fields: run if yours, else hand to the owner. A failure fails the row and stops.
**1-day rule:** edit in 1 day. Stall report (blueprint); never move Status. Grok Bot fixes them. Retries: `api-issue-handling`.
## Follow-ups, output, loop
Follow-ups: one email 3 days later if no reply, then stop; drafts only. Day-3: `cold-email-copy`. No reply-handling. Fencing: blueprint. Output: PASS/FAIL, changes, claims, scores, prepared/skipped/failed reasons; never report Ember outputs. Weekly: blueprint.
