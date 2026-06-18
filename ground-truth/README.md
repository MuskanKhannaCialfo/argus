# Ground Truth

Confirmed **reference values** — recorded **only where they can be reliably
verified** independently of the live scrape. This is deliberately sparse: for most
fields the university site is the sole authority and no ground truth exists (see
[verification.md](../primary-brain/verification.md)).

## Structure

Mirrors the country layout used elsewhere:

```
ground-truth/
├── sg/
├── uk/
└── us/
```

One file per university: `ground-truth/<cc>/<slug>.md` (matching the playbook
slug).

## What each entry records

| Field | Note |
|---|---|
| Entity | university / program / intake / applicant type / campus |
| Value | normalized per [output-format.md](../primary-brain/output-format.md) |
| Source | where it was confirmed (URL, official document, direct confirmation) |
| Date confirmed | ISO `YYYY-MM-DD` |

> Only add values you are highly confident in. A wrong "ground truth" is worse
> than none — it will be trusted over the live site.
