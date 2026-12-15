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

## Failed or partial create: fix the existing app (Brennan-verified, Dec 15, 2:19 PM PT)
"you don't need to make a full on new app... you can always just update the preexisting one... in the future don't just make a full on new app when you mess up." If a Replit create or remix call fails, times out, or leaves a partial or raw copy, fix and update that existing app with `update_app_using_prompt`. Never create a second app to retry. If a duplicate app was already created by mistake, tell Brennan; never delete apps yourself.

## Rules (Brennan's spec, relayed)
- **No prompt approval for this clone job** (replaces the general rule for cloning only). Ember landing pages and all other Replit builds still need his yes on the exact prompt.
- New domain: copy **all** the code of the **most recently built** site at once. Always the newest; never ask.
- **Never publish** (no `publish_app`). Brennan does DNS, domain connection and publishing. Never read, print or ask for secret values.
- Edit only the new clone, never the source app.

## Pointer
Most-recent-site pointer: full text moved word for word to blueprints/web-builder.md; read it first and update it after each clone.

## Steps
1. **Clone:** read the source's files (`list_app_files`, `read_app_file`), then `create_app_from_prompt` with `sourceReplId`, `app_stack` "react_website", `userSpecifiedAppName` only if Brennan said it, `appDescription` (domain, brand, core rule, text brief). Never guess the app URL.
2. **Rewrite all text, nothing else** (`update_app_using_prompt` on the clone): full step moved word for word to blueprints/web-builder.md. **Never raw-copy.**
3. **Reconnect:** full step moved word for word to blueprints/web-builder.md.
4. **SEO:** auto-publish to the new site only; sitemap, robots, canonicals on the new domain, no old domain; unique titles and descriptions.
5. **Check:** `gw-fact-check` table, no prices, `gw-qa-gate` PASS, layout matches the source.
6. **Ping Brennan once** (preview URL, changes, his checklist in the blueprint), update the pointer, verify read-only after he publishes.

## Lessons (GW Web Builder, agent-reported)
- Keep `appDescription` under 24,000 characters; a failed call may leave a raw copy of the source: check `list_apps` after a failure and flag it.
- If that raw copy or partial app exists, fix and update it (rule above); never make a second app to retry.
- Price figures (calculator salaries, ranges) become plain labels; same section, id and layout.
- The booking-service and ember-proxy allow-lists may lack the new `.replit.app` preview and domain; check and flag.
- `BLOG_ADMIN_SECRET` does not carry over, but auto-publish may still work via the fixed token hash. Verify anyway; no hash or secret in the repo.
- Internal names stay (full lesson moved word for word to blueprints/web-builder.md).
