---
university: ""              # Official name (must match the plan)
country: ""                 # ISO 3166 alpha-2: sg | uk | us
official_domain: ""
source_scope: ""            # what this playbook covers, e.g. "Admissions dates & requirements"
access_method: ""           # api | static-http | headless-browser | headed-browser | pdf
playbook_version: "0.1.0"   # bump on every structural change (see change log)
last_verified: ""           # ISO YYYY-MM-DD
status: "draft"             # draft | active | needs-repair
---

# <University> — <Source scope> (<access_method>)

> One **source playbook**. Covers the fields in `source_scope` only. Belongs to a
> university folder governed by its [plan](plan.md). Global rules:
> [primary-brain/](../../../primary-brain/) — do not duplicate them here.

## Access

How to fetch this source (the chosen
[access method](../../../primary-brain/scraping-rules.md) and why):
- **Method:** `<access_method>`
- For `api`: endpoint(s), params, auth/none, response shape.
- For `static-http`: URL(s) and that no JS is required.
- For `headless-browser` / `headed-browser`: what must render/interact, the
  landmark to wait for.
- For `pdf`: document URL, where it's linked, release cadence.

## Source map

| Field | Location / landmark (favor landmarks over fragile selectors) |
|---|---|

## Navigation / fetch steps

1.

## Entity mapping

How this source expresses program / intake / applicant type / campus.

## Known quirks

Source-specific gotchas (rendering, tables, PDFs, toggles, anti-bot, etc.).

## Verification notes

Source-specific cross-checks. Global rules:
[verification.md](../../../primary-brain/verification.md).

## Change log

| Date (ISO) | Version | Change | By |
|---|---|---|---|
| | 0.1.0 | Initial draft | |
