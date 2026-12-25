# Corrections to v1

- I tested each headline number from v1 against the v2 data, using the rules in [definitions.md](definitions.md).
- Script: [04_v1_claims.py](../scripts/04_v1_claims.py). Full result: [v1_claims_check.csv](../outputs/table/v1_claims_check.csv).
- A number of v1 figures did not reproduce. 

| v1 claim | Where v1 used it | v2 result | Verdict |
|---|---|---|---|
| Exports to the Netherlands grew 51% since the trade agreement | v1 README and an application essay | Vietnam side: +48.8% (2019 to 2023), +46.4% (2020 to 2023), +48.4% (average 2021 to 2023 against 2015 to 2019). I only get +51.6% if the end year is 2022, which I had not set in advance | Not reproduced, but close |
| Electronics were 58% of exports to the Netherlands in 2019 | v1 README and an application essay | Vietnam side: 34.7% (HS 85) and 48.1% (HS 84+85). Netherlands records: 46.6% and 57.4% | Reproduced only on the Netherlands records with HS 84+85 (57.4%) |
| Electronics were 72% in 2024 | v1 README and an application essay | Vietnam side ends in 2023: 42.9% (HS 85) and 54.9% (HS 84+85). Netherlands records 2024: 46.8% and 65.0% | Not reproduced |
| Electronics were about 27% of exports to Italy | An application essay | 2023: 22.1% (HS 85) and 28.2% (HS 84+85). 2015: 43.5% and 51.8% | Not reproduced. The closest value is 1.2 points off |
| The Netherlands was 24.56% of EU imports (2024) | v1 methodology notes | EU side 2024: 25.7%. 2023: 23.2% (EU side) and 23.5% (Vietnam side) | Not reproduced |

## What I take from this

- v1 used figures I had compiled from public sites, and the 2024 values were estimates.
- v2 rebuilds the figures from files I downloaded and from scripts anyone can re-run.
- Part of the v1 story remains accurate: electronics and machinery became a bigger part of what the Netherlands records.
- The rise was about half what I claimed: roughly 7 to 8 points, not 14.
- Constant cross-check, reassessments with new methods are prerequisites to ensure the accuracy of any projects.
- Will continue to recheck, improve, and expand my analysis and further research
