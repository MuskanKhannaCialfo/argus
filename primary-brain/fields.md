# Fields — What to Collect

> **Read first.** This file defines the canonical data model. Every agent reads it
> before scraping. Do not invent fields not listed here; to add a field, update
> this file (see [MAINTAINING.md](../MAINTAINING.md)).

## ⚠️ Data is not flat

University admissions data is **multi-dimensional**. A single "tuition fee" or
"deadline" is almost never one value. The same field varies by:

- **Program** (e.g. BSc Computer Science vs MSc Finance)
- **Intake** (e.g. Fall 2026 vs Spring 2027)
- **Applicant type** (domestic vs international)
- **Campus** (e.g. main campus vs satellite campus)
- **Academic year**

Never record a value without recording **which entity it belongs to**. A fee with
no program/intake/applicant-type context is unusable.

## Entity hierarchy

```
University
└── Program
    └── Intake
        └── Applicant type (domestic / international)
            └── Campus
```

Most per-offering fields live at the **Intake × Applicant type** level (and
sometimes × Campus). University- and program-level fields are more stable.

## Canonical field list

### University-level (stable)
| Field | Notes |
|---|---|
| `name` | Official university name |
| `country` | ISO 3166 alpha-2 (`sg`, `uk`, `us`) |
| `city` | Primary city |
| `official_domain` | Authoritative domain, e.g. `nus.edu.sg` |
| `aliases` | Common names/abbreviations (e.g. "NUS") |

### Program-level
| Field | Notes |
|---|---|
| `program_name` | Full program title |
| `degree_level` | Controlled set — see [glossary.md](glossary.md) |
| `duration` | e.g. "4 years", "24 months" |
| `study_mode` | full-time / part-time / online |

### Per Intake × Applicant type (× Campus where relevant)
| Field | Notes |
|---|---|
| `application_open_date` | ISO date |
| `application_deadline` | ISO date — the date applications close (not reply-by) |
| `intake_start_date` | ISO date — when the term starts |
| `tuition_fee` | Amount + ISO currency (see [output-format.md](output-format.md)) |
| `entry_requirements` | Academic/grade requirements |
| `english_requirements` | IELTS/TOEFL/etc. thresholds |
| `scholarships` | Named scholarships / financial aid applicable |

### Contact
| Field | Notes |
|---|---|
| `admissions_email` | |
| `admissions_phone` | |
| `admissions_page_url` | Canonical admissions landing page |

## What every value must record

For each value, the agent records:

1. **The value** (normalized per [output-format.md](output-format.md)).
2. **The entity** it belongs to (university / program / intake / applicant type /
   campus, as applicable).
3. **Provenance** (source URL, snippet, retrieved-at, playbook version).
4. **Completeness state**, one of:
   - `found` — value located and captured.
   - `not_found` — looked for it, could not locate it (see [glossary.md](glossary.md)).
   - `not_applicable` — the field genuinely does not apply to this entity.

See [examples.md](examples.md) for `not_found` vs `not_applicable` traps.
