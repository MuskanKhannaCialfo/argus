---
university: ""              # Official name
country: ""                 # ISO 3166 alpha-2: sg | uk | us
city: ""
official_domain: ""         # e.g. nus.edu.sg
aliases: []                 # e.g. ["NUS"]
status: "draft"             # draft | active | needs-repair
last_reviewed: ""           # ISO YYYY-MM-DD
---

# <University> — Plan

> University-level **plan**. Decides how this university is crawled and which
> source playbook owns which fields. Site-specific only; global rules live in
> [primary-brain/](../../../primary-brain/). One folder per university; one
> `.md` per source (different fields come from different sources via different
> [access methods](../../../primary-brain/scraping-rules.md)).

## Overview

How the site is organized and the overall strategy for getting the data.

## Access methods available

What works for this site and what to prefer (see
[scraping-rules.md](../../../primary-brain/scraping-rules.md)).

| Access method | Used for | Notes |
|---|---|---|
| api | | |
| static-http | | |
| headless-browser | | |
| headed-browser | | |
| pdf | | |

## Source playbooks

One row per source `.md` in this folder.

| Playbook | Source / scope | Access method | Fields covered | Status |
|---|---|---|---|---|

## Field coverage map

Which source playbook is authoritative for each field group (so nothing is
double-owned or missed).

| Field group | Owning playbook |
|---|---|
| Programs | |
| Application dates | |
| Tuition fees | |
| Entry / English requirements | |
| Scholarships | |
| Contact | |

## How to extend

Add a new source playbook when a field group needs a different source or access
method: copy [source-playbook-template.md](../source-playbook-template.md) →
`<source-slug>.md`, fill it, then add it to **Source playbooks** and **Field
coverage map** above.
