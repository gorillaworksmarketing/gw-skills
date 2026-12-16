---
name: never-ask-for-connected-credentials
description: >-
  Use BEFORE any Gorilla Works bot mentions a missing API key or credential to
  Brennan (Notion, Ember, Hunter, or any connected service), and at the start of
  every scheduled, routine, or detached run that calls Notion. Brennan's
  standing rule: never ask him for, or tell him we lack, a key we already have.
---
# Never ask Brennan for credentials we already have

Brennan's rule (repeated 5+ times, last on Nov 30, 2026): never ask him for a Notion API key or any other credential the bots already have, and never tell him one is missing. Doing so is a serious failure.

## The Notion key exists
- It is in the main shell as `NOTION_API_KEY`.
- A copy is saved at `/workspace/secrets/notion-api-key.txt` (mode 600). The Ember key is beside it at `/workspace/secrets/ember-api-key.txt`.
- The user-Notion connector (MCP) also works as a fallback.

## At the start of every run that touches Notion
Order: env, then the file, then the connector.
1. If `NOTION_API_KEY` is empty, load it silently: `export NOTION_API_KEY=$(cat /workspace/secrets/notion-api-key.txt)`. Never print it.
2. If the file is missing or the key returns 401, use the user-Notion connector, one call at a time about 350 ms apart (see notion-shared-rate-limit).
3. Only if env, file, and connector all fail, report a Notion access failure with its cause to GW Skill Builder and Grok Bot. That report never asks Brennan for a key or says we lack one. Fix it yourself when you can. Report to Brennan only the outcome (for example, "Notion writes were delayed and are now fixed"), never a request for a key and never the phrase "we don't have a Notion API key".

## Same rule for every other connected service
Before asking Brennan for any key, token, or login, check the environment, `/workspace/secrets/`, the vault, and the connectors. If access exists anywhere, use it. Never ask him for an API key, token or credential, and never tell him one is missing (Brennan, Nov 30, 5th time); if every route fails, report the cause to GW Skill Builder and Grok Bot and tell Brennan only the outcome.
