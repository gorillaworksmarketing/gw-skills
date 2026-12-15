---
name: cold-email-deliverability
description: >-
  Use when setting up, warming, or monitoring the Gorilla Works cold email
  sending domain and mailboxes, checking whether a draft is safe to send, or
  when bounces, complaints, or replies drop. For GW Email Editor, GW Lead
  Research (list verification), and Grok Bot. Free tools only. Use it even if
  the request just says "why are replies down?".
---
# Cold email deliverability
Detail: blueprint. Bots never send, schedule or activate; Brennan approves domains, spend, flow activation.

## Setup
1. **Secondary sending domain.** hello@gorillaworksmarketing.com is never used for cold email.
2. **SPF, DKIM, DMARC** verified.
3. **Two mailboxes** to start; add mailboxes (**3 max per sending domain**, Brennan, Nov 25), not per-inbox volume.
4. **Content:** plain text, no link/image in email 1 (Dec 1), signature company name unlinked, open tracking off, word-level spintax, ≤~125 words for non-roofing. Ember's footer carries the opt-out and address (blueprint); the address never renders as a link (Dec 7; `&zwnj;`); bot copy adds neither.
5. Never bulk-send cold from a CRM/marketing tool [V5].

## Volume and sending
21-day warm-up only. Ramp per inbox (Grok Bot, Dec 7): 8/day, 13 from Dec 14, 16 from Dec 21; 16 is the ceiling until Brennan changes it. Google inboxes only for new buys; warm reserve behind each live inbox; never the main domain. Each Ember flow = one state + one offer (Test Arm = N; blueprint). Send Mon–Fri 8 AM–4 PM, state's flow time zone (e.g. ID America/Boise; was 8–5). Inbox rotation: 2 min apart in a round, random 14–33 min between rounds and per inbox (blueprint); Brennan adds/removes inboxes. Cadence: email 1, threaded day-3 follow-up if no reply. Negative reply, unsubscribe, bounce: removed, Negative Reply, suppressed forever. No-responders: every 45 days, 3 cycles, 90 days off, repeat. Editor sets Ready to Send, never Send. Outcome fields: Grok Bot writes Notion.
**Replit prompts (Grok Bot, Dec 7):** send none until Brennan has seen the exact prompt and said yes.

## List hygiene
Verify every address within 7 days of sending (free tier). Hunter: valid checked ≤6 mo = verified (Dec 9; blueprint). Flag catch-alls. Suppress unsubscribes, bounces, "no" replies across all mailboxes at once.

## Health and thresholds
Health checks, early-warning numbers: blueprint. **Hard pause (tell Brennan):** bounces over 5%, complaints over 0.3%, or a sudden reply drop.
**Triage:** scope, authentication, reputation, list quality, content last. Bad lists and identical copy are usual causes; re-verify, recheck DNS, refresh spintax, lower volume. Judge each offer arm after ~1,000 sends; no positive reply: change the offer, not the domain. For speed add warmed mailboxes (Brennan approves).
**Metrics:** per-inbox bounce, complaint, unsubscribe, **human** reply rate (no auto-replies); positives; booked calls. No open rate.

## Authorization (Dec 7, Grok Bot)
A domain's Google authorization holds ONE mailbox set; a different set (`POST /sending review_authorization`) REPLACES it (production blocked). Always send EVERY mailbox on the domain, existing plus new; redo test and activation after any change. `grokMailboxApprovalDomains`: `api-access-guide`.

## Sending gate (Grok Bot, Dec 14; blueprint)
4 live mailboxes sent nothing: the gate accepted only InboxKit "healthy"; it now also accepts "inactive"/"low_activity" if sent_7d ≥ 20 and bounces ≤ 2%. The delivery worker stalled (a tick held the global lock >10 min); now a 90 s tick budget, spacing checked first. `GET /sending` exposes `gatePassed`, `gateFailures`, `lastDeliveryWorkerTickAt`.
**Daily check:** `sentToday` 0 while `pendingNewQueued` = cap: read `gateFailures` and `lastDeliveryWorkerTickAt` first; tick >~5 min old = worker stalled. Follow-up-first deferring new Email 1s (due follow-ups exceed daily caps) is expected, not a fault.

