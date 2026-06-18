# Examples — Good vs Bad Extraction

> Teaching cases for the most common traps. Pairs with [fields.md](fields.md),
> [glossary.md](glossary.md), and [verification.md](verification.md).

## Trap 1 — Right entity (read the table cell, not a stray number)

A fees page shows:

| Program | Domestic | International |
|---|---|---|
| BSc Computer Science | S$8,200 | S$37,550 |
| MSc Finance | S$15,000 | S$55,000 |

❌ **Bad** — capture `tuition_fee = 37550` with no entity. *Which program? Which
applicant type?* Unusable.

✅ **Good** — capture the **cell** with its row + column:
```json
{ "field": "tuition_fee",
  "entity": { "program": "BSc Computer Science", "applicant_type": "international" },
  "value": { "amount": 37550, "currency": "SGD" } }
```

## Trap 2 — Right meaning (application deadline vs reply-by)

Page text: *"Apply by 15 Jan 2026. Successful applicants must accept their offer
by 30 Apr 2026."*

❌ **Bad** — record `application_deadline = 2026-04-30`. That's the **offer
acceptance** date, not the application deadline.

✅ **Good** — `application_deadline = 2026-01-15`. The reply-by date is a
different field (and not in our model — leave it out). See [glossary.md](glossary.md).

## Trap 3 — `not_found` vs `not_applicable`

Scenario A: The program page never lists English requirements anywhere you looked.
→ `completeness: not_found` (it may exist; you didn't find it).

Scenario B: The page explicitly states English requirements apply **only** to
international applicants, and you're recording for a **domestic** applicant.
→ `completeness: not_applicable` (genuinely doesn't apply).

❌ **Bad** — marking a missing value `not_applicable` to "tidy up". This hides a
gap and misleads downstream consumers.

✅ **Good** — only use `not_applicable` when the page (or the field model) makes it
genuinely inapplicable; otherwise `not_found`.

## Trap 4 — Don't trust a single page

A program brochure PDF says the deadline is 1 Mar; the admissions page says
15 Jan. ❌ Don't silently pick one. ✅ Apply conflict-resolution order and, if
unresolved, **Flag** (see [verification.md](verification.md)).
