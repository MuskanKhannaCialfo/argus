# Argus — Country Index

Top-level directory of countries. Universities are **not** listed here; they live
in each country's registry under [secondary-brain/](secondary-brain/).

| Country | Registry path | Universities |
|---|---|---|
| Singapore (sg) | [secondary-brain/sg/index.md](secondary-brain/sg/index.md) | 0 |
| United Kingdom (uk) | [secondary-brain/uk/index.md](secondary-brain/uk/index.md) | 0 |
| United States (us) | [secondary-brain/us/index.md](secondary-brain/us/index.md) | 0 |

## Adding a country

1. Create `secondary-brain/<cc>/` using an ISO 3166 alpha-2 code (lowercase).
2. Add `secondary-brain/<cc>/index.md` modeled on an existing registry.
3. Create the matching `ground-truth/<cc>/` folder (with `.gitkeep`).
4. Add a row to the table above (count `0`).

## Adding a university

Universities are added inside the relevant country's registry — see the
"Adding a university" steps in any `secondary-brain/<cc>/index.md`, then update
that country's count above.
