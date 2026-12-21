"""
Mirror gap between what Vietnam says it exported and what the Netherlands and the EU-27 record importing.
Match ratio = recorded imports (USD) / Vietnam-reported exports (USD).
Netherlands signal = Dutch match ratio minus EU-27 match ratio, in percentage points.
Window for the verdict: 2019 to 2023 (Vietnam data end in 2023).
"""
import pandas as pd

DATA_DIR = "."
YEARS = list(range(2019, 2024))

d1 = pd.read_csv(f"{DATA_DIR}/vn_export_to_nl.csv", dtype={"cmdCode": str}, encoding="utf-8-sig")
d2 = pd.read_csv(f"{DATA_DIR}/vn_export_to_eu27.csv", dtype={"cmdCode": str}, encoding="utf-8-sig")
d3 = pd.read_csv(f"{DATA_DIR}/eu27_import_from_vn.csv", dtype={"product": str}, encoding="utf-8-sig")
d4 = pd.read_csv(f"{DATA_DIR}/member_states_import_from_vn.csv", dtype={"product": str}, encoding="utf-8-sig")
fx = pd.read_csv(f"{DATA_DIR}/ecb_eurusd_yearly.csv", encoding="utf-8-sig")

fx = pd.Series(fx.iloc[:, 2].values, index=fx.iloc[:, 1].astype(int)).loc[2015:2025]
fx.index.name = "year"
print("USD per EUR:", fx.round(4).to_dict())


def by_code_year(df, code_col, year_col, val_col):
    s = df.groupby([code_col, year_col])[val_col].sum()
    s.index.names = ["code", "year"]
    return s


d3["year"] = d3["TIME_PERIOD"].astype(int)
d4["year"] = d4["TIME_PERIOD"].astype(int)

X_NL = by_code_year(d1, "cmdCode", "refYear", "primaryValue")
X_EU = by_code_year(d2, "cmdCode", "refYear", "primaryValue")
M_NL_eur = by_code_year(d4[d4["reporter"] == "NL"], "product", "year", "OBS_VALUE")
M_EU_eur = by_code_year(d3, "product", "year", "OBS_VALUE")
M_NL = M_NL_eur.mul(fx, level="year")
M_EU = M_EU_eur.mul(fx, level="year")

all_ = pd.concat({"X_NL": X_NL, "X_EU": X_EU, "M_NL": M_NL, "M_EU": M_EU}, axis=1)
all_ = all_[all_.index.get_level_values("year") <= 2023]

# ---------- T1: totals ----------
t = all_.xs("TOTAL", level="code")
t1 = pd.DataFrame({
    "VN_to_NL_usd_bn": t["X_NL"] / 1e9,
    "NL_records_usd_bn": t["M_NL"] / 1e9,
    "VN_to_EU27_usd_bn": t["X_EU"] / 1e9,
    "EU27_records_usd_bn": t["M_EU"] / 1e9,
    "match_ratio_NL": t["M_NL"] / t["X_NL"],
    "match_ratio_EU27": t["M_EU"] / t["X_EU"],
})
t1["NL_signal_pp"] = (t1["match_ratio_NL"] - t1["match_ratio_EU27"]) * 100
print("\nT1 totals and match ratios")
print(t1.round(3).to_string())

s = t1.loc[YEARS, "NL_signal_pp"]
big = s[s.abs() >= 5]
if len(big) >= 4 and ((big > 0).all() or (big < 0).all()):
    verdict = "material Netherlands-specific signal"
elif (s.abs() < 5).sum() >= 4:
    verdict = "no material difference"
else:
    verdict = "mixed"
print(f"\nQ1 verdict (2019 to 2023, 5 pp rule, 4 of 5 years): {verdict}")

# ---------- T2: chapters ----------
desc = d2.drop_duplicates("cmdCode").set_index("cmdCode")["cmdDesc"]
w = all_[all_.index.get_level_values("year").isin(YEARS)]
chapters = w.drop(index="TOTAL", level="code")
tot_eu = w.xs("TOTAL", level="code")["X_EU"]
share_eu = chapters["X_EU"].div(tot_eu, level="year") * 100
ch = chapters.copy()
ch["share_of_VN_to_EU27_pct"] = share_eu
ch["R_NL"] = ch["M_NL"] / ch["X_NL"]
ch["R_EU"] = ch["M_EU"] / ch["X_EU"]
ch["signal_pp"] = (ch["R_NL"] - ch["R_EU"]) * 100
ch = ch.replace([float("inf"), float("-inf")], float("nan")).dropna(subset=["signal_pp"])
t2 = ch.groupby("code").agg(
    avg_share_of_VN_to_EU27_pct=("share_of_VN_to_EU27_pct", "mean"),
    years_with_data=("signal_pp", "count"),
    avg_signal_pp=("signal_pp", "mean"),
)
t2["avg_abs_signal_pp"] = ch["signal_pp"].abs().groupby("code").mean()
t2["description"] = t2.index.map(desc)
t2 = t2[t2["avg_share_of_VN_to_EU27_pct"] >= 1].sort_values("avg_abs_signal_pp", ascending=False)
print("\nT2 chapters that are at least 1% of Vietnam's exports to the EU-27, ranked by average size of the signal")
print(t2.round(2).to_string())

# ---------- T3: share of EU-27 imports (gateway) ----------
def share_series(num, den, codes):
    n = num.loc[codes].groupby("year").sum() if isinstance(codes, list) else num.xs(codes, level="code")
    d = den.loc[codes].groupby("year").sum() if isinstance(codes, list) else den.xs(codes, level="code")
    return n / d * 100

rows = {}
for label, codes in [("TOTAL", "TOTAL"), ("HS85", ["85"]), ("HS84+85", ["84", "85"])]:
    rows[f"NL_share_EU_side_{label}_pct"] = share_series(M_NL_eur, M_EU_eur, codes)
    if label != "HS84+85":
        rows[f"NL_share_VN_side_{label}_pct"] = share_series(X_NL, X_EU, codes)
t3 = pd.DataFrame(rows)
t3["difference_TOTAL_pp"] = t3["NL_share_EU_side_TOTAL_pct"] - t3["NL_share_VN_side_TOTAL_pct"]
print("\nT3 Netherlands share of imports from Vietnam: EU side (Eurostat) vs Vietnam side (Comtrade)")
print(t3.round(1).to_string())

# ---------- T4: member states ----------
tot4 = d4[d4["product"] == "TOTAL"].pivot_table(index="year", columns="reporter", values="OBS_VALUE", aggfunc="sum")
eu_tot = d3[d3["product"] == "TOTAL"].set_index("year")["OBS_VALUE"]
five = ["NL", "DE", "BE", "FR", "IT"]
t4 = tot4[five].div(eu_tot, axis=0) * 100
t4["other_22"] = 100 - t4.sum(axis=1)
print("\nT4 share of EU-27 imports from Vietnam by member state (%)")
print(t4.round(1).to_string())

t1.round(4).to_csv("mirror_total_by_year.csv")
t2.round(3).to_csv("chapter_signal_ranking.csv")
t3.round(3).to_csv("netherlands_share_eu_vs_vn_side.csv")
t4.round(3).to_csv("member_state_share_of_eu_imports.csv")
