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
- **[secondary-brain/](secondary-brain/)** — one **folder** per university,
  **site-specific only**. Each holds a `plan.md` (access strategy + which source
  covers which fields) plus one source playbook per (source × access method),
  because different fields come from different sources fetched different ways
  (API, static HTTP, headless/headed browser, PDF). Never duplicate global rules.

## How an agent uses this repo

1. **Read primary-brain/** — the contracts (what to collect, how to format, how to
   verify, how to behave).
2. **Read the plan** for the target university
   (`secondary-brain/<cc>/<slug>/plan.md`), then the source playbook(s) that own
   the fields you need. Given only a URL with no plan yet, the crawler first
   decides how to crawl and **creates** the plan + playbooks (see
   [agents/crawler.md](agents/crawler.md)).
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
├── secondary-brain/          # per-university folders, by country
│   ├── sg/
│   │   ├── index.md          # country registry
│   │   └── nus/              # one folder per university
│   │       ├── plan.md       # access strategy + field coverage map
│   │       ├── oam-web.md    # source playbook (static-http)
│   │       └── fees.md       # source playbook (pdf)
│   ├── uk/index.md
│   └── us/index.md
│
└── template/
    ├── university-plan-template.md
    └── source-playbook-template.md
```

## Rules of thumb

- **Markdown only** — no scrapers, pipelines, or executable code lives here.
- **Don't duplicate** global rules inside playbooks.
- **Registries are per country**, not one global list.
- **When unsure, flag — never fabricate.**
- **Git history is the audit trail** for playbook changes, repairs, and rollbacks.

See [MAINTAINING.md](MAINTAINING.md) for conventions and how to add a university.
