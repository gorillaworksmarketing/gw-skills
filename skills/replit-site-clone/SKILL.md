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
Spec: Brennan, Dec 15 11:21 AM PT, relayed by the Executive Assistant (not checked in his chat). Depth: blueprints/web-builder.md. Apply `api-access-guide`, `gw-brand-guidelines`, `gw-content-rules`, `gw-claims-guardrails`, `gw-fact-check`, `gw-qa-gate`.

## Rules (Brennan's spec)
- **No prompt approval for this clone job.** This replaces the general "Brennan approves the Replit prompt" rule for cloning only. Ember landing pages and every other Replit build still need his yes on the exact prompt.
- A new domain means: copy **all** the code from the **most recently built** site at once. Always the newest; never ask which.
- **Never publish** (`publish_app` is off limits). Brennan does DNS, domain connection and publishing. Never read, print or ask for secret values.
- Change only the new clone. Never edit the source app.

## Pointer
Private file: `/cursor/stores/store-64a113bb-11d0-4ce0-98d5-988465b287d9/web-builder/most-recent-site.md` (domain plus replId; replIds never go in the public repo). Read it first, and confirm the replId with `search_apps` (`resolve_app_by_name` or `list_apps` if it fails). If Brennan names a newer site, use that one. **After each clone, set the pointer to the new site** (domain, replId, date) and keep the old row as history.

## Steps
1. **Source:** pointer replId. Read its files (`list_app_files`, `read_app_file`, text under about 100 KB): replit.md, package.json, routes, sitemap, robots, blog code, forms, env names.
2. **Clone:** `create_app_from_prompt` with `sourceReplId`, `app_stack` "react_website", `userSpecifiedAppName` only if Brennan said it, `appDescription` (the new domain, brand and the rewrite brief). Never guess the app URL; call it ready only after the preview URL returns.
3. **Rewrite everything** (via `update_app_using_prompt` on the clone): brand name, logo, colors, favicon, headlines, body copy, CTAs, meta titles and descriptions, schema, OG and Twitter tags, canonical, blog posts, city and industry pages, contact info (Brennan's only; never invent), legal pages, alt text, slugs. **Never raw-copy text.** Every page gets original copy, with GW Blog Research supplying original text. Keep the site's purpose: presenting email and direct mail offers. "Showcase" stays banned.
4. **Reconnect:** a remix copies secret values (if Brennan can edit them) and database rows (if he can view them), but never integrations. Reconnect Ember, analytics, forms and blog auto-publish. Check each secret name and URL points at the new site, not the old one. Copied posts, leads and form rows are old-site data: remove or rewrite.
5. **Blog and SEO:** blog auto-publishes to the new site only; sitemap.xml and robots.txt use the new domain; self-referencing canonicals; no old domain anywhere; unique titles and descriptions.
6. **Check:** claim table (`gw-fact-check`), no prices, `gw-qa-gate` PASS on the copy.
7. **Ping Brennan once:** the preview URL (as returned), what changed, and his checklist: connect the domain, set DNS, publish, secrets to review by name, Search Console and analytics. Then update the pointer. After he publishes, verify with read-only GETs (homepage, /sitemap.xml, /robots.txt, one post).

## Learning loop
Weekly with GW Analytics: log clones, duplicate-content flags and fixes in the blueprint changelog.
