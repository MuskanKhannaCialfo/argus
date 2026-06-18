# Output Format — How to Return Data

> Defines the record contract agents emit. Pairs with [fields.md](fields.md)
> (what) and [verification.md](verification.md) (trust).

## One record per (field × entity)

Each extracted value is its own record. Do **not** bundle multiple fields or
multiple entities into one record. A program with two intakes and two applicant
types produces separate records for each (field × intake × applicant type).

## Record shape

```json
{
  "university": "National University of Singapore",
  "entity": {
    "program": "BSc Computer Science",
    "intake": "2026-08",
    "applicant_type": "international",
    "campus": "Kent Ridge"
  },
  "field": "tuition_fee",
  "value": { "amount": 37550, "currency": "SGD" },
  "completeness": "found",
  "confidence": 0.92,
  "provenance": {
    "source_url": "https://www.nus.edu.sg/.../fees",
    "snippet": "International students: S$37,550 per academic year",
    "retrieved_at": "2026-06-18",
    "playbook_version": "1.0.0"
  }
}
```

## Field semantics

- `entity` — only include the levels that apply. University-level fields may have
  an empty/omitted entity beyond the university name.
- `value` — normalized (see rules below). For `not_found` / `not_applicable`,
  `value` is `null`.
- `completeness` — `found` / `not_found` / `not_applicable` (see [fields.md](fields.md)).
- `confidence` — `0`–`1`. Reflects extraction certainty, set/adjusted during
  verification (see [verification.md](verification.md)).
- `provenance` — always required, even for `not_found` (record where you looked).

## Normalization rules

1. **Dates** → ISO `YYYY-MM-DD` (or `YYYY-MM` for an intake with no exact day).
2. **Money** → `{ "amount": <number>, "currency": "<ISO 4217>" }`. Strip
   thousands separators; keep the original string in `provenance.snippet`.
3. **Locale conversion** — convert locale formats (e.g. `1.234,56` → `1234.56`,
   `DD/MM/YYYY` → ISO) but **always preserve the original text in the snippet**.
4. **Currency** — use the ISO code shown on the page; do not convert currencies.
5. **Snippet** — keep it short but verbatim; it is the audit trail.
