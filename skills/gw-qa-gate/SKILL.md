---
name: gw-qa-gate
description: >-
  Use as the final pass/fail check on any Gorilla Works post, reply, article, or
  email before it goes to Brennan for approval. It runs the brand check and
  retry loop, the two-tier QA standard, the Social Editor rulings, the content rules, link/UTM logging, and
  platform format checks, and outputs PASS or FAIL with fixes. Use it even if
  the request doesn't name the skill.
---
# Gorilla Works QA gate
Sources: §0A/§10, brand/content/claims, UTM, blueprint.

## Checks
0. **Brand check:** `scripts/brand_check.py --channel <ch>` passes; input guard ran on sources. Fail = retry loop.
1. **BLOCKED** (any hit = FAIL): the blocked list in `gw-claims-guardrails`.
2b. **No made-up facts (Nov 10):** `gw-fact-check` claim table attached, every row verified or cut. Invented/unverified claim, quote, example, or broken link = FAIL.
2. **Stats:** every number has a V or S stat-log ID or approved fact, and an inline citation (`gw-claims-guardrails`). F or missing = FAIL.
3. **Price:** any price or cost ($0.78, "under $1", "as low as", stamp comparison, per-piece or plan price) = FAIL. Approved offers as worded OK; Ember offer amount OK for that offer only. Verbatim third-party reviews/quotes exempt.
4. **Real Great Roofing:** the exact quote only, one client's result, no campaign details. "Thousands of other customers" = FAIL.
5. **Content rules:** no banned lines, hashtags, or "you need a list"; custom mail first; brand voice, persona reset, no AI tells or clichés (`gw-brand-guidelines`; em dash = FAIL). Mix per team/industry-mix.md.
6. **Links/UTM:** every gorillaworksmarketing.com link per research/utm-link-strategy.md (blog content links: utm_campaign=blog-<industry>, blog-general if none, slug in utm_content; social links: utm_campaign=<industry>_<type>, utm_term=<slug>, unique utm_content; Brennan-verified Dec 15; lowercase; blog internal/canonical clean) with **a row in research/link-log.csv**. Lead-gen posts carry the /book-demo UTM link. Missing = fix first. No link in roofing email 1 before a reply.
7. **Platform format** (guidelines §8): LinkedIn no GW self-tag on top (other-company tags stay); X replies under 240 characters, spelled-out numbers, "X" not "Twitter"; Reddit promo limits; no cross-platform duplicates.
7b. **Long-form:** information gain, "search over" test, 5-10 in-body internal links (aim for 10), grade 6-7, a human edit (fully automated AI = FAIL).
7c. **Email:** honest subject from Edited Subject, not the copy body (pattern rule: blueprint; no fake Re:/Fwd:), sender Brennan, one ask. Any `Label:` line in subject or copy = FAIL; hold the row. Empty Test Arm = FAIL. **Roofing cold email** (blueprint): reply-first, no link before a reply. ±10 words provisional, pending Brennan. No AI first-line personalization. Review quote over 20 words = FAIL (pending Brennan). Open-tracking pixels = FAIL. Pipeline/Chris vendor stats = FAIL. Opt-out and address sit in Brennan's Ember footer. Other emails: opt-out plus the Kirkland address in `gw-claims-guardrails`. Cold/nurture emails need a `cold-email-editing` PASS.
8. **Confidential:** no client data/internals.
9. **Coherence (Nov 6):** read as the target owner: each line follows, no self-contradiction, plain stats, no jargon, one-sentence main point. Miss = FAIL: rewrite.

## Retry loop (`gw-brand-guidelines` §9)
Check-0 or judge fail: run the loop in `gw-brand-guidelines` §9 (judge never the writer; max 2 rewrites, then escalate to Brennan with all versions).

## Output
PASS or FAIL; each issue (rule, quote, fix); stat IDs and link-log rows; open questions for Brennan. Log in the QA Decision Log; Brennan's edits become lessons. **Never publish**; Brennan approves.

Oct 19 FAILs (utm_source, campaigns, retired hook, forced reply URLs, live banned lines, 75/25): blueprints/brand-content.md.

Learning loop: weekly FAIL reasons go to writer skills and the QA log.
