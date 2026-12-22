"""
Tests each v1 claim against the v2 data.
A claim counts as reproduced if one of my pre-stated definitions gives the number
(within 2 points for growth, within 1 point for shares).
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
rows = []


def add(claim, series, period, definition, value, v1_value, tolerance):
    ok = abs(value - v1_value) <= tolerance
    rows.append([claim, series, period, definition, round(value, 1), v1_value, "yes" if ok else "no"])


def yearly(df, code_col, val_col, year_col, codes):
    return df[df[code_col].isin(codes)].groupby(year_col)[val_col].sum()


def share(df, code_col, val_col, year_col, codes):
    return yearly(df, code_col, val_col, year_col, codes) / yearly(df, code_col, val_col, year_col, ["TOTAL"]) * 100


# ---- Claim 1: exports to the Netherlands grew 51% since the trade agreement ----
nl = yearly(d1, "cmdCode", "primaryValue", "refYear", ["TOTAL"])
add("Growth 51%", "Vietnam to NL", "2019 to 2023", "total, USD", (nl[2023] / nl[2019] - 1) * 100, 51, 2)
add("Growth 51%", "Vietnam to NL", "2020 to 2023", "total, USD", (nl[2023] / nl[2020] - 1) * 100, 51, 2)
add("Growth 51%", "Vietnam to NL", "avg 2021-23 vs avg 2015-19", "total, USD",
    (nl.loc[2021:2023].mean() / nl.loc[2015:2019].mean() - 1) * 100, 51, 2)
add("Growth 51%", "Vietnam to NL", "2019 to 2022 (not pre-stated)", "total, USD", (nl[2022] / nl[2019] - 1) * 100, 51, 2)

# ---- Claim 2: electronics 58% (2019) to 72% (2024) of exports to the Netherlands ----
d4_nl = d4[d4["reporter"] == "NL"]
for label, codes in [("E1 HS 85", E1), ("E2 HS 84+85", E2)]:
    a = share(d1, "cmdCode", "primaryValue", "refYear", codes)
    b = share(d4_nl, "product", "OBS_VALUE", "year", codes)
    add("Electronics 58% in 2019", "Vietnam to NL", "2019", label, a[2019], 58, 1)
    add("Electronics 58% in 2019", "NL records", "2019", label, b[2019], 58, 1)
    add("Electronics 72% in 2024", "Vietnam to NL", "2023 (2024 not available)", label, a[2023], 72, 1)
    add("Electronics 72% in 2024", "NL records", "2024", label, b[2024], 72, 1)

# ---- Claim 3: electronics about 27% of exports to Italy ----
it = d2[d2["partnerDesc"] == "Italy"]
for label, codes in [("E1 HS 85", E1), ("E2 HS 84+85", E2)]:
    s = share(it, "cmdCode", "primaryValue", "refYear", codes)
    add("Italy about 27%", "Vietnam to Italy", "2023", label, s[2023], 27, 1)
    add("Italy about 27%", "Vietnam to Italy", "2015", label, s[2015], 27, 1)

# ---- Claim 4: the Netherlands was 24.56% of EU imports (2024) ----
nl_eu = yearly(d4_nl, "product", "OBS_VALUE", "year", ["TOTAL"]) / yearly(d3, "product", "OBS_VALUE", "year", ["TOTAL"]) * 100
nl_vn = nl / yearly(d2, "cmdCode", "primaryValue", "refYear", ["TOTAL"]) * 100
add("NL 24.56% of EU imports", "EU side (Eurostat)", "2024", "total", nl_eu[2024], 24.56, 1)
add("NL 24.56% of EU imports", "EU side (Eurostat)", "2023", "total", nl_eu[2023], 24.56, 1)
add("NL 24.56% of EU imports", "Vietnam side (Comtrade)", "2023 (2024 not available)", "total", nl_vn[2023], 24.56, 1)

out = pd.DataFrame(rows, columns=["v1_claim", "series", "period", "definition", "v2_value", "v1_value", "within_tolerance"])
print(out.to_string(index=False))
out.to_csv("v1_claims_check.csv", index=False)
