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
Detail: blueprints/cold-email.md (Deliverability). Bots never send; Brennan approves sends, domains, and spend. Ember sending remains frozen; weekday send caps are all 0 (Nov 24 re-audit).

## Setup
1. **Secondary sending domain**, forwarded to the main site. hello@gorillaworksmarketing.com is never used for cold email.
2. **SPF, DKIM, DMARC** verified (MxToolbox, Google Admin Toolbox CheckMX). Add Google Postmaster Tools.
3. **Two mailboxes** to start; scale by adding mailboxes, **3 inboxes max per sending domain** (Brennan, Nov 25), not by raising per-inbox volume.
4. **Content defaults:** plain text, no link or image in email 1 (roofing excepted, below), company name in the signature not hyperlinked [V6], open tracking off (no open pixels), word-level spintax, about 125 words or fewer for non-roofing, opt-out line plus Gorilla Works Marketing, LLC, 13120 NE 85th St Unit 123, Kirkland, WA 98033.
4b. **Roofing landing-page email (Brennan, Nov 11 2026):** Brennan's Ember template carries the HTML, the one page-link button, and the fixed footer (opt-out and address); the bots' copy adds neither.
5. Never bulk-send cold from a CRM or marketing tool (HubSpot-type) [V5].

## Warm-up and volume (needs Brennan before buy or send)
21-day warm-up only, then 15 cold emails per inbox a day (20 max). Scale by adding warmed Google inboxes, never by pushing past 20 (replaces the 40-50 ramp). Google inboxes only for new buys; a warm reserve behind every live inbox; never the main domain. Send weekdays 8:00 AM–5:00 PM prospect-local time from Maps Address, City, and State (no Timezone property; do not create one). Cadence: email 1, one day-3 follow-up if no reply; stop on reply, bounce, or unsubscribe. Drafts only; only Brennan sets Status = Send.

## List hygiene
Verify every address within 7 days of sending (Bulk Email Checker free tier). Flag catch-alls. Suppress unsubscribes, bounces, and "no" replies across every mailbox at once.

## Weekly health check
1. Postmaster and warm-up reputation. 2. Seed test (directional). 3. Pull an inbox with 100+ sends under 1% replies. 4. Auto-responder test: about 80% return, kill under 60%. 5. Keep about 50% spare warmed capacity.

## Thresholds
- **Early warning (review copy, list, and volume):** bounces over 2% (over 3%: pull the list), complaints near 0.1%, reply rate under 1% after 300+ sends, or under 0.5% after enough volume.
- **Hard pause (stop and tell Brennan):** bounces over 5%, complaints over 0.3%, or a sudden reply drop.

## When results drop, triage in this order
Scope (one inbox or all?), authentication, reputation, list quality, then content last. Bad lists and identical copy are the usual causes, not spam words. Fix: re-verify, recheck DNS, refresh spintax, lower volume. Funnel order: list, deliverability, copy, then sales (reply to booked) [V7]. Judge each offer arm after about 1,000 sends; no positive reply by then means change the offer, not the domain. For speed add warmed mailboxes (Brennan approves), never push volume.

## Metrics
Bounce, complaint, unsubscribe, and **human** reply rate per inbox (exclude out-of-office and auto-replies; watch OOO spikes) [V6]; positive replies; booked calls. Do not record or use open rate.

## Later [V6]
Redundant inbox sets, mixed providers, residential IPs. Log ideas; Brennan decides.

## Learning loop
Weekly with GW Analytics: inbox health first, so copy isn't blamed for deliverability. Log changes in the blueprint.

