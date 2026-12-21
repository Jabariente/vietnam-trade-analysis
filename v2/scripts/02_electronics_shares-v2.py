"""
02_electronics_shares.py

Question 3: did electronics become a bigger part of the trade after the trade agreement?
I compare four series, with two definitions of electronics:
  E1 = HS 85        E2 = HS 84 + 85

  A  Vietnam says it exported to the Netherlands     (D1, Comtrade)
  B  The Netherlands records importing from Vietnam  (D4, Eurostat, reporter NL)
  C  Vietnam says it exported to the EU-27           (D2, Comtrade, 27 partners added up)
  D  The EU-27 records importing from Vietnam        (D3, Eurostat)

Colab: upload the four CSVs and this file to /content, then run
  import runpy; runpy.run_path("02_electronics_shares.py")
"""
import pandas as pd

DATA_DIR = "."

d1 = pd.read_csv(f"{DATA_DIR}/vn_export_to_nl.csv", dtype={"cmdCode": str}, encoding="utf-8-sig")
d2 = pd.read_csv(f"{DATA_DIR}/vn_export_to_eu27.csv", dtype={"cmdCode": str}, encoding="utf-8-sig")
d3 = pd.read_csv(f"{DATA_DIR}/eu27_import_from_vn.csv", dtype={"product": str}, encoding="utf-8-sig")
d4 = pd.read_csv(f"{DATA_DIR}/member_states_import_from_vn.csv", dtype={"product": str}, encoding="utf-8-sig")
d3["year"] = d3["TIME_PERIOD"].astype(int)
d4["year"] = d4["TIME_PERIOD"].astype(int)

E1 = ["85"]
E2 = ["84", "85"]


def electronics_share(df, code_col, val_col, year_col, codes):
    """Electronics as a percent of the TOTAL line, one number per year."""
    total = df[df[code_col] == "TOTAL"].groupby(year_col)[val_col].sum()
    part = df[df[code_col].isin(codes)].groupby(year_col)[val_col].sum()
    return part / total * 100


# ---- Series A is done for me. I read it line by line before I touch the rest. ----
A_E1 = electronics_share(d1, "cmdCode", "primaryValue", "refYear", E1)
A_E2 = electronics_share(d1, "cmdCode", "primaryValue", "refYear", E2)

# ---- TODO 1: series B (Netherlands, Eurostat) ----
# Filter D4 to keep only rows where reporter is "NL".
d4_nl = d4[d4["reporter"] == "NL"]
B_E1 = electronics_share(d4_nl, "product", "OBS_VALUE", "year", E1)
B_E2 = electronics_share(d4_nl, "product", "OBS_VALUE", "year", E2)

# ---- TODO 2: series C (Vietnam to the EU-27) ----
# electronics_share() already uses .groupby(year_col).sum(), which automatically sums across all 27 partner blocks per year.
C_E1 = electronics_share(d2, "cmdCode", "primaryValue", "refYear", E1)
C_E2 = electronics_share(d2, "cmdCode", "primaryValue", "refYear", E2)

# ---- TODO 3: series D (EU-27, Eurostat) ----
D_E1 = electronics_share(d3, "product", "OBS_VALUE", "year", E1)
D_E2 = electronics_share(d3, "product", "OBS_VALUE", "year", E2)

# ---- TODO 4: put the eight series in one table, years as rows ----
table = pd.DataFrame({
    "A_E1": A_E1,
    "A_E2": A_E2,
    "B_E1": B_E1,
    "B_E2": B_E2,
    "C_E1": C_E1,
    "C_E2": C_E2,
    "D_E1": D_E1,
    "D_E2": D_E2,
})
table.index.name = "year"

# ---- TODO 5: before and after ----
before = table.loc[2015:2019].mean()
after = table.loc[2021:2023].mean()
change_pp = after - before

before_after = pd.DataFrame({
    "2015-2019_avg": before,
    "2021-2023_avg": after,
    "change_pp": change_pp,
}).T

for name, obj in [("table", table), ("before_after", before_after)]:
    if obj is None:
        raise SystemExit(f"Finish the TODOs first: {name} is still empty.")
print(table.round(1).to_string())
print()
print(before_after.round(1).to_string())

table.to_csv(f"{DATA_DIR}/electronics_share_by_year.csv")
before_after.to_csv(f"{DATA_DIR}/electronics_before_after.csv")
