# Verification — How to Decide a Value Is Trustworthy

> Applied by the [challenger](../agents/challenger.md) before any value is
> committed by the [updater](../agents/updater.md).

## Honest caveat: ground truth is scarce

For most fields there is **no independent authority** — the university's own
website is the source of record. We cannot "check the answer key." Verification
is therefore about **consistency, plausibility, and provenance**, not matching an
external truth. Treat [ground-truth/](../ground-truth/README.md) as a bonus when
it exists, not as the default.

## The five verification signals

1. **Cross-page corroboration** — does the same value appear on ≥2 independent
   pages (e.g. program page + fees page + faculty page)?
2. **Temporal stability** — is the value consistent with recently recorded
   history, or did it change implausibly? (See temporal history in
   [updater.md](../agents/updater.md).)
3. **Semantic / context check** — is the value attached to the **right entity**?
   (Right program, right intake, right applicant type — see [examples.md](examples.md).)
4. **Plausibility** — is it within a sane range? (A "tuition" of 12 or a deadline
   in the past for a future intake is suspect.)
5. **Ground truth** — where a confirmed reference value exists, compare.

## Conflict resolution order

When pages disagree, prefer in this order:

1. The **most specific** authoritative page (program/admissions page for that
   exact intake & applicant type) over a general overview.
2. The page with the **most recent** "last updated" / publication date.
3. The page closest to the **official admissions section** over marketing/news
   pages.
4. If still unresolved → **Flag** (do not silently pick one).

## Outcomes

| Outcome | Meaning | Action |
|---|---|---|
| **Pass** | Signals corroborate; high confidence | Value eligible for commit |
| **Flag** | Ambiguous, conflicting, or low confidence | Hold; needs human/repeat review |
| **Fail** | Wrong, implausible, or unfindable as specified | Reject value |

### Structural failures flag the playbook

If a value fails because a **landmark is missing**, the page **moved**, or the
**source map is wrong**, that is a structural failure: flag the **playbook**
(`status: needs-repair`) for the [playbook-repair](../agents/playbook-repair.md)
agent — not just the individual value. A bad playbook produces many bad values.
