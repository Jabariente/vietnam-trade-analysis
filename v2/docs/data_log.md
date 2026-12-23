# Data log

I downloaded these files myself and did not edit them.

## 1. Downloads

| ID | File | Source and filters | Added to GitHub | Rows |
|---|---|---|---|---|
| D1 | `vn_export_to_nl.csv` | UN Comtrade. Reporter Viet Nam, partner Netherlands, second partner World, export, annual, HS, TOTAL + all 2-digit chapters, 2015 to 2025 | 2026-12-20 | 790 |
| D2 | `vn_export_to_eu27.csv` | Same as D1, with the 27 EU countries as partners | 2026-12-20 | 14,726 |
| D3 | `eu27_import_from_vn.csv` | Eurostat DS-045409. Reporter EU27_2020, partner Viet Nam, import, annual, TOTAL + 2-digit chapters, value in euros, 2015 to 2025 | 2026-12-20 | 1,072 |
| D4 | `member_states_import_from_vn.csv` | Same as D3, with the 27 member states as reporters | 2026-12-20 | 20,951 |
| D5 | `ecb_eurusd_yearly.csv` | ECB Data Portal, series `EXR.A.USD.EUR.SP00.A` | 2026-12-21 | 27 (I use 2015 to 2025) |

Comtrade had no Vietnam data for 2024 or 2025 when I downloaded it.

## 2. Exchange rates (USD per 1 euro, yearly average)

| 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1.1095 | 1.1069 | 1.1297 | 1.1810 | 1.1195 | 1.1422 | 1.1827 | 1.0530 | 1.0813 | 1.0824 | 1.1300 |

## 3. Checks

| # | Check | Expected | What I got | Result |
|---|---|---|---|---|
| 1 | Chapters add up to the total | within 1% | D1, D2 exact. D3 within 0.33%. D4: 8 of 297 member-years above 1% | Pass for the EU-27 and large importers |
| 2 | EU-27 equals the sum of members | within 1% | 0.0% difference | Pass |
| 3 | EU-27 imports from Vietnam, 2025 | about 63,873 million euros (EU factsheet) | 64,464 (+0.93%) | Pass |
| 4 | HS 84+85 share of EU-27 imports, 2025 | 52.9% within 0.3 points | 52.44% | **Fail** (0.16 points past tolerance) |
| 5 | Vietnam to Netherlands, 2023 total | about 10.24 billion USD | 10.239 billion | Pass (replaced the 2025 check) |

## 4. Scripts I ran (Google Colab)

| Added to GitHub | Script | Inputs | Output |
|---|---|---|---|
| 2026-12-20 | `01_validate_raw.py` | D1 to D4 | Printed checks |
| 2026-12-21 | `02_electronics_shares.py` | D1 to D4 | 2 tables |
| 2026-12-21 | `03_mirror_gap.py` | D1 to D5 | 4 tables |
| 2026-12-22 | `04_v1_claims.py` | D1 to D4 | `v1_claims_check.csv` |
| 2026-12-23 | `05_charts.py` | D1 to D5 | 2 charts, `headline_numbers.csv` |

## 5. Problems I hit

| Problem | How I handled it |
|---|---|
| No Vietnam data after 2023 | Moved the analysis windows to end in 2023 (see the changes table in `definitions.md`) |
| Czechia has no 2015 data in D2 | Treated as missing, not zero. It affects the 2015 EU-27 total only |
| In 8 member-years the chapters sum to less than the total (CZ, FI, HU, LU) | These are not used for the Netherlands or EU-27 results |
| Check 4 failed | The HS 84+85 value matches the factsheet, but my total is 0.9% higher, probably from a later Eurostat revision. I did not change the tolerance |
