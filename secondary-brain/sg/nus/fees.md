---
university: "National University of Singapore"
country: "sg"
official_domain: "nus.edu.sg"
source_scope: "Undergraduate tuition fees"
access_method: "pdf"
playbook_version: "0.1.0"
last_verified: "2026-06-18"
status: "draft"
---

# NUS — Tuition Fees (pdf)

> Source playbook under [plan.md](plan.md). Covers `tuition_fee` only. Global
> rules: [primary-brain/](../../../primary-brain/).

## Access

- **Method:** `pdf`. The Registrar fees page does **not** embed figures; it links
  to an annual PDF ("The current annual tuition fees payable are set out [here]").
- Fetch the Registrar undergraduate fees page, follow the fees PDF link, then
  parse the PDF tables. Record the **PDF URL** as provenance.
- **Release cadence:** fees for each AY are published **Feb–Apr**. If the current
  AY's PDF isn't out yet, the field is `not_found` for that AY — do **not** carry
  the prior year forward as current.

## Source map

| Field | Location / landmark |
|---|---|
| Registrar fees page | Reached via "Tuition Fees" link on OAM application-overview |
| Fees PDF | "current annual tuition fees payable are set out [here]" link → annual PDF |
| Fee rows | PDF tables: program × applicant type (subsidised w/ MOE Tuition Grant vs non-subsidised) |

## Navigation / fetch steps

1. From OAM application-overview, follow **"Tuition Fees"** to the Registrar page.
2. Open the **annual fees PDF**.
3. Read the row for the target **program × applicant-type**; capture both the
   **subsidised** (MOE Tuition Grant) and **non-subsidised** figures where shown.

## Entity mapping

- **Applicant type / fee tier**: Singapore Citizen / PR / International, each with
  subsidised (MOE grant) vs non-subsidised variants. Capture the tier + grant
  status explicitly; map SC & PR → `domestic`, International → `international`.
- **Intake / cohort**: fees are **cohort-based** (fixed for the whole candidature
  once enrolled), listed by AY of entry — always capture the AY.
- **Currency**: `SGD`.

## Known quirks

- Figures only in the PDF, not HTML.
- Subsidised vs non-subsidised are **two distinct values** for the same entity.
- Cohort-based pricing: the row is keyed by entry AY, not the current year.

## Verification notes

- The PDF is **authoritative over any third-party aggregator** (Shiksha,
  Collegedunia, etc.) — never source fees from aggregators.
- Plausibility-check against the prior AY's PDF (small year-on-year change
  expected); a large jump → Flag.
- Global five signals: [verification.md](../../../primary-brain/verification.md).

## Change log

| Date (ISO) | Version | Change | By |
|---|---|---|---|
| 2026-06-18 | 0.1.0 | Initial draft; fees confirmed PDF-only, released Feb–Apr | argus |
