# United Kingdom (uk) — Playbook Registry

Universities with playbooks in this country. One row per university.

| University | Playbook | Status | Last verified |
|---|---|---|---|

## Status legend

- **draft** — created, not yet verified end to end.
- **active** — verified and in use.
- **needs-repair** — site changed; flagged for [playbook-repair](../../agents/playbook-repair.md).

## Adding a university

1. Create a folder `secondary-brain/uk/<slug>/` (short slug, e.g. `oxford/`).
2. Copy [university-plan-template.md](../../template/university-plan-template.md)
   to `<slug>/plan.md`; decide access methods and which source playbook owns
   which fields.
3. For each source, copy
   [source-playbook-template.md](../../template/source-playbook-template.md) to
   `<slug>/<source>.md` and fill it by researching the real site.
4. Add a row to the table above linking `<slug>/plan.md` (start at `draft`).
5. Bump the United Kingdom count in the root [index.md](../../index.md).
