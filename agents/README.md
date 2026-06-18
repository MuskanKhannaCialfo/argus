# Agents — Role Prompts

These are **role prompts written in markdown, not code.** The agents that execute
them live elsewhere; this repo only tells them how to behave.

## Load order

Every agent loads context in this order, each layer narrowing the last:

1. **primary-brain/** — global contracts (fields, output format, verification,
   scraping rules, glossary, examples). Read first, always.
2. **This role file** — what *this* agent is responsible for.
3. **The university playbook** (`secondary-brain/<cc>/<slug>.md`) — site-specific
   instructions for the target university.

## The four roles

| Role | File | Responsibility | Touches |
|---|---|---|---|
| Crawler | [crawler.md](crawler.md) | Extract values + context using the playbook | data (raw) |
| Challenger | [challenger.md](challenger.md) | Independently verify before trust | data (verdicts) |
| Updater | [updater.md](updater.md) | Commit verified values only | data (committed) |
| Playbook-repair | [playbook-repair.md](playbook-repair.md) | Fix a playbook when the site changed | playbooks |

> Only **playbook-repair** edits playbooks. Only **updater** commits data. Keeping
> these separate is what makes the audit trail trustworthy.
