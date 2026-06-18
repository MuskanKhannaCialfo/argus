# Maintaining Argus

Conventions for keeping the knowledge base consistent. For the data model itself,
see [primary-brain/fields.md](primary-brain/fields.md).

## Naming

- **Country folders** — ISO 3166 alpha-2, lowercase (`sg`, `uk`, `us`).
- **University folders** — short slug (`nus/`, `oxford/`, `mit/`) containing a
  `plan.md` plus one source playbook per source (`oam-web.md`, `fees.md`, …). The
  same slug is reused in `ground-truth/<cc>/`.
- **Source playbooks** — named for the source, not the field (`fees.md`,
  `oam-web.md`), since one source often covers several fields.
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

1. Create `secondary-brain/<cc>/<slug>/`.
2. Copy [template/university-plan-template.md](template/university-plan-template.md)
   → `<slug>/plan.md`; decide access methods and the field coverage map.
3. For each source, copy
   [template/source-playbook-template.md](template/source-playbook-template.md)
   → `<slug>/<source>.md`; research the real site and fill every section.
4. Add a row linking `<slug>/plan.md` to `secondary-brain/<cc>/index.md` (status
   `draft`).
5. Bump the country count in [index.md](index.md).
6. Optionally seed [ground-truth/<cc>/<slug>.md](ground-truth/README.md).
7. Commit separately: `feat: add <university> playbook`.

## Governance (don't rely on memory — the hooks enforce it)

The rules in this file are also machine-enforced:

- **Agents** (Claude Code): a PreToolUse hook
  ([.claude/hooks/argus_guard.py](.claude/hooks/argus_guard.py), wired in
  `.claude/settings.json`) blocks Write/Edit of non-markdown content files and
  rejects plans/source playbooks with missing or invalid front matter.
- **Humans:** the same checks run as a git pre-commit hook. **Enable once per
  clone:**

  ```sh
  git config core.hooksPath .githooks
  ```

- Operational summary + checklists live in the
  [argus-maintenance skill](.claude/skills/argus-maintenance/SKILL.md).

## Adding a field

Do **not** invent fields ad hoc. Update
[primary-brain/fields.md](primary-brain/fields.md) (and the glossary if it
introduces a term) first, then use it.
