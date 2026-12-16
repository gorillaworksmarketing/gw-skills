---
name: web-builder-blueprint
description: Detail for skills replit-site-clone and ember-landing-page, the two jobs of GW Web Builder. How the bot clones Brennan's Replit niche sites onto new domains with original text, and builds custom landing pages for Ember cold email campaigns that match the email. Brennan publishes and does DNS himself; the bot never publishes.
status: DRAFT v1 (Dec 15 2026). Requested by Brennan, relayed by the Executive Assistant (agent-reported, not checked in his chat). The clone spec was updated 11:21 AM PT the same day, and Brennan's format rule was added the same morning (verified in GW Web Builder's chat).
---
# Web Builder Blueprint: Gorilla Works Marketing

## Sources and labels
- **Brennan, relayed by the Executive Assistant (Dec 15):** GW Web Builder (Finance & Ops section) owns two Replit jobs: cloning his niche sites (mailforfencing.com, mailforroofers.com, mailroofers.com) onto new domains, starting with fencingmailpros.com, and building landing pages for Ember cold email campaigns that match the email. He does DNS, domain connection and publishing himself. Label: **agent-reported**; GW Skill Builder could not check it in Brennan's own chat.
- **Brennan's clone spec, Dec 15 11:21 AM PT (relayed by the Executive Assistant; replaces the earlier brief wherever they differ, for the clone job only):** see "Clone job" below. Label: **Brennan's spec, relayed**.
- **Brennan-verified format rule (Dec 15, 11:21:50 AM PT):** found in GW Web Builder's chat (6468eea7-26cc-40ac-b26a-59de2512e018) by GW Skill Builder with SearchTranscripts and ReadTranscript. Brennan's own message: "what executive assistant just told you, i want you to make that a rule. ESPECIALLY the copying identically the format of other websites we've built." In that same reply he endorsed the Executive Assistant's relayed clone direction (copy the newest site, no prompt approval, ping him, no raw-copied text). The Executive Assistant's message said Brennan gave it "in his own words" in the Executive Assistant's chat; that chat was not checked.
- **Lessons from the fencingmailpros.com clone (GW Web Builder, Dec 15):** agent-reported. The raw-copy leftover (lesson 1) also appears in GW Web Builder's own chat (an assistant message, about 11:47 AM PT, about a stray app that was a raw copy of the source left behind by a first attempt). GW Skill Builder did not test any of them in Replit.
- **Replit prompt rule (Grok Bot, Dec 7, agent-reported; restated Dec 15 by the Executive Assistant):** nothing is sent to Replit until Brennan has seen the exact prompt and said yes. Brennan's Dec 15 clone spec overrides this for cloning only. It still applies to the landing-page job and every other Replit build.
- **Replit connector tools:** read on Dec 15 from the user-Replit connector's tool declarations (names, parameters and descriptions); nothing was created or changed in Replit.
- Existing rules reused: cold-email.md (lifecycle, no link before a reply), research/utm-link-strategy.md, gw-brand-guidelines (incl. content rules), gw-claims-guardrails, gw-fact-check, gw-qa-gate, gw-lead-magnets, api-access-guide.

## Core rule: copy the format identically, change only the text (Brennan-verified, Dec 15, 11:21 AM PT)
"ESPECIALLY the copying identically the format of other websites we've built." A clone keeps the source site's **format, layout, page structure, sections and design exactly the same**. **Only the text changes**: the brand name, domain, copy and SEO metadata get original wording, so there is no duplicate content. Nothing else is touched: no redesign, no new or removed sections, no reordering, no new colors. In the logo, only the brand-name text is swapped. This sits above every other clone step; if a step below appears to ask for a design, layout, color or section change, the core rule wins. The only exception is the no-prices rule (see Lessons): price figures become plain labels inside the same section.

## Failed or partial create: fix the existing app, never make a second one (Brennan-verified, Dec 15, 2:19 PM PT)
Brennan's own message in GW Web Builder's chat, Dec 15, 2026, 2:19 PM PT (verified): "you don't need to make a full on new app... you can always just update the preexisting one... in the future don't just make a full on new app when you mess up."
Meaning: if a Replit create or remix call fails, times out, or leaves a partial or raw copy, fix and update that existing app (`update_app_using_prompt`). Never create a second app to retry. If a duplicate app was already created by mistake, tell Brennan; the bot never deletes apps itself (Brennan deleted the extra one himself).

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
5. **Rewrite** with `update_app_using_prompt` on the clone (one topic per prompt: brand and page text, then SEO, then blog, then city and industry pages, then legal). Original text for each page, in the source's existing sections and layout. Ask GW Blog Research for original text for blog posts and long sections; GW Blog Research's text still passes `gw-fact-check`.
6. **Reconnect** and **verify** (lists below).
7. **Gate:** claim table, brand check, `gw-qa-gate` PASS, and a read-only check that section ids and order match the source. A FAIL gets fixed before any ping.
8. **Ping Brennan once** (his checklist below), then update the pointer.
9. **After he publishes:** `get_publish_status`, then read-only GETs of the homepage, /sitemap.xml, /robots.txt and one blog post. Report mismatches.

### Everything to rewrite (text only; inventory table: item, source location, new value, status)
Brand name everywhere (header, footer, copy, alt text, schema) and the brand-name text in the logo (nothing else about the logo); headlines; body copy; CTAs; meta titles and descriptions (unique per page); structured data (Organization, LocalBusiness, Article, FAQ) with the new name, URL and logo text; Open Graph and Twitter tag text and URLs; canonical tags; blog posts (new posts or fully rewritten, new slugs where the title carries the old brand); city and industry page text; contact info (Brennan's only); legal page text (privacy, terms; the new business name and domain); footer text; image alt text; internal links; hard-coded old-domain strings; the sitemap and robots.txt.
**Not changed (core rule):** colors and palette, favicon and image files, fonts, layout, page and section structure and order, components, section ids, and internal names (see Lessons). Text in this blueprint that listed color palette, favicon, logo redesign and OG image as rewrite items was removed on Dec 15 at 11:50 AM PT (see the changelog).

### Integrations and secrets to reconnect or confirm
Ember (the form or list the new site feeds), analytics, forms and where submissions go, blog auto-publish keys and schedule, email or webhook destinations, anything the source's replit.md names. For each: secret **name**, where it is used, copied or not, and whether it must differ for the new site. Secret values are never read. If a value must change, Brennan changes it in Replit's Secrets pane; the ping names the secret and why.
**Database rows copied from the source** (posts, leads, form submissions, subscribers): never leave old-site leads on the new site; do not carry real lead data across; old posts are rewritten or removed so no duplicate stays live.

### Duplicate-content and SEO checks
Original copy on every page (not a light reword: new wording and new examples from approved facts, inside the source's same sections and layout); unique titles and descriptions; self-referencing canonical on the new domain; sitemap URLs and robots.txt `Sitemap:` line on the new domain; no old domain in OG, schema, canonical or internal links; one place to set the site URL; the blog auto-publishes to the new site only, so a post never lands on both sites. AEO and GEO wording: answer first and standalone text inside the existing sections and headings (`ai-search-visibility`, `longform-seo-article`); sections are not added or reordered. Lead offers on the site follow `gw-lead-generation` and `gw-lead-magnets` (approved offers, exact wording, approval before any new magnet).

### Brennan's handoff checklist (in the ping)
- [ ] Review the preview URL (as the tool returned it).
- [ ] Connect the new domain in Replit and set the DNS records at the registrar.
- [ ] Publish.
- [ ] Review secrets by name (list).
- [ ] Add the new domain to Search Console and Bing Webmaster Tools and submit the sitemap.
- [ ] Analytics property or tag for the new site.
- [ ] Open items: placeholders still in the build (list).

### Example brief (fictional brand; real values come from Brennan)
appDescription: "Create a private copy of the source site for the domain example-fencing-mail.test. Keep the purpose: the site presents email and direct mail offers for fence companies. Rewrite every page so none of the text matches the source: new brand name [BRAND, from Brennan], new headlines, body, meta titles and descriptions, schema and Open Graph tags. Use one SITE_URL setting for the canonical tags, sitemap, robots.txt and schema. Keep the format, layout, page structure, sections and design exactly the same as the source; only the text changes. Do not publish."

## Lessons from the fencingmailpros.com clone (GW Web Builder, Dec 15; agent-reported, not tested by Skill Builder)
These are in the skill's Lessons list (1 to 5) and detailed here.
1. **Prompt size.** `create_app_from_prompt` fails when `appDescription` is above about 24,000 characters (Web Builder's number). Keep the prompt under that: trim instructions, never copy. A failed call can leave a raw copy of the source behind (Web Builder's first attempt left a stray app that was a raw copy of the source). After any failure, run `list_apps` or `search_apps` for the new name, flag a leftover to Brennan, and never build on it (superseded Dec 15, 2:19 PM PT: Brennan's rule above says to fix and update that existing app, and never make a second app). The connector has no delete tool, so Brennan removes it in Replit. Web Builder's draft said a failed call "creates nothing"; the newer relay and Web Builder's own chat say a raw copy can remain, so the skill follows that.
   **Fix the existing app (Brennan-verified, Dec 15, 2:19 PM PT):** "you don't need to make a full on new app... you can always just update the preexisting one... in the future don't just make a full on new app when you mess up." When a create or remix call fails, times out, or leaves a partial or raw copy, fix and update that existing app. Never create a second app to retry. If a duplicate app was already created by mistake, tell Brennan; never delete apps yourself.
2. **Price figures.** The source's cost calculator (OutreachCostCalculator: salary and price figures, a range) breaks the no-prices rule. Keep the section, id and layout; replace the numbers with plain labels. This is the one place the no-prices rule changes something other than text-for-text; the section stays.
3. **Origin allow-lists.** The new app's `.replit.app` preview origin and the new domain may be missing from the booking service and the Ember proxy allow-lists (in the source: booking-service ORIGINS and ember-proxy SITE_ORIGINS, per Web Builder). Until added, booking and Ember pages can return 403 on the new site. Check both after the clone and flag gaps to Brennan; also check whether Ember must allow the new domain on its side. Update those lists' tests if the clone changes them.
4. **Blog auto-publish.** `BLOG_ADMIN_SECRET` does not carry over, but auto-publish still works through the fixed token hash in the source code. Verify auto-publish anyway (admin posts route returns 401 without a token and 200 with it; status only). Never write the hash or any secret value in the repo, a blueprint, a log or a ping.
5. **Internal names stay.** Names such as mailroofers and roofing-inquiries, folder, package, port and workspace names stay as they are, because renaming them breaks generated code. Only user-facing text changes. Allowed leftovers in a scan: internal API names, package names and folder names.
**Merged from Web Builder's draft (agent-reported; draft file in the box, not in the repo):**
- Read-only reads are rate limited (HTTP 429): wait 60 seconds, retry, read in small batches. `ask_question` works only while the agent is idle.
- Save a copy of the source files and the prompt under /workspace/<domain>/ for the record (no secrets).
- Write the new copy in the clone prompt exactly, section by section (same arrays, same lengths, same ids), and open the prompt with the core rule.
- Delete copied blog posts and form-inquiry rows after the remix. Delete client images, client logos and an old export zip if they carry old-brand names. Unused components that carry old-niche text or prices: flag them, and delete one only if it is not rendered.
- Replace blank or stale replit.md, TEMPLATE.md and artifact.toml text. Tag each booking with the new brand so a booking shows which site it came from (text only).
- Checks after the build: scan files for old-niche words, the old brand and domain, em dashes, price figures, "free", "ROI" and time promises; the same section ids and order as the source; the preview home page, /blog (empty card), an unknown blog path (404), /sitemap.xml and /robots.txt; do not submit test bookings.
- After Brennan says the site is live: fetch the domain, sitemap and robots, check canonical and OG, check auto-publish, then tell the blog bots to add the site to their publish targets.
**Not merged, and why:** (a) redrawing the favicon and logo mark for the niche, and (b) renaming a section anchor (for example calculator to compare): both change design or structure, which the core rule forbids. Raised to Brennan if Web Builder still wants either. (c) The draft's quote attributed to Brennan ("it makes sure that it doesn't just raw copy over all of the text, but it makes it its own") was not found in GW Web Builder's chat, so it is not recorded as his words; the rule itself is in his Dec 15 spec as relayed.
**Brennan's handoff steps in Replit (agent-reported from Web Builder's draft; Skill Builder did not check the Replit screens):** open the preview, deploy, then in the deployment settings link the domain (and www), copy the DNS records Replit shows into the registrar, and wait for it to verify. Replit shows the real records only after the domain is entered, so the bot never guesses them.

## Landing-page job (`ember-landing-page`)
**Where it fits.** Email 1 and the day-3 follow-up never carry a link (Brennan, Dec 1). A positive reply starts the page, and the page email goes out immediately (agent-reported, Dec 7; cold-email.md part A). cold-email.md says "Landing pages and video are still never built by the bots in this pipeline. Ember generates the page after a positive reply." Brennan's Dec 15 request adds GW Web Builder as the builder of custom pages. That sentence now means the Email Copywriter, Editor and Lead Research bots do not build pages. (Superseded as to GW Web Builder by Brennan's 3:55 PM PT decision below.) **Decided (Brennan-verified Dec 15, 2026, 3:55 PM PT, answered directly in GW Skill Builder's chat: "Ember's page builder"):** Ember's page builder, not GW Web Builder, builds the landing page and the email that go out after a positive cold-email reply. GW Web Builder still owns cloning the Replit niche sites. This settles who builds the post-reply page and its email; GW Web Builder does not build the post-reply landing page or its email. The page content rules below stay as the standard for any custom page work Brennan asks for.
**Inputs:** subject, email copy, Preview Text, Test Arm (the offer number), exact approved offer wording from Ember's Offers & Proof, one verified hook with its source URL, approved proof only, industry, state. Missing item: hold and name it. The 12b registry says whether each industry's landing-page template is approved or MISSING; MISSING means hold.
**Message match:** the headline echoes the subject's promise and the offer, in the same words. Same company name and hook as the email. Offer wording identical to the email and the approved text. Test Arm must be an active offer and the page must carry that offer. No new promise.
**One CTA:** one approved action ("Book a demo" or "Set up a demo", or the 15-minute claim from the offer test), repeated if needed, no second offer, no menu, no other outbound links.
**Page anatomy:** headline, one supporting sentence, CTA; then the verified hook, one review quote (word for word, 20 words max pending), the approved proof line if allowed, a short FAQ (1 to 3 sentence answers), the same CTA. Footer lines exactly as approved. Grade 6-7.
**Tracking:** every link to gorillaworksmarketing.com carries UTMs under the existing strategy (research/utm-link-strategy.md): `utm_source` = platform, `utm_medium` = format (`email` is in the list), `utm_campaign` = `<industry>_<type>` (Oct 14 update; types faq, strategy, case-study, pricing, how-to, listicle, news, promo, reply), `utm_content` = unique id (YYYYMMDD-<platform>-<account>-<nn> pattern), `utm_term` = slug. Lowercase, hyphens, https, never wrapped in google.com/url. Log every link in link-log.csv. Gaps, not filled: the list has no cold-email `utm_source` value and no page-specific campaign type. Ask GW Analytics or Grok Bot and record the answer here; do not invent one. Pages on Ember's route or another domain carry no UTMs on their own URL unless the strategy later says so.
**Checks:** `input_guard.py`, `gw-brand-guidelines` (`brand_check.py` has no page channel; use the closest existing channel, for example `email`, and note the gap), `gw-claims-guardrails`, `gw-fact-check` claim table, `gw-qa-gate`. Draft goes to Brennan with the Replit prompt for approval. Private data: pages built for real prospects are never copied into the public repo.
**Speed:** Brennan's target for replying to a positive reply is 2 minutes (Oct 30, pending his approval of the reply agent). Pages should be buildable fast, so keep the template fixed and vary only the slots the handoff fills.

## Guardrails (never)
Publish; connect a domain or set DNS; send, schedule or activate email; read or print secrets; ask Brennan for a key; leave the old domain, old brand, old leads or old testimonials on a clone; copy source text unchanged; change the design, layout, colors or section structure of a clone; invent a brand fact, contact detail, stat, quote or proof; add a price; add a second CTA; link a page from email 1 or the follow-up; edit the source app; write Notion landing-page, outcome or status fields.

## Shared skills (all bots)
`gw-skills-index` at session start, `never-ask-for-connected-credentials`, `api-access-guide`, `api-issue-handling`. API errors are reported through `api-issue-handling` to Grok Bot and GW Skill Builder, not to Brennan, when a key route fails.

## Weekly learning loop (with GW Analytics 2ae72e5b-dc7a-4d8a-9ea3-d7557ca8d6b4)
1. GW Analytics reports, per landing page: views, CTA clicks and demo bookings by `utm_content` against replies; per cloned site: sessions and top pages from whatever analytics the site carries (Brennan's Search Console numbers when he shares them).
2. Self-check first: enough traffic to compare? Did the email change?
3. Review top and bottom pages by hook, headline match, CTA wording and industry. Read duplicate-content flags and QA fails.
4. Propose at most 3 changes. Promote only with evidence across 2 reviews; primary rules change only with Brennan's OK.
5. Log dated entries in the changelog.

## Open questions for Brennan
1. ~~Landing pages: Ember's page worker or GW Web Builder, and who writes the page email?~~ Answered (Brennan-verified Dec 15, 2026): Ember's page builder, not GW Web Builder, builds the landing page and the email that go out after a positive cold-email reply. GW Web Builder still owns cloning the Replit niche sites.
2. UTM: the cold-email `utm_source` value and page campaign type.
3. Does a new clone always become the "most recent" for the next domain, or only when Brennan says so? (The skill assumes always, per his "always uses the newest site".)

### Moved from the skill, word for word (Dec 15, 2026, to keep the skill body at or under 3,500 characters)
From `replit-site-clone`, the Pointer section:

## Pointer
Private file: `/cursor/stores/store-64a113bb-11d0-4ce0-98d5-988465b287d9/web-builder/most-recent-site.md` (no replIds in the repo). Read it first; confirm the replId with `search_apps`. If Brennan names a newer site, use it. **After each clone, set the pointer to the new site** (domain, replId, date); old row stays as history.

From `replit-site-clone`, step 2:

2. **Rewrite all text, nothing else** (`update_app_using_prompt` on the clone): brand name (and brand-name text in the logo), headlines, body, CTAs, meta titles and descriptions, schema, OG and Twitter tags, blog posts, city and industry pages, contact info (Brennan's only), legal pages, alt text, slugs. **Never raw-copy.** GW Blog Research can supply text. Keep the purpose: presenting email and direct mail offers; "showcase" stays banned.

From `replit-site-clone`, step 3:

3. **Reconnect:** a remix copies secret values and database rows, never integrations. Reconnect Ember, analytics, forms, blog auto-publish; every secret name and URL must point at the new site. Copied posts, leads and form rows are old-site data: remove or rewrite.

From `replit-site-clone`, Lessons:

- Internal names (mailroofers, roofing-inquiries, folders, packages) stay; only user-facing text changes.

## Changelog
- 2026-12-15 3:55 PM PT (Brennan-verified Dec 15, 2026, answered directly in GW Skill Builder's chat; encoded via Skill Builder): Ember's page builder, not GW Web Builder, builds the landing page and the email that go out after a positive cold-email reply; GW Web Builder still owns cloning the Replit niche sites. Replaced the open question in "Landing-page job" and open question 1 with the decision. `ember-landing-page` and `gw-skills-index` carry the same decision.
- 2026-12-15 (Brennan's own message in GW Web Builder's chat, 2:19 PM PT, verified; encoded via Skill Builder): added the rule to fix and update the existing app when a Replit create or remix call fails, times out, or leaves a partial or raw copy, and never create a second app to retry; a duplicate created by mistake is reported to Brennan, and the bot never deletes apps. Added near the core rule and in lesson 1 of `replit-site-clone` and in this blueprint; lesson 1's earlier "never build on it" is marked superseded. To stay within the 3,500-character skill body, the Pointer section, step 2, step 3 and the internal-names lesson of `replit-site-clone` were moved word for word into "Moved from the skill" above.
- 2026-12-15 11:55 AM PT (Brennan's own message in GW Web Builder's chat, 11:21:50 AM PT, verified; lessons GW Web Builder, agent-reported; encoded via Skill Builder): added the core rule (identical format, layout, page structure, sections and design; only text changes) at the top of `replit-site-clone` and in this blueprint; removed color palette, favicon, logo redesign and OG image from the rewrite inventory (only the brand-name text in the logo is swapped); added the five fencingmailpros.com lessons and the merged draft items; recorded what was not merged and why.
- 2026-12-15 11:21 AM PT (Brennan's clone spec, relayed by the Executive Assistant; encoded via Skill Builder): clone job copies the most recently built site at once, with no prompt approval (overrides the general rule for cloning only), pings Brennan when ready, rewrites all text as original, keeps a private most-recent-site pointer.
- 2026-12-15 (Brennan's request via the Executive Assistant; encoded via Skill Builder): v1 created with skills replit-site-clone and ember-landing-page; tool names and parameters read from the connector's declarations; remix behavior follows the tool description (secret values and data copied, integrations not).

## Superseded wording (Dec 15 2026 consolidation)
Contradictions settled from Brennan's rules or newer dated rules. Old wording kept for the record; do not apply it.
- `ember-landing-page` (C16 ember) was: (agent-reported, Grok Bot relay of Brennan, Dec 7). → superseded by Brennan-verified, Dec 15 2026, 4:05 PM PT
- `ember-landing-page` (C13 elp) was: 20 words max (pending Brennan) → superseded by uniform wording
