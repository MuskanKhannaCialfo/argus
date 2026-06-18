---
university: "National University of Singapore"
country: "sg"
official_domain: "nus.edu.sg"
source_scope: "Admissions dates, entry/English requirements, scholarships, contact, program names"
access_method: "static-http"
playbook_version: "0.1.0"
last_verified: "2026-06-18"
status: "draft"
---

# NUS — OAM Admissions Pages (static-http)

> Source playbook under [plan.md](plan.md). Covers OAM admissions content only.
> Fees live in [fees.md](fees.md). Global rules:
> [primary-brain/](../../../primary-brain/).

## Access

- **Method:** `static-http`. Most OAM text is in the served HTML.
- **Fallback:** if a section returns an empty shell, escalate to
  `headless-browser` and capture the rendered DOM
  ([scraping-rules.md](../../../primary-brain/scraping-rules.md)). Note the
  section in *Known quirks* if you have to.
- No login/region wall; no API discovered.

## Source map

| Field | Location / landmark |
|---|---|
| Application overview / pathways | `https://www.nus.edu.sg/oam/admissions/application-overview` — sidebar lists applicant pathways |
| Application open/close dates | `https://www.nus.edu.sg/oam/admissions/important-dates` — heading per qualification with an open→close range and `[Closed]`/open status |
| Entry / English requirements | `https://www.nus.edu.sg/oam/admissions/<pathway>` — "Admission Requirements" section |
| Programme prerequisites | OAM "Programme Prerequisites" — subject prerequisites per program |
| Scholarships | `https://nus.edu.sg/oam/scholarships/important-dates-and-application` — named scholarships by applicant status + application window |
| Contact | `https://www.nus.edu.sg/oam/` — OAM enquiry/contact section |

### Applicant pathway pages (applicant type / qualification)
- Singapore-Cambridge GCE A-Level
- Polytechnic Diploma from Singapore
- NUS High School Diploma
- IB Diploma
- International Qualifications for Singapore Citizens / Singapore Permanent Residents
- International Qualifications for Foreigners
- Transfer Applicants

## Navigation / fetch steps

1. Open **application-overview**; identify the applicant pathway you're scraping.
2. **Dates** → **important-dates**; find the heading matching the pathway; read
   the open→close range. `[Closed]` is current-cycle status, not part of the value.
3. **Requirements** → open that pathway's page; read "Admission Requirements";
   use "Programme Prerequisites" for program-specific subjects.
4. **Scholarships** → scholarships page; capture names under the matching
   applicant-status group with their application window.

## Entity mapping

- **Applicant type** = qualification pathway + SC / PR / International split. Map
  SC & PR → `domestic`; "International Qualifications for Foreigners" →
  `international` (see [fields.md](../../../primary-brain/fields.md)).
- **Intake**: single main **August** intake per AY (e.g. `2026-08`, "AY2026/2027").
- **Campus**: Kent Ridge (default).

## Known quirks

- Pathway-specific date windows; International Qualifications open earliest (early
  December). Don't apply one pathway's deadline to another.
- `[Closed]` text is cycle state, not the date value.
- Some OAM sections render client-side — escalate to `headless-browser` if the
  served HTML is empty.

## Verification notes

- Cross-check **deadlines** between *important-dates* and the individual pathway
  page — they should agree.
- Cross-check **scholarship windows** across listed merit scholarships (the common
  application window should match).
- Global five signals: [verification.md](../../../primary-brain/verification.md).

## Change log

| Date (ISO) | Version | Change | By |
|---|---|---|---|
| 2026-06-18 | 0.1.0 | Initial draft from live OAM site (AY2026/27) | argus |
