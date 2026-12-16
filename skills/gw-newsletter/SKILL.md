---
name: gw-newsletter
description: >-
  Use when drafting or editing a single Gorilla Works newsletter issue (weekly
  LinkedIn newsletter, email newsletter, or a blog-to-newsletter cut). One
  tactical idea, 200-300 words, one CTA, a P.S., subject and preheader. For GW
  Social, Blog, and Email Copywriters and Editors. Sequences (welcome, nurture,
  re-engagement) use gw-email-marketing. Use it even if the request just says
  "write this week's issue".
---
# GW newsletter (one issue)
Detail: blueprints/newsletter.md. Copy library: blueprints/email-copy-frameworks.md. Apply `gw-brand-guidelines` (persona reset, inline citations; `brand_check.py --channel newsletter --draft` before handoff), `gw-claims-guardrails`, `gw-qa-gate`. No em dashes, no hashtags. Drafts only; Brennan approves every send. Vendor stats are never cited.

## Why one idea
Owners read this between jobs. One tactic they can use this week earns the next open; a roundup gets skimmed and forgotten. Each issue does one job [Corey Haines `emails`: one email, one job].

## Steps
1. **One idea:** one direct mail tactic the issue's target trade owner can use today (no fixed fencing share: the industry mix follows whichever industries and topics perform best on social, per GW Analytics and GW Engagement data in the weekly loop; mixing industries is fine (Brennan, Dec 15 2026, 4:06 PM PT)). Source from Google PAA and real campaign questions; cut to one.
2. **Goal line first:** what the reader should do after reading, and how we'll know (reply or demo signup by UTM).
3. **Shape:** a reward line first (a one-line tip or quote), then the tactic in 200-300 words (about 200 ideal). Plain words, no "hope you're well" opener. Mobile-check it.
4. **Mix:** about 90% value. **One CTA, one link,** written for this issue's content, with a natural segue from the tip.
5. **P.S.:** the secondary nudge (demo, or "up to $500 off the first campaign" where approved). P.S. lines get read.
6. **Subject and preheader:** keep a recognizable subject series; 3 options under about 50 characters (clear, then curious; no pitch words); a preheader of 90-140 characters written as a second hook, never "View in browser". Sender name stays "Brennan Ursu". One-word vs short subjects are A/B only.
6b. **Coherence check (required, Nov 6 2026):** main point in one sentence first, then read it as the target owner; any miss = rewrite, not polish (full check: `gw-qa-gate` 9; blueprints/brand-content.md).
7. **Process:** voice-riff, then draft (ask for the offer), then the Editor runs `cold-email-editing` sweeps (tone and AI tells) and `gw-qa-gate`.
8. **Link:** UTM per research/utm-link-strategy.md (utm_campaign `<industry>_<type>`, utm_term slug), logged in research/link-log.csv.

## System
- **Weekly,** same day and format; batch several issues; quality beats a fixed date.
- **Segment** by trade, role, size, using the welcome letter answers (`gw-email-marketing`).
- **Hygiene:** easy unsubscribe, opt-out line and the mailing address (`gw-claims-guardrails`). Non-engaged after 3 months go to the re-engagement sequence in `gw-email-marketing`.
- **Measure:** replies, clicks to demo, demo signups by UTM decide; unsubscribes and complaints are guardrails; opens are not used. The list is small, so test topics and offers before subject tweaks.
- **SMART goal** per quarter with Brennan.

## Learning loop
Weekly with GW Analytics (replies, clicks, demo signups by UTM; top and bottom 20% of issues). Log changes in the blueprint changelog.

Related: `gw-email-marketing` (welcome, nurture), `gw-blog-to-social`, `longform-seo-article`, `gw-lead-generation` (clear not clever, reading-level check). Anchor-text ratios now live in `link-building`.

**Fact check (required, Nov 10):** run `gw-fact-check`; every claim, quote, example, and link traced to a real source, or cut.
