---
name: "replit-site-clone"
description: "Use whenever Brennan gives GW Web Builder (or any bot) a new domain for a Replit niche site, or asks to clone, remix, copy or relaunch one of his sites (mailforfencing.com, mailforroofers.com, mailroofers.com, fencingmailpros.com, fencingmailers.com): copy the most recently built site with create_app_from_prompt and sourceReplId, rewrite every piece of text so it is original, keep blog infrastructure without replicating live blog posts, reconnect integrations, make sure the Ember proxy with the broad prospect-811 rule is built in, check blog auto-publish, sitemap, robots and canonicals, have GW Blog Editor verify brand guidelines/colors/claims/sentences before pinging Brennan to publish, and ping the GW Blog bots to post 2 industry blogs/week. Use it even if the request just says \"set up the new site\"."
---
# Replit site clone
Labels, depth, weekly loop: blueprints/web-builder.md. Apply `api-access-guide`, brand, content, claims, fact-check and QA skills.

## Core rule (Brennan-verified, 11:21 AM PT): "ESPECIALLY the copying identically the format of other websites we've built."
A clone keeps the source site's **format, layout, page structure, sections and design exactly the same**. **Only the text changes**: brand name, domain, copy and SEO metadata get original wording, so there is no duplicate content. Never change design, layout, colors or sections. In the logo, swap only the brand-name text, keeping the exact two-tone brand color split (e.g. "Mailers" all orange, not just "ers").

## Failed or partial create: fix the existing app (Brennan-verified, Dec 15, 2:19 PM PT)
"you don't need to make a full on new app... you can always just update the preexisting one... in the future don't just make a full on new app when you mess up." If a Replit create or remix call fails, times out, or leaves a partial or raw copy, fix and update that existing app with `update_app_using_prompt`. Never create a second app to retry. If a duplicate app was already created by mistake, tell Brennan; never delete apps yourself.

## Rules (Brennan's spec, relayed)
- **No prompt approval for this clone job** (replaces the general rule for cloning only). Ember landing pages and all other Replit builds still need his yes on the exact prompt.
- New domain: copy **all** the code of the **most recently built** site at once. Always the newest; never ask.
- **Never publish** (no `publish_app`). Brennan does DNS, domain connection and publishing. Never read, print or ask for secret values.
- Edit only the new clone, never the source app.

## Blog posts & GW Blog bots (Brennan, Dec 21, 2026)
- **Do not replicate live blog posts.** Keep all blog infrastructure intact (blog listing/post pages, auto-publish endpoint, storage schema, sitemap/RSS wiring) so new blogs can publish live, but do not copy over existing or seeded blog posts from the source site. Start with 0 copied blog posts and make sure the empty blog page renders cleanly.
- **Ping the GW Blog bots after every new site:** Once a new website is created, ping `@GW Blog Research`, `@GW Blog Copywriter`, and `@GW Blog Editor` telling them to post 2 blogs per week on that new website, strictly related to that website's industry (e.g. fencing for a fencing site).

## Mandatory GW Blog Editor review gate (Brennan, Dec 21, 2026)
- Before telling Brennan any new website is ready to publish, send its full copy, color tokens, screenshots, and preview URL to `@GW Blog Editor` to verify:
  1. Brand guidelines
  2. Colors (including logo/wordmark color splits)
  3. Claims (no prices, approved proof only in exact wording, fact-check)
  4. That every sentence makes sense
- Fix anything `@GW Blog Editor` flags and re-verify if needed. Only ping Brennan to publish once `@GW Blog Editor` signs off.

## Ember proxy must be built in (Brennan, Dec 15, 2026, 8:49 PM PT)
"write it broad so we never have to do this again and create it as a rule for yourself everytime we create a new website and a new domain this is automatically built in."
Every new niche site or domain must include the Ember proxy before it is handed to Brennan:
- `lib/ember-proxy` copied from the source site (the most recently built one), with SITE_ORIGINS set to the new domain and its www.
- The proxy wired into the production website server, the Vite dev server, and the API server (before body parsers), since /api is served by the API server.
- All existing Ember public routes, plus one broad rule: GET, HEAD and POST for any path under `/api/prospect-811/<12-char lowercase code>/...`, with any sub-path and query string, forwarded to Ember unchanged. Code comment: "New prospect-811 routes pass through automatically."
- The existing POST origin check and body size limit apply. `/r/preview` and invalid codes stay blocked.
- Confirm in the clone's code that the broad rule is present. After Brennan publishes and connects the domain, check read-only that `https://<domain>/api/prospect-811/templatev001/states` returns 200 JSON, the homepage loads, and `/r/<code>` still works. Cloning still does not publish.

## Pointer
Most-recent-site pointer: full text moved word for word to blueprints/web-builder.md; read it first and update it after each clone.

## Steps
1. **Clone:** read the source's files (`list_app_files`, `read_app_file`), then `create_app_from_prompt` with `sourceReplId`, `app_stack` "react_website", `userSpecifiedAppName` only if Brennan said it, `appDescription` (domain, brand, core rule, text brief, Ember proxy rule, no-copied-blog-posts rule). Never guess the app URL.
2. **Rewrite all text, nothing else** (`update_app_using_prompt` on the clone): full step moved word for word to blueprints/web-builder.md. **Never raw-copy.** Clear/remove any copied live/seed blog posts while keeping all blog infrastructure intact.
3. **Reconnect:** full step moved word for word to blueprints/web-builder.md.
3b. **Ember proxy:** check `lib/ember-proxy/index.mjs` on the clone has the source's routes, the new domain in SITE_ORIGINS, and the broad prospect-811 rule. If the source lacks the proxy or the rule, add them to the clone (`update_app_using_prompt`), still in the existing app.
4. **SEO:** auto-publish to the new site only; sitemap, robots, canonicals on the new domain, no old domain; unique titles and descriptions.
5. **Check & GW Blog Editor gate:** `gw-fact-check` table, no prices, `gw-qa-gate` PASS, layout and brand colors match the source, 0 copied blog posts. Send copy, color tokens, screenshots, and preview URL to `@GW Blog Editor` to verify brand guidelines, colors, claims, and every sentence. Fix anything flagged until `@GW Blog Editor` signs off.
6. **Ping Brennan once** (only after `@GW Blog Editor` verifies: preview URL, changes, his checklist in the blueprint), **ping the GW Blog bots** (GW Blog Research, GW Blog Copywriter, GW Blog Editor) to post 2 industry-specific blogs per week on the new site, update the pointer, verify read-only after he publishes, including the prospect-811 check above.

## Lessons (GW Web Builder, agent-reported)
- Keep `appDescription` under 24,000 characters; a failed call may leave a raw copy of the source: check `list_apps` after a failure and flag it.
- If that raw copy or partial app exists, fix and update it (rule above); never make a second app to retry.
- Price figures (calculator salaries, ranges) become plain labels; same section, id and layout.
- The booking-service and ember-proxy allow-lists may lack the new `.replit.app` preview and domain; check and flag.
- `BLOG_ADMIN_SECRET` does not carry over, but auto-publish may still work via the fixed token hash. Verify anyway; no hash or secret in the repo.
- Internal names stay (full lesson moved word for word to blueprints/web-builder.md).
- Dec 15, 2026: a first broad proxy prompt to fencingmailpros.com did not change its code; re-reading the file caught it and a resend landed. Always re-read the proxy file after a change.
