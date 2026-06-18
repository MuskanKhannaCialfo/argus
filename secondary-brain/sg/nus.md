---
university: "National University of Singapore"
country: "sg"
city: "Singapore"
official_domain: "nus.edu.sg"
aliases: ["NUS"]
playbook_version: "0.1.0"
last_verified: "2026-06-18"
locale:
  language: "en"
  currency: "SGD"
  date_format: "DD Month YYYY"   # e.g. "23 February 2026"
status: "draft"
---

# National University of Singapore Playbook

> Site-specific instructions only. Global rules live in
> [primary-brain/](../../primary-brain/) — do not duplicate them here.

## Overview

Undergraduate admissions content lives under the **Office of Admissions (OAM)**
section at `nus.edu.sg/oam/`. The site is organized **by applicant qualification
pathway**, not by program — applicant type is the primary axis here. Tuition fees
are owned by a different office (the **Registrar**) and are published as an annual
**PDF**, not inline HTML. Scholarships are a separate OAM sub-section.

## Source map

| Field group | URL | Location / landmark |
|---|---|---|
| Admissions landing | `https://www.nus.edu.sg/oam/admissions/admissions` | OAM "Undergraduate Admissions" |
| Application overview | `https://www.nus.edu.sg/oam/admissions/application-overview` | Sidebar lists applicant pathways; "Tuition Fees", "Living Costs", "Scholarships" links |
| Application dates | `https://www.nus.edu.sg/oam/admissions/important-dates` | Headings per qualification, each with an open→close date range and `[Closed]`/open status |
| Entry requirements | `https://www.nus.edu.sg/oam/admissions/<pathway>` | Each applicant pathway page has an "Admission Requirements" section |
| Programme prerequisites | `https://www.nus.edu.sg/oam/` → "Programme Prerequisites" | Subject prerequisites per program |
| Tuition fees | Registrar fees page → linked **PDF** (see quirks) | "The current annual tuition fees payable are set out [here]" link to PDF |
| Scholarships | `https://nus.edu.sg/oam/scholarships/important-dates-and-application` | Named scholarships grouped by applicant status + application window |
| Contact | `https://www.nus.edu.sg/oam/` | OAM contact / enquiry section |

### Applicant pathway pages (applicant type / qualification)
Reached from the application-overview sidebar; each maps to an entry-requirements page:
- Singapore-Cambridge GCE A-Level
- Polytechnic Diploma from Singapore
- NUS High School Diploma
- IB Diploma
- International Qualifications for Singapore Citizens / Singapore Permanent Residents
- International Qualifications for Foreigners
- Transfer Applicants

## Navigation steps

1. Start at **application-overview**; read the sidebar to identify which applicant
   pathway you are scraping for.
2. For **dates** → open **important-dates**; find the heading matching the
   pathway; read the open→close range. Note the `[Closed]` marker only reflects
   the current cycle's status, not the field value.
3. For **entry / English requirements** → open that pathway's page and read its
   "Admission Requirements" section; use "Programme Prerequisites" for
   program-specific subjects.
4. For **fees** → follow the "Tuition Fees" link from application-overview to the
   Registrar page, then open the **annual fees PDF** and read the row for the
   program × applicant-type (subsidised w/ MOE Tuition Grant vs non-subsidised).
5. For **scholarships** → open the scholarships "important dates and application"
   page; capture names under the matching applicant-status group + window.

## Entity mapping

- **Applicant type** is expressed as the **qualification pathway** plus a
  fee/scholarship split of *Singapore Citizen / PR / International*. Map to the
  `domestic` / `international` model in [fields.md](../../primary-brain/fields.md):
  SC & PR → `domestic`; "International Qualifications for Foreigners" and
  non-subsidised fees → `international`.
- **Intake**: a single main **August** intake per academic year (e.g. `2026-08`,
  "AY2026/2027").
- **Campus**: Kent Ridge (default). No domestic/international campus split.
- **Program**: read program-level fields from the relevant
  Faculty/College pages and the fees PDF rows.

## Known quirks

- **Fees are a PDF, released Feb–Apr.** The Registrar page does not embed figures;
  it links to an annual PDF ("fees for each academic year are published annually
  in Feb to Apr"). If the current AY PDF isn't out yet, the field is `not_found`
  for that AY — do **not** carry forward the prior year as if current.
- **Cohort-based fees**: once enrolled, a student's fee is fixed for their whole
  candidature, so the PDF lists fees *by cohort/AY of entry* — capture the AY.
- **MOE Tuition Grant**: international students can take a subsidised fee in
  exchange for a 3-year work bond. Capture both the subsidised and non-subsidised
  figures as distinct values where shown.
- **Pathway-specific date windows**: each qualification has its own open/close
  dates; International Qualifications open earliest (early December). Don't apply
  one pathway's deadline to another.
- **`[Closed]` status text** is cycle state, not part of the date value.
- Some OAM pages render content client-side; capture the rendered text, not an
  empty shell ([scraping-rules.md](../../primary-brain/scraping-rules.md)).

## Verification notes

- Cross-check **application deadlines** between *important-dates* and the
  individual pathway page — both should agree.
- Cross-check **scholarship application windows**: the common-application window
  (1 Feb – 19 Mar 2026 for AY2026/27) should match across listed merit
  scholarships.
- For **fees**, the PDF is authoritative over any third-party aggregator
  (Shiksha/Collegedunia etc.) — never source fees from aggregators.
- Apply the global five signals: [verification.md](../../primary-brain/verification.md).

## Change log

| Date (ISO) | Version | Change | By |
|---|---|---|---|
| 2026-06-18 | 0.1.0 | Initial draft from live OAM site research (AY2026/27 cycle) | argus |
