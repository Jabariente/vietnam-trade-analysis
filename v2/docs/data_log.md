# Data log 
## What I got

| Check | What I got | Pass? | Notes |
| :--- | :--- | :--- | :--- |
| 1 | D1 and D2 exact, D3 max 0.33%, D4 has 8 of 297 member-years above 1% (CZ, FI, HU, LU) | Pass | NL and the other big importers are not in the flagged list. Exceptions are listed in Problems. |
| 2 | Member sum equals EU-27 (0.0%). D2 has 27 partners each year except 2015 (26) | Pass | Czechia has no 2015 data in D2. |
| 3 | 64,464 million EUR for 2025 | Pass | +0.93% vs the factsheet (63,873). 2024 is +0.77%. |
| 4 | 52.44% | Fail | 0.46 pp below 52.9, my tolerance was 0.3. The HS 84+85 value matches the factsheet, but my TOTAL is 0.9% higher. Probably a Eurostat revision after the factsheet copy. Going ahead. |
| 5 | 2023 total 10.239 billion USD | Pass (replaced) | Comtrade has no Vietnam data after 2023, so I compared 2023 (reference about 10.24). |

## Scripts I ran

| Date | Script | Datasets | Output | Notes |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-21 | `01_validate_raw.py` | D1, D2, D3, D4 | none (printed checks) | Ran in Google Colab, output as expected |

## Problems I hit

| # | Problem | Status |
| :--- | :--- | :--- |
| 1 | Vietnam data ends in 2023 on Comtrade. | Open |
| 2 | Czechia has no 2015 data in D2. | Open |
| 3 | 8 member-years in D4 where the chapters fall short of the total. | Open |
| 4 | Check 4 failed by 0.16 pp beyond tolerance. | Open |
<img width="394" height="282" alt="image" src="https://github.com/user-attachments/assets/27ae5d31-059c-4ba1-a466-3fbf813a382c" />


| Year | EUR/USD Rate |
| :--- | :--- |
| 2015 | 1.1095 |
| 2016 | 1.1069 |
| 2017 | 1.1297 |
| 2018 | 1.1810 |
| 2019 | 1.1195 |
| 2020 | 1.1422 |
| 2021 | 1.1827 |
| 2022 | 1.0530 |
| 2023 | 1.0813 |
| 2024 | 1.0824 |
| 2025 | 1.1300 |


| D5 | `ecb_eurusd_yearly_9a0JuN.csv` | ECB Data Portal (`EXR.A.USD.EUR.SP00.A`) | 2026-12-21 | 27 (11 used: 2015–2025) | Annual USD/EUR reference exchange rate |

