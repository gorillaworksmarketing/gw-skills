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
Detail: blueprint. Bots never send, schedule or activate (only the approved Ember flow sends); Brennan approves domains, spend and flow activation.

## Setup
1. **Secondary sending domain**, forwarded to the main site. hello@gorillaworksmarketing.com is never used for cold email.
2. **SPF, DKIM, DMARC** verified (MxToolbox, Google Admin Toolbox CheckMX).
3. **Two mailboxes** to start; add mailboxes (**3 inboxes max per sending domain**, Brennan, Nov 25), not per-inbox volume.
4. **Content:** plain text, no link or image in email 1 (Dec 1), signature company name unlinked [V6], open tracking off, word-level spintax, about 125 words or fewer for non-roofing. Ember's footer carries the opt-out and address (CAN-SPAM text: blueprint), and the address never renders as a link (Brennan, Dec 7; `&zwnj;`); bot copy adds neither.
5. Never bulk-send cold from a CRM or marketing tool (HubSpot-type) [V5].

## Volume and sending
21-day warm-up only. Warm-up ramp per inbox (Grok Bot, Dec 7; replaces 15/day, 20 max): 8/day, 13 from Dec 14, 16 from Dec 21 (a routine steps it up); 16 is the ceiling until Brennan changes it. Google inboxes only for new buys; a warm reserve behind each live inbox; never the main domain. Each Ember flow = one state + one offer (several per state possible; Test Arm = N picks it; blueprint). Send Mon–Fri 8 AM–4 PM in the state's one flow time zone (zone covering most of its leads; e.g. ID America/Boise, AZ America/Phoenix; was 8–5). Inbox rotation: 2 min apart in a round, random 14–33 min between rounds and per inbox (Ember enforces; blueprint); Brennan adds/removes inboxes. Cadence: email 1, threaded day-3 follow-up if no reply. Negative reply, unsubscribe or bounce: removed, Negative Reply, suppressed forever. No-responders: every 45 days, 3 cycles, 90 days off, repeat. The editor sets Ready to Send, never Send. Outcome fields: Grok Bot writes Notion (blueprint).
**Replit prompts (agent-reported, Grok Bot Dec 7 8:10 PM PT):** send none until Brennan has seen the exact prompt and said yes.

## List hygiene
Verify every address within 7 days of sending (Bulk Email Checker free tier). Flag catch-alls. Suppress unsubscribes, bounces, and "no" replies across every mailbox at once.

## Health and thresholds
Health checks, early-warning and hard-pause numbers: blueprint. **Hard pause (tell Brennan):** bounces over 5%, complaints over 0.3%, or a sudden reply drop.
**Triage:** Scope (one inbox or all?), authentication, reputation, list quality, content last. Bad lists and identical copy are the usual causes; re-verify, recheck DNS, refresh spintax, lower volume. Funnel: list, deliverability, copy, sales [V7]. Judge each offer arm after about 1,000 sends; no positive reply: change the offer, not the domain. For speed add warmed mailboxes (Brennan approves).
**Metrics:** per-inbox bounce, complaint, unsubscribe, **human** reply rate (no out-of-office/auto-replies) [V6]; positives; booked calls. No open rate.

## Authorization (Dec 7, agent-reported by Grok Bot)
A domain's Google authorization holds ONE mailbox set. Sending a different set (`POST /sending review_authorization`) REPLACES it and changes the fingerprint, so production drops to blocked (deliveryReady false). Always send EVERY mailbox on the domain, existing plus new; redo the controlled test and activation after any change. `grokMailboxApprovalDomains` lets the grok key set warmupComplete and sendingEnabled (`api-access-guide`).

