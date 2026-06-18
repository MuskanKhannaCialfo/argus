---
name: argus-maintenance
description: Rules and checklists for safely maintaining the Argus knowledge base — adding or repairing university playbooks, adding fields/countries, and keeping registries in sync. Use whenever editing anything under this repo (primary-brain, secondary-brain, agents, template, ground-truth, or root docs).
---

# Maintaining Argus — Rules & Checklists

Argus is a **markdown knowledge base** that instructs scraping agents. Follow
these rules so humans and agents don't break the contracts. The canonical docs
are [README.md](../../../README.md), [MAINTAINING.md](../../../MAINTAINING.md),
and [primary-brain/](../../../primary-brain/) — this skill is the operational
summary + checklists.

## Hard rules (enforced by hooks — see below)

1. **Markdown only.** Every content file is `.md`. No scrapers, pipelines, or any
   executable code in the knowledge base. (Tooling under `.claude/` / `.githooks/`
   is the only exception, and it is governance, not KB content.)
2. **Two-brain model.** Global rules live in `primary-brain/`; site-specific
   instructions live in `secondary-brain/`. **Never duplicate** global rules
   inside a university playbook.
3. **A university is a folder.** `secondary-brain/<cc>/<slug>/` contains a
   `plan.md` plus one **source playbook** per (source × access method). Different
   fields come from different sources fetched different ways.
4. **Access method is explicit.** Every source playbook declares `access_method`:
   `api` | `static-http` | `headless-browser` | `headed-browser` | `pdf` (prefer
   the cheapest stable method; see
   [scraping-rules.md](../../../primary-brain/scraping-rules.md)).
5. **Registries are per country** and must stay in sync (row + count).
6. **Never fabricate.** Missing data is `not_found` / `not_applicable` — never an
   invented value.
7. **Git history is the audit trail.** Commit playbook changes separately and
   bump `playbook_version` + change log on structural edits.

## Required front matter

- **University plan** (`plan.md`): `university, country, city, official_domain,
  aliases, status, last_reviewed`.
- **Source playbook** (`<source>.md`): `university, country, official_domain,
  source_scope, access_method, playbook_version, last_verified, status`.
- `status` ∈ `draft | active | needs-repair`. `country` is ISO 3166 alpha-2.

## Checklist — add a university

1. `secondary-brain/<cc>/<slug>/` folder (short slug).
2. `plan.md` from [university-plan-template.md](../../../template/university-plan-template.md):
   decide access methods + field coverage map.
3. One `<source>.md` per source from
   [source-playbook-template.md](../../../template/source-playbook-template.md).
4. Add a row to `secondary-brain/<cc>/index.md` linking `<slug>/plan.md` (`draft`).
5. Bump the country count in [index.md](../../../index.md).
6. Optionally seed `ground-truth/<cc>/<slug>.md`.
7. Commit separately: `feat: add <university> playbook`.

## Checklist — add a source playbook to an existing university

1. Copy the source-playbook template → `<slug>/<source>.md`; set `access_method`.
2. Add it to the plan's **Source playbooks** table and **Field coverage map**.
3. Ensure no field is double-owned across playbooks.

## Checklist — repair a flagged playbook (`needs-repair`)

1. Re-explore; confirm what changed (moved pages, new tabs, API gained/lost).
2. Update access method / source map / navigation / quirks.
3. Bump `playbook_version` + add a change-log row; reset `status: active`.
4. High-risk rewrites → human sign-off first.

## Checklist — add a field or a country

- **Field:** update [fields.md](../../../primary-brain/fields.md) (and glossary if
  it introduces a term) **before** using it. Never invent ad-hoc fields.
- **Country:** create `secondary-brain/<cc>/` + `index.md` and `ground-truth/<cc>/`
  (with `.gitkeep`); add a row to root [index.md](../../../index.md).

## Enforcement (so mistakes are caught, not just documented)

- **Agents:** a Claude Code **PreToolUse** hook
  ([.claude/hooks/argus_guard.py](../../hooks/argus_guard.py)) blocks Write/Edit of
  non-markdown content files and warns on missing front matter.
- **Humans:** a **git pre-commit** hook ([.githooks/pre-commit](../../../.githooks/pre-commit))
  runs the same checks; enable once with `git config core.hooksPath .githooks`.
- **Registry sync (warning, non-blocking):** the pre-commit guard also warns when
  the root `index.md` count ≠ the number of university folders, when a folder
  lacks a `plan.md`, or when a folder isn't listed in its country registry. These
  print as `⚠` but never block — fix them to keep registries honest.
