# Maintaining Argus

Conventions for keeping the knowledge base consistent. For the data model itself,
see [primary-brain/fields.md](primary-brain/fields.md).

## Naming

- **Country folders** — ISO 3166 alpha-2, lowercase (`sg`, `uk`, `us`).
- **Playbook filenames** — short slug (`nus.md`, `oxford.md`, `mit.md`). The same
  slug is reused in `ground-truth/<cc>/`.
- **Dates in content** — ISO `YYYY-MM-DD`.
- **Money** — amount + ISO 4217 currency code.

## Required vs optional fields

A playbook should at minimum let an agent reach the **required** fields:

- `name`
- `program_name`
- `degree_level`
- `application_deadline`
- `tuition_fee`

All other fields in [fields.md](primary-brain/fields.md) are **optional** — record
them when available, mark `not_found` / `not_applicable` otherwise.

## Re-scrape cadence (risk-based)

| Risk | Examples | Cadence |
|---|---|---|
| High | Deadlines, fees near intake; sites that change often | Frequent (e.g. monthly / pre-intake) |
| Medium | Entry/English requirements, scholarships | Periodic (e.g. quarterly) |
| Low | University name, city, domain | Rarely (e.g. yearly) |

A playbook flagged `needs-repair` is re-scraped only after
[playbook-repair](agents/playbook-repair.md) restores it to `active`.

## Adding a university (recap)

1. Copy [template/university-template.md](template/university-template.md) →
   `secondary-brain/<cc>/<slug>.md`.
2. Research the real site; fill the header and every section.
3. Add a row to `secondary-brain/<cc>/index.md` (status `draft`).
4. Bump the country count in [index.md](index.md).
5. Optionally seed [ground-truth/<cc>/<slug>.md](ground-truth/README.md).
6. Commit separately: `feat: add <university> playbook`.

## Adding a field

Do **not** invent fields ad hoc. Update
[primary-brain/fields.md](primary-brain/fields.md) (and the glossary if it
introduces a term) first, then use it.
