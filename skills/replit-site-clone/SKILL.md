---
name: replit-site-clone
description: >-
  Use whenever Brennan gives GW Web Builder (or any bot) a new domain for a
  Replit niche site, or asks to clone, remix, copy or relaunch one of his sites
  (mailforfencing.com, mailforroofers.com, mailroofers.com, fencingmailpros.com):
  copy the most recently built site with create_app_from_prompt and sourceReplId,
  rewrite every piece of text so it is original, reconnect integrations, check
  blog auto-publish, sitemap, robots and canonicals, then ping Brennan to publish
  and connect the domain. Use it even if the request just says "set up the new site".
---
# Replit site clone
Labels, depth, weekly loop: blueprints/web-builder.md. Apply `api-access-guide`, brand, content, claims, fact-check and QA skills.

## Core rule (Brennan-verified, 11:21 AM PT): "ESPECIALLY the copying identically the format of other websites we've built."
A clone keeps the source site's **format, layout, page structure, sections and design exactly the same**. **Only the text changes**: brand name, domain, copy and SEO metadata get original wording, so there is no duplicate content. Never change design, layout, colors or sections. In the logo, swap only the brand-name text.

## Rules (Brennan's spec, relayed)
- **No prompt approval for this clone job** (replaces the general rule for cloning only). Ember landing pages and all other Replit builds still need his yes on the exact prompt.
- New domain: copy **all** the code of the **most recently built** site at once. Always the newest; never ask.
- **Never publish** (no `publish_app`). Brennan does DNS, domain connection and publishing. Never read, print or ask for secret values.
- Edit only the new clone, never the source app.

## Pointer
Private file: `/cursor/stores/store-64a113bb-11d0-4ce0-98d5-988465b287d9/web-builder/most-recent-site.md` (no replIds in the repo). Read it first; confirm the replId with `search_apps`. If Brennan names a newer site, use it. **After each clone, set the pointer to the new site** (domain, replId, date); old row stays as history.

## Steps
1. **Clone:** read the source's files (`list_app_files`, `read_app_file`), then `create_app_from_prompt` with `sourceReplId`, `app_stack` "react_website", `userSpecifiedAppName` only if Brennan said it, `appDescription` (domain, brand, core rule, text brief). Never guess the app URL.
2. **Rewrite all text, nothing else** (`update_app_using_prompt` on the clone): brand name (and brand-name text in the logo), headlines, body, CTAs, meta titles and descriptions, schema, OG and Twitter tags, blog posts, city and industry pages, contact info (Brennan's only), legal pages, alt text, slugs. **Never raw-copy.** GW Blog Research can supply text. Keep the purpose: presenting email and direct mail offers; "showcase" stays banned.
3. **Reconnect:** a remix copies secret values and database rows, never integrations. Reconnect Ember, analytics, forms, blog auto-publish; every secret name and URL must point at the new site. Copied posts, leads and form rows are old-site data: remove or rewrite.
4. **SEO:** auto-publish to the new site only; sitemap, robots, canonicals on the new domain, no old domain; unique titles and descriptions.
5. **Check:** `gw-fact-check` table, no prices, `gw-qa-gate` PASS, layout matches the source.
6. **Ping Brennan once** (preview URL, changes, his checklist in the blueprint), update the pointer, verify read-only after he publishes.

## Lessons (GW Web Builder, agent-reported)
- Keep `appDescription` under 24,000 characters; a failed call may leave a raw copy of the source: check `list_apps` after a failure and flag it.
- Price figures (calculator salaries, ranges) become plain labels; same section, id and layout.
- The booking-service and ember-proxy allow-lists may lack the new `.replit.app` preview and domain; check and flag.
- `BLOG_ADMIN_SECRET` does not carry over, but auto-publish may still work via the fixed token hash. Verify anyway; no hash or secret in the repo.
- Internal names (mailroofers, roofing-inquiries, folders, packages) stay; only user-facing text changes.
