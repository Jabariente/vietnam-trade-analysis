# Corrections to v1

- I tested every headline number from v1 against the v2 data, using the rules in `definitions.md`.
- The script is `scripts/04_v1_claims.py` and the full result is `outputs/table/v1_claims_check.csv`.
- Most of the v1 numbers did not reproduce. I list them all, including the ones where the story still holds.

| v1 claim | Where v1 used it | v2 result | Verdict |
|---|---|---|---|
| Exports to the Netherlands grew 51% since the trade agreement | v1 README and an application essay | Vietnam side: +48.8% (2019 to 2023), +46.4% (2020 to 2023), +48.4% (average 2021 to 2023 against 2015 to 2019). I only get +51.6% if the end year is 2022, which I had not pre-stated | Not reproduced, but close |
| Electronics were 58% of exports to the Netherlands in 2019 | v1 README and an application essay | Vietnam side: 34.7% (HS 85) and 48.1% (HS 84+85). Netherlands-recorded: 46.6% and 57.4% | Reproduced only on the Netherlands-recorded series with HS 84+85 (57.4%) |
| Electronics were 72% in 2024 | v1 README and an application essay | Vietnam side ends in 2023: 42.9% (HS 85) and 54.9% (HS 84+85). Netherlands-recorded 2024: 46.8% and 65.0% | Not reproduced. The share did rise, by about 7 to 8 points, not 14 |
| Electronics were about 27% of exports to Italy | An application essay | 2023: 22.1% (HS 85) and 28.2% (HS 84+85). 2015: 43.5% and 51.8% | Not reproduced. The closest value is 1.2 points off |
| The Netherlands was 24.56% of EU imports (2024) | v1 methodology notes | EU side 2024: 25.7%. In 2023: 23.2% (EU side) and 23.5% (Vietnam side). Vietnam side 2024 is not available | Not reproduced. The share is in that range, but not that figure |

## What I take from this

- v1 used figures I had compiled from public sites, and the 2024 values were estimates. A number that sounds right is not a number I checked.
- v2 rebuilds every figure from files I downloaded myself and from scripts anyone can re-run.
- Part of the v1 story survives: electronics became a bigger part of what the Netherlands records. The size of the change was smaller than I claimed.
