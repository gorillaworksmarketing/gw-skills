---
name: gw-skills-index
description: >-
  Use at the START of every session by every Gorilla Works bot: the master index
  of all GW skills, when to use each, and which bot uses it. Check it first,
  then load matching skills. Use it even if the request
  doesn't name a skill.
---
# GW skills index
**Standing rules:** (1) Check this index at session start; load matching skills and `never-ask-for-connected-credentials`. (2) Merge new training files into the matching skill and blueprint at session start. (3) Bots never send, post, file or pay; Brennan approves. (4) Depth file pointers: blueprints/skills-index.md. (5) Each SKILL.md ≤3,500 characters; overflow to blueprints/. (6) Source of truth: gorillaworksmarketing/gw-skills; GW Skill Builder pushes changes.

## Shared (all bots)
`never-ask-for-connected-credentials`: every bot, at run start. Never ask Brennan for a credential we already have, and never tell him one is missing. `api-access-guide`: before any GW API or connector call; run-start key check (scheduled, routine, or detached jobs too) and OCR preflight. `api-issue-handling`: any API error: classify, handle or report; never leave silent. `notion-shared-rate-limit`: any Notion read or write; shared Ember limit; Notion access is env, then the file, then the connector. `gw-brand-guidelines`: every bot, every piece. `gw-content-rules`: any GW copy; mandatory rules and the AEO/FAQ pattern. `gw-claims-guardrails`: any claim, price, testimonial, or competitor mention. `gw-fact-check`: every piece, writer and editor; claim table; nothing invented. `gw-qa-gate`: the final pass/fail before approval. `gw-lead-generation`: anything meant to generate leads or demos. `gw-lead-magnets`: lead magnets, front-end offers (approval first). `gw-skills-index`: this index.

## Blog and long-form
`blog-keyword-research`: Research. Semrush keywords (only source) by intent; plus Video Research. `blog-brief-writing`: Research/Copywriter. Briefs from Semrush + Video Research. `video-research`: Video Research / Blog Research. Main brief input; transcripts to info-gain briefs. `longform-seo-article`: Copywriter. Blog, Medium, Substack drafts. `gw-longform-editor`: Editor. Final edit, sweeps, links, QA. `ai-search-visibility`: GEO: get named, cited, recommended in AI answers. `gw-newsletter`: Copywriter/Editor. One newsletter issue.

## Social
Research: `social-platform-research-brief` (weekly brief), `community-mapping` (where owners talk), `competitor-content-mining` (competitor content), `stat-sourcing-and-verification` (verify, log stats). Copywriter: `gw-x-post` (X framework), `gw-linkedin-post` (LinkedIn framework), `gw-blog-to-social` (cut a blog into posts). Editor: `gw-x-editor` (final X copy), `gw-linkedin-editor` (final LinkedIn copy).

## Engagement
`social-reply`: X and LinkedIn replies. `reddit-comment`: Reddit comments and posts. `facebook-group-post`: Facebook group posts. `gbp-post`: GBP posts and review replies.

## Backlinks
`link-building`: free link tactics, E-E-A-T, logs.

## Analytics
Detail: blueprints/skills-index.md.

## Cold email
`cold-email-lead-research`: Lead Research. Account briefs, verified hooks, CRM. `cold-email-copy`: Email Copywriter. Cold emails, follow-ups, objection replies (email only). `cold-email-editing`: Email Editor. Hard fails, Seven Sweeps, scoring, PASS/FAIL. `cold-email-deliverability`: Email Editor, Grok Bot. Domain, warm-up, stop-loss. `gw-email-marketing`: Email Copywriter/Editor. Welcome, nurture, re-engagement, client emails. `hunter-notion-save-recovery`: Grok Bot. Held Hunter-to-Notion saves. Guide v3.22 §0 contract: blueprints/skills-index.md.

## Finance
`gw-bookkeeping`: receipts, close, 1099s, categories.

## Operations
`gw-executive-assistant`: ops tasks; never finance.
