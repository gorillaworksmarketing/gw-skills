---
name: hunter-notion-save-recovery
description: >-
  Use when Ember Hunter jobs are held or failed on the Notion save, or as step
  0b of Grok Bot's daily 12:30 PM America/Phoenix cold-email check: recover
  already-paid Hunter results into Notion without re-running Hunter.
---
# Hunter Notion save recovery (owner: Grok Bot)

Ember owns the first Hunter→Notion write (pipeline step 7). When that write never happens, a paid result can sit in a held job while the row stays at Email Lookup with empty Hunter fields. Brennan ruled (2026-11-24) that saving those results is Grok Bot's job. Pipeline step 7b; step 0b of the daily 12:30 PM America/Phoenix cold-email check. Pace Notion calls per `notion-shared-rate-limit`. API errors: `api-issue-handling`. Evidence JSON: blueprints/cold-email.md. Draft only: never send email.

## Procedure
1. **List.** `GET https://ember-email.replit.app/api/marketing/hunter/workflow` (Bearer `EMBER_API_KEY`; never print the key). Read `jobs` and `totals`. Returns recent owner-scoped jobs; if `totals.held` exceeds held jobs in `jobs`, report the gap (no other list path is documented). Select jobs held or failed on the Notion save (Nov 24: `state`/`phase` = `held`, `notionWriteAttempted` = false, Notion error in `message`: 429/rejected, connection/transport failure, incomplete response, or allowance unavailable). Do not write preflight `held`/`skipped` jobs (Hunter never ran).
2. **Reconcile first.** `POST /api/marketing/hunter/workflow/jobs/{id}/reconcile` (64-character hex id). Path must include `/api/marketing/` (else 404). Receipt-only: never PATCHes or re-runs a paid lookup. On 200, do not also PATCH.
3. **On 409 `HUNTER_NO_WRITE_RECEIPT`** ("No Notion write was attempted... cannot be replayed"): re-read the row. Write only if Status is still `Email Lookup` and Hunter Email Status and Hunter Evidence are empty; otherwise skip. Never write Website Retry or Failed - Website rows; Lead Research owns Website Retry.
4. **Write Ember's field format, then read back.** Verified + usable email: Status = `Ready for Summary`. Unknown and no usable email: Status = `Failed` (Nov 18 rule; Extraction Note: blueprint). Hunter never ran: leave the row at Email Lookup; do not write. Field layout: blueprint.
5. **Verify.** Re-read: Status, Hunter Email Status, Extraction Note (when Failed), and Evidence JSON must match. Log job id and outcome.

## Never (this recovery path)
- Re-run Hunter, call `POST /api/marketing/hunter/workflow/run`, or spend credits to recover a missed Notion save.
- Write over a row no longer at Email Lookup or that already has Hunter fields.
- Invent an email, or mark Verified when `usableEmails` is empty. No real prospect names or emails in public examples.

## Daily check, >10 Website Emails (Grok Bot; scoped exception, Brennan-approved 2026-11-25)
Separate from save recovery (step 0c of the same 12:30 PM check). Ember holds a row with more than 10 Website Emails before any paid call and does not return to it. Flag any high-review Email Lookup row waiting >24h. For >10 source addresses only: trim Website Emails to the best 10 (owner and named people first, then info@) without changing Status; record the reduction in Extraction Note; then Grok Bot may `POST /api/marketing/hunter/workflow/run` `{"pageIds":[...]}` (verify_email and search_domain only; never Email Finder; never to replay a paid or interrupted job). Detail and requested Ember fixes: blueprint.
