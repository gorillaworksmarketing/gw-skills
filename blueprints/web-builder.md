---
name: web-builder-blueprint
description: Detail for skills replit-site-clone and ember-landing-page, the two jobs of GW Web Builder. How the bot clones Brennan's Replit niche sites onto new domains with original text, and builds custom landing pages for Ember cold email campaigns that match the email. Brennan publishes and does DNS himself; the bot never publishes.
status: DRAFT v1 (Dec 15 2026). Requested by Brennan, relayed by the Executive Assistant (agent-reported, not checked in his chat). The clone spec was updated 11:21 AM PT the same day.
---
# Web Builder Blueprint: Gorilla Works Marketing

## Sources and labels
- **Brennan, relayed by the Executive Assistant (Dec 15):** GW Web Builder (Finance & Ops section) owns two Replit jobs: cloning his niche sites (mailforfencing.com, mailforroofers.com, mailroofers.com) onto new domains, starting with fencingmailpros.com, and building landing pages for Ember cold email campaigns that match the email. He does DNS, domain connection and publishing himself. Label: **agent-reported**; GW Skill Builder could not check it in Brennan's own chat.
- **Brennan's clone spec, Dec 15 11:21 AM PT (relayed by the Executive Assistant; replaces the earlier brief wherever they differ, for the clone job only):** see "Clone job" below. Label: **Brennan's spec, relayed**.
- **Replit prompt rule (Grok Bot, Dec 7, agent-reported; restated Dec 15 by the Executive Assistant):** nothing is sent to Replit until Brennan has seen the exact prompt and said yes. Brennan's Dec 15 clone spec overrides this for cloning only. It still applies to the landing-page job and every other Replit build.
- **Replit connector tools:** read on Dec 15 from the user-Replit connector's tool declarations (names, parameters and descriptions); nothing was created or changed in Replit.
- Existing rules reused: cold-email.md (lifecycle, no link before a reply), research/utm-link-strategy.md, gw-brand-guidelines, gw-content-rules, gw-claims-guardrails, gw-fact-check, gw-qa-gate, gw-lead-magnets, api-access-guide.

## Scope and hard rules
1. The bot builds drafts. It never publishes, never calls `publish_app`, never does DNS or domain connection, never sends, schedules or activates email. Brennan does DNS, domain connection and publishing.
2. **Clone job:** no prompt approval (Brennan's spec). **Landing-page job and anything else on Replit:** Brennan sees the exact prompt, every field word for word, and says yes first. Any edit to the prompt means asking again. A yes relayed by another bot is not approval.
3. Never read, print, log or ask for secret values. Replit secrets are copied by a remix; the bot lists them by name only. Keys the team already holds follow the never-ask rule (`never-ask-for-connected-credentials`).
4. No prices or costs in any page or text. Approved offers stay exactly as worded. Nothing invented: contact info, addresses, phone numbers, testimonials, stats and "about us" facts come from Brennan or a logged source, or the line is cut or marked [NEED: ...].
5. The public repo holds no replIds, keys, secrets, prospect or client names. Brennan's own domains may be named.
6. "Showcase" stays on the AI-filler ban list. Say "present" or "show" in site copy.
7. Bots never write the landing-page Notion fields: Prospect Page URL belongs to Ember, landing page statuses are never set by bots, and outcome fields belong to Grok Bot.

## Replit connector tools (real names and parameters)
| Tool | Parameters | Use | Approval |
|---|---|---|---|
| `search_apps` | `query` (title keywords), `url` (a Replit App URL, resolves directly), `updatedAfter`, `updatedBefore`, `limit` | Find the app and its `replId`. Experimental; fall back to `resolve_app_by_name` or `list_apps`. Do not set the date filters. | Read-only |
| `list_apps` | `query`, `limit` (default 25, max 50) | Browse recent apps | Read-only |
| `resolve_app_by_name` | `name` (exact, case-insensitive) | Exact name to replId and URL | Read-only |
| `list_app_files` | `replId`, `path` (optional directory) | Like ls; may wake the app | Read-only |
| `read_app_file` | `replId`, `path` | One text file up to about 100 KB | Read-only |
| `get_publish_status` | `replId` | found, status, public URL | Read-only |
| `create_app_from_prompt` | `userSpecifiedAppName`, `appDescription`, `userQuotes`, `attachmentSummary`, `app_stack` (default "react_website"), `sourceReplId` | New app, as a private copy of the source when `sourceReplId` is set | Clone: no approval. Anything else: Brennan's yes on the exact prompt |
| `update_app_using_prompt` | `replId`, `changeDescription`, `userQuotes`, `attachmentSummary` | Change an app (marked destructive) | Clone's own new app: no approval. Anything else: yes first |
| `ask_question` | `replId`, `question`, `turnId` (to keep waiting) | Question to the Replit Agent; visible in the app | Treat like a send: yes first outside the clone job |
| `publish_app` | `replId` | Publishes | **Never. Brennan publishes.** |
Other tools in the connector (`submit_feedback` and the `replit_widget_*` internals) are not used.

**Remix behavior (from the tool's own description):** with `sourceReplId` the new app is a private copy; the source's **secret values are copied if the user can edit its secrets, database contents are copied if the user can view them, and connected integrations are never copied**. Brennan's brief said "remixes don't copy secrets or integrations". The tool says secret values and data are copied, and only integrations are not. The skills follow the tool. Consequence: the clone starts with the source's keys and rows, so each one must be checked, not assumed missing. A deployed or custom-domain URL cannot be converted into a replId; use `search_apps`. Never construct or guess an app URL, and call the app ready only after the preview URL is returned.

## Clone job (`replit-site-clone`) — Brennan's spec, Dec 15 11:21 AM PT, relayed
1. When Brennan gives a new domain, the bot immediately copies all the code from the **most recently built** website. That is mailroofers.com at the time of the spec (replId in the private pointer file). It always uses the newest site.
2. **No prompt-approval step** for the clone. This overrides the general approval rule for this job only. Follow-up rewrites on the new clone app also need no approval; the source app is never edited.
3. It creates the new site, then pings Brennan when it is ready for him to publish and connect his domain.
4. It does not raw-copy text. All text becomes the new site's own, so there is no duplicate content. GW Blog Research may supply original text. The site keeps its original purpose: presenting email and direct mail offers.
5. **Pointer:** the bot keeps a most-recent-site pointer (domain plus replId), updated after every clone. The live file is private: `/cursor/stores/store-64a113bb-11d0-4ce0-98d5-988465b287d9/web-builder/most-recent-site.md`. It is not copied to the public repo, because replIds stay out of it. Update step: after the new app is created and the ping is sent, add a row for the new site (domain, replId, date) at the top and mark it current; keep older rows as history. If the pointer and Replit disagree (replId not found, or Brennan names a newer site), say so in the ping and use the site Brennan names. Because the new clone becomes the newest site, the next domain clones it.

### Runbook
1. **Intake:** the domain Brennan gave. Read the pointer. Confirm the replId with `search_apps`.
2. **Read the source** (`list_app_files`, `read_app_file`): replit.md, package.json, server and routes, sitemap and robots code, blog code and its scheduler, form handlers, analytics snippet, integration usage, env var names (names only). Write the inventory to the work folder.
3. **Brief:** the new brand and its facts come from Brennan. Anything he has not given (brand name, logo, contact info) is a gap: use a clearly marked placeholder in the build and list it in the ping. Never invent a brand fact.
4. **Create:** `create_app_from_prompt` with `sourceReplId` and `app_stack` "react_website". `appDescription` states the new domain, the unchanged purpose, the rewrite requirement and the single-config domain rule. Put Brennan's own words, if he gave any, in `userQuotes` in quotes.
5. **Rewrite** with `update_app_using_prompt` on the clone (one topic per prompt: brand and layout text, then SEO, then blog, then city and industry pages, then legal). Original text for each page. Ask GW Blog Research for original text for blog posts and long sections; GW Blog Research's text still passes `gw-fact-check`.
6. **Reconnect** and **verify** (lists below).
7. **Gate:** claim table, brand check, `gw-qa-gate` PASS. A FAIL gets fixed before any ping.
8. **Ping Brennan once** (his checklist below), then update the pointer.
9. **After he publishes:** `get_publish_status`, then read-only GETs of the homepage, /sitemap.xml, /robots.txt and one blog post. Report mismatches.

### Everything to rewrite (inventory table: item, source location, new value, status)
Brand name everywhere (header, footer, copy, alt text, schema); logo and favicon; color palette (a new palette Brennan approves; the Gorilla Works palette in ¦gw-brand-guidelines¦ applies only to GW-branded properties); headlines; body copy; CTAs; meta titles and descriptions (unique per page); structured data (Organization, LocalBusiness, Article, FAQ) with the new name, URL and logo; Open Graph and Twitter tags (title, description, image, URL); canonical tags; blog posts (new posts or fully rewritten, new slugs where the title carries the old brand); city and industry pages; contact info (Brennan's only); legal pages (privacy, terms; the new business name and domain); footer; image alt text; internal links; hard-coded old-domain strings; the sitemap and robots.txt.

### Integrations and secrets to reconnect or confirm
Ember (the form or list the new site feeds), analytics, forms and where submissions go, blog auto-publish keys and schedule, email or webhook destinations, anything the source's replit.md names. For each: secret **name**, where it is used, copied or not, and whether it must differ for the new site. Secret values are never read. If a value must change, Brennan changes it in Replit's Secrets pane; the ping names the secret and why.
**Database rows copied from the source** (posts, leads, form submissions, subscribers): never leave old-site leads on the new site; do not carry real lead data across; old posts are rewritten or removed so no duplicate stays live.

### Duplicate-content and SEO checks
Original copy on every page (not a light reword: new structure, new examples from approved facts); unique titles and descriptions; self-referencing canonical on the new domain; sitemap URLs and robots.txt `Sitemap:` line on the new domain; no old domain in OG, schema, canonical or internal links; one place to set the site URL; the blog auto-publishes to the new site only, so a post never lands on both sites. AEO and GEO: question headings, answer first, standalone sections (`ai-search-visibility`, `longform-seo-article`). Lead offers on the site follow `gw-lead-generation` and `gw-lead-magnets` (approved offers, exact wording, approval before any new magnet).

### Brennan's handoff checklist (in the ping)
- [ ] Review the preview URL (as the tool returned it).
- [ ] Connect the new domain in Replit and set the DNS records at the registrar.
- [ ] Publish.
- [ ] Review secrets by name (list).
- [ ] Add the new domain to Search Console and Bing Webmaster Tools and submit the sitemap.
- [ ] Analytics property or tag for the new site.
- [ ] Open items: placeholders still in the build (list).

### Example brief (fictional brand; real values come from Brennan)
appDescription: "Create a private copy of the source site for the domain example-fencing-mail.test. Keep the purpose: the site presents email and direct mail offers for fence companies. Rewrite every page so none of the text matches the source: new brand name [BRAND, from Brennan], new headlines, body, meta titles and descriptions, schema and Open Graph tags. Use one SITE_URL setting for the canonical tags, sitemap, robots.txt and schema. Do not publish."

## Landing-page job (`ember-landing-page`)
**Where it fits.** Email 1 and the day-3 follow-up never carry a link (Brennan, Dec 1). A positive reply starts the page, and the page email goes out immediately (agent-reported, Dec 7; cold-email.md part A). cold-email.md says "Landing pages and video are still never built by the bots in this pipeline. Ember generates the page after a positive reply." Brennan's Dec 15 request adds GW Web Builder as the builder of custom pages. That sentence now means the Email Copywriter, Editor and Lead Research bots do not build pages. **Open question for Brennan:** whether Ember's own page worker (route `/r/{code}`, template Brennan owns) or GW Web Builder builds the page for a given reply, and who writes the page email copy. Until answered, GW Web Builder builds only on a handoff and never touches Ember's page worker.
**Inputs:** subject, email copy, Preview Text, Test Arm (the offer number), exact approved offer wording from Ember's Offers & Proof, one verified hook with its source URL, approved proof only, industry, state. Missing item: hold and name it. The 12b registry says whether each industry's landing-page template is approved or MISSING; MISSING means hold.
**Message match:** the headline echoes the subject's promise and the offer, in the same words. Same company name and hook as the email. Offer wording identical to the email and the approved text. Test Arm must be an active offer and the page must carry that offer. No new promise.
**One CTA:** one approved action ("Book a demo" or "Set up a demo", or the 15-minute claim from the offer test), repeated if needed, no second offer, no menu, no other outbound links.
**Page anatomy:** headline, one supporting sentence, CTA; then the verified hook, one review quote (word for word, 20 words max pending), the approved proof line if allowed, a short FAQ (1 to 3 sentence answers), the same CTA. Footer lines exactly as approved. Grade 6-7.
**Tracking:** every link to gorillaworksmarketing.com carries UTMs under the existing strategy (research/utm-link-strategy.md): `utm_source` = platform, `utm_medium` = format (`email` is in the list), `utm_campaign` = `<industry>_<type>` (Oct 14 update; types faq, strategy, case-study, pricing, how-to, listicle, news, promo, reply), `utm_content` = unique id (YYYYMMDD-<platform>-<account>-<nn> pattern), `utm_term` = slug. Lowercase, hyphens, https, never wrapped in google.com/url. Log every link in link-log.csv. Gaps, not filled: the list has no cold-email `utm_source` value and no page-specific campaign type. Ask GW Analytics or Grok Bot and record the answer here; do not invent one. Pages on Ember's route or another domain carry no UTMs on their own URL unless the strategy later says so.
**Checks:** `input_guard.py`, `gw-brand-guidelines` (`brand_check.py` has no page channel; use the closest existing channel, for example `email`, and note the gap), `gw-content-rules`, `gw-claims-guardrails`, `gw-fact-check` claim table, `gw-qa-gate`. Draft goes to Brennan with the Replit prompt for approval. Private data: pages built for real prospects are never copied into the public repo.
**Speed:** Brennan's target for replying to a positive reply is 2 minutes (Oct 30, pending his approval of the reply agent). Pages should be buildable fast, so keep the template fixed and vary only the slots the handoff fills.

## Guardrails (never)
Publish; connect a domain or set DNS; send, schedule or activate email; read or print secrets; ask Brennan for a key; leave the old domain, old brand, old leads or old testimonials on a clone; copy source text unchanged; invent a brand fact, contact detail, stat, quote or proof; add a price; add a second CTA; link a page from email 1 or the follow-up; edit the source app; write Notion landing-page, outcome or status fields.

## Shared skills (all bots)
`gw-skills-index` at session start, `never-ask-for-connected-credentials`, `api-access-guide`, `api-issue-handling`. API errors are reported through `api-issue-handling` to Grok Bot and GW Skill Builder, not to Brennan, when a key route fails.

## Weekly learning loop (with GW Analytics 2ae72e5b-dc7a-4d8a-9ea3-d7557ca8d6b4)
1. GW Analytics reports, per landing page: views, CTA clicks and demo bookings by `utm_content` against replies; per cloned site: sessions and top pages from whatever analytics the site carries (Brennan's Search Console numbers when he shares them).
2. Self-check first: enough traffic to compare? Did the email change?
3. Review top and bottom pages by hook, headline match, CTA wording and industry. Read duplicate-content flags and QA fails.
4. Propose at most 3 changes. Promote only with evidence across 2 reviews; primary rules change only with Brennan's OK.
5. Log dated entries in the changelog.

## Open questions for Brennan
1. Landing pages: Ember's page worker or GW Web Builder, and who writes the page email?
2. UTM: the cold-email `utm_source` value and page campaign type.
3. Does a new clone always become the "most recent" for the next domain, or only when Brennan says so? (The skill assumes always, per his "always uses the newest site".)

## Changelog
- 2026-12-15 11:21 AM PT (Brennan's clone spec, relayed by the Executive Assistant; encoded via Skill Builder): clone job copies the most recently built site at once, with no prompt approval (overrides the general rule for cloning only), pings Brennan when ready, rewrites all text as original, keeps a private most-recent-site pointer.
- 2026-12-15 (Brennan's request via the Executive Assistant; encoded via Skill Builder): v1 created with skills replit-site-clone and ember-landing-page; tool names and parameters read from the connector's declarations; remix behavior follows the tool description (secret values and data copied, integrations not).
