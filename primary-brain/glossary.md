# Glossary — Controlled Vocabulary

> So every agent interprets terms identically. **Extend this over time** as new
> ambiguities surface; do not redefine terms inside individual playbooks.

| Term | Definition |
|---|---|
| **Intake** | A specific entry point in time for a program (e.g. `2026-08`, "Fall 2026"). A program may have multiple intakes per year. |
| **Application deadline** | The date by which an application must be **submitted**. Distinct from "reply-by"/"offer acceptance" deadlines and "document submission" deadlines. |
| **Applicant type** | Whether the applicant is **domestic** (home/local) or **international**. Fees and requirements commonly differ by type. |
| **Degree level** | Controlled set: `foundation`, `diploma`, `bachelor`, `master`, `doctorate`, `certificate`. Map site-specific terms to one of these. |
| **Tuition fee** | The cost of instruction for the offering, **excluding** living costs, application fees, and miscellaneous fees unless explicitly stated. Always carries an entity + currency. |
| **`not_found`** | The field was searched for following the playbook but could not be located. It may exist; we did not find it. |
| **`not_applicable`** | The field genuinely does not apply to this entity (e.g. "English requirements" for a domestic applicant where none are stated as required). Not the same as `not_found`. |
| **Access method** | How a source is fetched: `api`, `static-http`, `headless-browser`, `headed-browser`, or `pdf`. Chosen per source — see [scraping-rules.md](scraping-rules.md). |
| **Source playbook** | One `.md` under a university folder describing how to get a specific set of fields from one source via one access method. A university has several. |
| **University plan** | The `plan.md` at the top of a university folder: the access strategy and the map of which source playbook covers which fields. |

> See [fields.md](fields.md) for the field model and [examples.md](examples.md)
> for `not_found` vs `not_applicable` in practice.
