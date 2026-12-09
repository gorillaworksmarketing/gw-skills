---
name: hunter-notion-save-recovery
description: >-
  Use when Ember Hunter jobs are held or failed on the Notion save, or as step
  0b of Grok Bot's daily 12:30 PM America/Phoenix cold-email check: recover
  already-paid Hunter results into Notion without re-running Hunter.
---
# Hunter Notion save recovery (owner: Grok Bot)

Ember owns the first Hunter→Notion write (step 7); if it fails, paid results can sit in held jobs while the row stays at Email Lookup. Saving them is Grok Bot's job (Brennan, 2026-11-24). Step 7b; 0b of the 12:30 PM PT check. Pacing: `notion-shared-rate-limit`; API errors: `api-issue-handling`; Evidence JSON: blueprint. Draft only: never send email.

## Procedure
1. **List.** `GET /api/marketing/hunter/workflow` (Bearer `EMBER_API_KEY`; host: blueprint; never print the key). Only the latest 50 jobs, ignores paging: list held/uncertain jobs with `GET /api/marketing/hunter/workflow/jobs?attention=...` (full history, paged). Select jobs held on the Notion save (`held`, `notionWriteAttempted` = false; blueprint). Do not write preflight `held`/`skipped` jobs (Hunter never ran).
2. **Reconcile first.** On 409 `HUNTER_BUSY`: back off 30–60 s, retry up to 3 times, then leave the job for the next run (not a failure). `POST .../jobs/{id}/reconcile` (full path: blueprint; needs `/api/marketing/`, else 404). Receipt-only; never PATCHes. On 200, don't also PATCH.
3. **On 409 `HUNTER_NO_WRITE_RECEIPT`**: re-read the row. Write only if Status is still `Email Lookup` and Hunter Email Status and Hunter Evidence are empty; otherwise skip. Skip Website Retry / Failed - Website rows, or rows no longer at Email Lookup.
4. **Write Ember's field format, then read back.** Verified + usable email: Status = `Ready for Summary`. Unknown and no usable email: Status = `Failed` (Nov 18 rule; Extraction Note: blueprint). Hunter never ran: leave the row at Email Lookup; do not write. Field layout: blueprint.
5. **Verify.** Re-read: Status, Hunter fields, Extraction Note (when Failed) must match. Log job id and outcome.

**Extra cases:**
- `recover-save` 500 on interrupted held/reading jobs with a stored result: retry ≤2 per run. Stored results conflict (e.g. domain search valid, verifier unknown/accept-all, `usableEmails` empty): never save by hand; leave at Email Lookup, list as needs attention.
- Verifier 222 `verification_failed` + domain search 0 emails: no validated result; leave the row alone.
- **Brennan decision relayed by Grok Bot (Dec 8):** Ember keeps saving Hunter results (`notionWriteback` `ember`; `external_transfer` off). **Unverified Emails** (rich_text; Grok Bot copies Hunter Discovered Emails every 30 min) is never verified: never use for sending. Ember config: `sourceEmailLimit` 10, `maxVerificationsPerCompany` 1. Never re-point Ember's output columns (400 `HUNTER_UNSAFE_MAPPING`); copy into new columns with a sync.
- The routine reaches only Brennan's chat; API issues go in its log/summary; Grok Bot forwards them to Skill Builder.

## Never (this recovery path)
- Re-run Hunter, call `/hunter/workflow/run`, or spend credits to recover a missed Notion save.
- Invent an email, or mark Verified when `usableEmails` is empty. No real names in public examples. Never use Unverified Emails.

## Daily check, >10 Website Emails (Grok Bot; scoped exception, Brennan-approved 2026-11-25) 
Step 0c, separate from save recovery. Ember holds >10-email rows before paid calls. Flag high-review Email Lookup rows waiting >24h. >10 source addresses only: trim Website Emails to the best 10 (owner/named, then info@), Status unchanged, Extraction Note; then Grok Bot may `POST /api/marketing/hunter/workflow/run` `{"pageIds":[...]}` (verify_email, search_domain; no Email Finder; no replay). Detail, Ember fixes: blueprint.
