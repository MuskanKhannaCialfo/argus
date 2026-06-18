# Project Argus

Argus is a **markdown knowledge base** that tells AI agents how to scrape
structured admissions data from university websites — *what* to collect, *where*
to find it, and *how* to verify it. **The agents are the doers; this repository is
purely their instructions.** There is no application code here, by design.

University data is scattered, inconsistent, and changes over time. Argus tames
that with a per-university "playbook" plus shared global rules that apply
everywhere.

## Two-brain model

- **[primary-brain/](primary-brain/)** — global knowledge every agent reads first:
  fields, output format, verification, scraping rules, glossary, examples.
- **[secondary-brain/](secondary-brain/)** — one playbook per university,
  **site-specific only**. Never duplicate global rules in a playbook.

## How an agent uses this repo

1. **Read primary-brain/** — the contracts (what to collect, how to format, how to
   verify, how to behave).
2. **Read the playbook** for the target university
   (`secondary-brain/<cc>/<slug>.md`).
3. **Scrape → verify → return** following the role prompt in [agents/](agents/).

The roles are separated: [crawler](agents/crawler.md) extracts,
[challenger](agents/challenger.md) verifies, [updater](agents/updater.md) commits
data only, [playbook-repair](agents/playbook-repair.md) fixes playbooks only.

## Directory tree

```
argus/
├── README.md
├── MAINTAINING.md
├── index.md                  # country index
├── .gitignore
│
├── agents/                   # role prompts (markdown, not code)
│   ├── README.md
│   ├── crawler.md
│   ├── challenger.md
│   ├── updater.md
│   └── playbook-repair.md
│
├── primary-brain/            # global contracts
│   ├── fields.md
│   ├── output-format.md
│   ├── verification.md
│   ├── scraping-rules.md
│   ├── glossary.md
│   └── examples.md
│
├── ground-truth/             # confirmed reference values (sparse)
│   ├── README.md
│   ├── sg/  uk/  us/
│
├── secondary-brain/          # per-university playbooks, by country
│   ├── sg/index.md
│   ├── uk/index.md
│   └── us/index.md
│
└── template/
    └── university-template.md
```

## Rules of thumb

- **Markdown only** — no scrapers, pipelines, or executable code lives here.
- **Don't duplicate** global rules inside playbooks.
- **Registries are per country**, not one global list.
- **When unsure, flag — never fabricate.**
- **Git history is the audit trail** for playbook changes, repairs, and rollbacks.

See [MAINTAINING.md](MAINTAINING.md) for conventions and how to add a university.
