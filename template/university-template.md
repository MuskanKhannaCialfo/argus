---
university: ""              # Official name, e.g. "National University of Singapore"
country: ""                 # ISO 3166 alpha-2: sg | uk | us
city: ""
official_domain: ""         # e.g. nus.edu.sg
aliases: []                 # e.g. ["NUS"]
playbook_version: "0.1.0"   # bump on every structural change (see change log)
last_verified: ""           # ISO YYYY-MM-DD a human/agent last confirmed this
locale:
  language: ""              # e.g. en
  currency: ""              # ISO 4217, e.g. SGD
  date_format: ""           # observed on site, e.g. DD/MM/YYYY
status: "draft"             # draft | active | needs-repair
---

# <University> Playbook

> Site-specific instructions only. Global rules live in
> [primary-brain/](../../primary-brain/) — do not duplicate them here.

## Overview

Brief orientation: how this site is organized, where admissions content lives,
and anything an agent should know before starting.

## Source map

Map each field group to where it lives. Favor **landmarks** (stable headings,
labels, link text) over fragile CSS/XPath selectors.

| Field group | URL | Location / landmark |
|---|---|---|
| Programs list | | |
| Application dates | | |
| Tuition fees | | |
| Entry requirements | | |
| English requirements | | |
| Scholarships | | |
| Contact | | |

## Navigation steps

Ordered steps an agent follows to reach each field group (clicks, tabs, filters,
applicant-type toggles, etc.).

1.

## Entity mapping

How this site expresses the entity hierarchy (program / intake / applicant type /
campus). E.g. "International vs Local toggled via a tab"; "Intakes listed as
'August 2026 / January 2027'".

## Known quirks

Site-specific gotchas: PDFs, JS-rendered sections, fee matrices, separate
domestic/international pages, region walls, inconsistent naming, etc.

## Verification notes

Site-specific cross-checks (e.g. "fees also appear on the faculty page —
cross-check"). Global verification rules: [verification.md](../../primary-brain/verification.md).

## Change log

| Date (ISO) | Version | Change | By |
|---|---|---|---|
| | 0.1.0 | Initial draft | |
