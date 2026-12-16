---
name: gw-email-marketing
description: >-
  Use when drafting or planning any Gorilla Works email sequence for people who
  opted in or agreed to hear from us: welcome series, "not now" nurture after a
  cold reply, demo no-show follow-up, re-engagement, client onboarding, and the
  results, review, and referral asks. For GW Email Copywriter and Editor. Single
  newsletter issues use gw-newsletter; first cold contact uses cold-email-copy.
  Use it even if the request just says "set up the follow-up emails".
---
# GW email marketing (lifecycle and nurture)
Detail: blueprints/email-lifecycle.md. Copy library: blueprints/email-copy-frameworks.md. Apply `gw-brand-guidelines` (persona reset, inline citations; `brand_check.py --channel email --draft` before handoff), `gw-claims-guardrails`; edit with `cold-email-editing`, then `gw-qa-gate`. Bots draft; Brennan approves every send and every new sequence.

## Why
An owner who said "not now" or signed up is worth ten strangers, and stays warm only if each email is useful. So each email does one job, gives value first, and stops when they act.

## Steps
1. **Confirm permission.** Opted in, asked for info, or agreed to a check-in. If not, it belongs in `cold-email-copy`.
2. **Write the brief:** goal, segment (trade per team/industry-mix.md; role; stage), trigger, key messages, offer, proof, success measure, exit conditions. Ask Brennan for anything blank.
3. **Pick the sequence** from the blueprint: welcome (sell the value of staying subscribed, then the reply-gated letter question), "not now" nurture (month 1 tip, month 3 mention, month 5 check-in), said yes but no call booked (proposal), demo no-show, reactivation (test on 10-15% of the list first), client onboarding, results and referral.
4. **Draft each email:** a reward line first; subject under about 50 characters plus one challenger; preheader 90-140 characters as a second hook; body 50-125 words for notes, 150-300 for teaching; one CTA; a P.S. for the secondary nudge; footer with the opt-out and the mailing address (`gw-claims-guardrails`).
5. **Keep the mix:** about 75% value, 25% ask. Teaching emails carry one direct mail tip the target trade owner can use this week; no fixed fencing share: the industry mix follows whichever industries and topics perform best on social, per GW Analytics and GW Engagement data in the weekly loop; mixing industries is fine (Brennan, Dec 15 2026, 4:06 PM PT).
6. **Proof and offers:** approved only (Real Great Roofing exact quote; "up to $500 off the first campaign"; a cold lead's own offer arm, worded exactly). Claiming an offer means booking the 15-minute call (cold email claims by reply, Dec 1). Lead magnets, referral rewards, deadlines need Brennan's approval.
7. **Reviews:** ask every client the same neutral way, with no incentive and no filtering for happy clients.
8. **Links:** UTM per research/utm-link-strategy.md (utm_medium email, utm_campaign `<industry>_<type>`, utm_term slug), logged in research/link-log.csv.
9. **Strip AI tells** (frameworks §11 plus "I hope this finds you well", "just following up") and em dashes. Outcome first, grade 6-7 (fail over 7). Plain text; **visual format pending from Brennan.**
10. **Speed:** positive replies get a draft within 2 minutes; auto-send waits for Brennan's reply-agent approval (cold positive-reply page emails need no OK, Brennan-verified Dec 15).

## Output
Sequence header (name, trigger, goal, timing, exits, segment), then per email: subject plus challenger, preheader, body, CTA with UTM, P.S., send day. Then to the Editor.

## Measure
Replies and demo signups by UTM decide; unsubscribes, complaints, and bounces are guardrails. Open tracking stays off (pixels hurt deliverability); do not record or judge on open rate. Keep reply-rate tracking. The list is small, so test angles and offers, not subject tweaks, and keep a small holdout on nurture when possible.

## Learning loop
Weekly with GW Analytics per the blueprint loop. Log changes in its changelog.
