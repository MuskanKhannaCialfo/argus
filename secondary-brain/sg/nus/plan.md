---
university: "National University of Singapore"
country: "sg"
city: "Singapore"
official_domain: "nus.edu.sg"
aliases: ["NUS"]
status: "draft"
last_reviewed: "2026-06-18"
---

# National University of Singapore — Plan

> University-level plan. Global rules live in
> [primary-brain/](../../../primary-brain/). Different fields come from different
> sources via different [access methods](../../../primary-brain/scraping-rules.md),
> so this university has multiple source playbooks (one `.md` per source).

## Overview

Undergraduate admissions content lives under the **Office of Admissions (OAM)**
section (`nus.edu.sg/oam/`), organized **by applicant qualification pathway**.
Tuition fees are owned by the **Registrar** and published only as an annual
**PDF**. There is no public admissions API discovered as of last review, so the
OAM web pages are fetched directly; some render content client-side.

## Access methods available

| Access method | Used for | Notes |
|---|---|---|
| api | — | None discovered for undergrad admissions. Re-check on review. |
| static-http | Dates, requirements, scholarships, contact | Most OAM text is in served HTML. |
| headless-browser | OAM sections that render client-side | Fall back here when `static-http` returns an empty shell. |
| headed-browser | — | Not currently needed. |
| pdf | Tuition fees | Registrar annual fees PDF, released Feb–Apr. |

## Source playbooks

| Playbook | Source / scope | Access method | Fields covered | Status |
|---|---|---|---|---|
| [oam-web.md](oam-web.md) | OAM admissions pages | static-http (→ headless fallback) | application dates, entry/English requirements, scholarships, contact, program names | draft |
| [fees.md](fees.md) | Registrar fees PDF | pdf | tuition_fee (by applicant type, MOE grant) | draft |

## Field coverage map

| Field group | Owning playbook |
|---|---|
| Programs | [oam-web.md](oam-web.md) (names) |
| Application dates | [oam-web.md](oam-web.md) |
| Tuition fees | [fees.md](fees.md) |
| Entry / English requirements | [oam-web.md](oam-web.md) |
| Scholarships | [oam-web.md](oam-web.md) |
| Contact | [oam-web.md](oam-web.md) |

## How to extend

Add a source playbook when a field group needs a different source/method (e.g. a
faculty program catalogue): copy
[source-playbook-template.md](../../../template/source-playbook-template.md) →
`<source-slug>.md`, fill it, then add rows to **Source playbooks** and **Field
coverage map** above.
