"""
01_validate_raw.py

Checks my four raw files before I analyse anything.
It only reads the files. It never changes them.

How to run: put the four CSV files in one folder, set DATA_DIR below, run the script.
"""
import pandas as pd

DATA_DIR = "."   # folder that holds the four CSV files ("." = same folder as this script)

# ---------- load ----------
d1 = pd.read_csv(f"{DATA_DIR}/vn_export_to_nl.csv", dtype={"cmdCode": str}, encoding="utf-8-sig")
d2 = pd.read_csv(f"{DATA_DIR}/vn_export_to_eu27.csv", dtype={"cmdCode": str}, encoding="utf-8-sig")
d3 = pd.read_csv(f"{DATA_DIR}/eu27_import_from_vn.csv", dtype={"product": str}, encoding="utf-8-sig")
d4 = pd.read_csv(f"{DATA_DIR}/member_states_import_from_vn.csv", dtype={"product": str}, encoding="utf-8-sig")

# Comtrade files: value column is primaryValue, year column is refYear
# Eurostat files: value column is OBS_VALUE, year column is TIME_PERIOD
d3["year"] = d3["TIME_PERIOD"].astype(int)
d4["year"] = d4["TIME_PERIOD"].astype(int)


def chapters_vs_total(df, code_col, val_col, year_col, group_cols):
    """Sum of the chapters divided by the TOTAL row, minus 1, in percent."""
    keys = group_cols + [year_col]
    total = df[df[code_col] == "TOTAL"].groupby(keys)[val_col].sum()
    chap = df[df[code_col] != "TOTAL"].groupby(keys)[val_col].sum()
    out = pd.concat([total.rename("total"), chap.rename("chapters")], axis=1).dropna()
    out["diff_pct"] = (out["chapters"] / out["total"] - 1) * 100
    return out


print("=== 1. Basic shape ===")
for name, df, yc in [("D1", d1, "refYear"), ("D2", d2, "refYear"), ("D3", d3, "year"), ("D4", d4, "year")]:
    print(f"{name}: {len(df):,} rows, years {df[yc].min()} to {df[yc].max()}")

print("\n=== 2. Duplicates (should all be 0) ===")
print("D1:", d1.duplicated(["refYear", "cmdCode"]).sum())
print("D2:", d2.duplicated(["partnerCode", "refYear", "cmdCode"]).sum())
print("D3:", d3.duplicated(["product", "year"]).sum())
print("D4:", d4.duplicated(["reporter", "product", "year"]).sum())

print("\n=== 3. Check 1: chapters add up to the total ===")
c1 = chapters_vs_total(d1, "cmdCode", "primaryValue", "refYear", [])
c2 = chapters_vs_total(d2, "cmdCode", "primaryValue", "refYear", ["partnerDesc"])
c3 = chapters_vs_total(d3, "product", "OBS_VALUE", "year", [])
c4 = chapters_vs_total(d4, "product", "OBS_VALUE", "year", ["reporter"])
for name, c in [("D1", c1), ("D2", c2), ("D3", c3), ("D4", c4)]:
    worst = c["diff_pct"].abs().max()
    n_bad = (c["diff_pct"].abs() > 1).sum()
    print(f"{name}: biggest difference {worst:.3f}%, groups above 1%: {n_bad} of {len(c)}")
print("D4 groups above 1%:")
print(c4[c4["diff_pct"].abs() > 1].round(2).to_string())

print("\n=== 4. Check 2: EU-27 total equals the sum of the 27 members (D3 vs D4) ===")
members = d4.groupby(["product", "year"])["OBS_VALUE"].sum()
eu27 = d3.set_index(["product", "year"])["OBS_VALUE"]
both = pd.concat([members.rename("members"), eu27.rename("eu27")], axis=1).dropna()
print("biggest difference:", round(((both["members"] / both["eu27"] - 1) * 100).abs().max(), 4), "%")
print("D2 partners per year (TOTAL rows):",
      d2[d2["cmdCode"] == "TOTAL"].groupby("refYear")["partnerDesc"].nunique().to_dict())

print("\n=== 5. Check 3 and 4: EU-27 against the EU factsheet ===")
tot = d3[d3["product"] == "TOTAL"].set_index("year")["OBS_VALUE"]
print("EU-27 imports from Vietnam, 2024 (million EUR):", round(tot[2024] / 1e6), "(factsheet about 55,048)")
print("EU-27 imports from Vietnam, 2025 (million EUR):", round(tot[2025] / 1e6), "(factsheet about 63,873)")
s1625 = d3[(d3["product"].isin(["84", "85"])) & (d3["year"] == 2025)]["OBS_VALUE"].sum() / tot[2025] * 100
print("HS 84 + 85 share of EU-27 imports, 2025 (%):", round(s1625, 2), "(factsheet about 52.9)")

print("\n=== 6. Check 5: Vietnam-side exports to the Netherlands ===")
nl_tot = d1[d1["cmdCode"] == "TOTAL"].set_index("refYear")["primaryValue"]
print("years available:", sorted(nl_tot.index.tolist()))
print("2023 total (billion USD):", round(nl_tot[2023] / 1e9, 3), "(reference about 10.24)")
