# Scripts

Each script answers one question. Run them in number order.

```mermaid
flowchart LR
    R["data/raw<br/>5 files"] --> S1["01 check"]
    S1 --> S2["02 electronics"]
    S1 --> S3["03 gap"]
    S1 --> S4["04 v1 claims"]
    R --> S5["05 charts"]
    S2 --> T["outputs/table"]
    S3 --> T
    S4 --> T
    S5 --> C["outputs/charts"]
```

| Script | Question | Output |
|---|---|---|
| [01_validate_raw.py](01_validate_raw.py) | Are the raw files complete and consistent? | Printed checks |
| [02_electronics_shares.py](02_electronics_shares.py) | Did electronics grow after EVFTA? | `electronics_share_by_year.csv`, `electronics_before_after.csv` |
| [03_mirror_gap.py](03_mirror_gap.py) | How far apart are the two sides' records? | `mirror_total_by_year.csv`, `chapter_signal_ranking.csv`, `netherlands_share_eu_vs_vn_side.csv`, `member_state_share_of_eu_imports.csv` |
| [04_v1_claims.py](04_v1_claims.py) | Do my v1 numbers reproduce? | `v1_claims_check.csv` |
| [05_charts.py](05_charts.py) | What do the results look like? | Two charts, `headline_numbers.csv` |

## Run them

1. Open Google Colab and upload the five files from `data/raw/` and one script.
2. Run `import runpy; _ = runpy.run_path("01_validate_raw.py")`, changing the file name for each script.
