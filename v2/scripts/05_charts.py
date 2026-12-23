"""
Draws the two charts used in the README and saves the numbers behind the first one.
Run it in the same folder as the five raw CSV files.
"""
import matplotlib.pyplot as plt
import pandas as pd

DATA_DIR = "."
YEARS = list(range(2019, 2024))

d1 = pd.read_csv(f"{DATA_DIR}/vn_export_to_nl.csv", dtype={"cmdCode": str}, encoding="utf-8-sig")
d2 = pd.read_csv(f"{DATA_DIR}/vn_export_to_eu27.csv", dtype={"cmdCode": str}, encoding="utf-8-sig")
d3 = pd.read_csv(f"{DATA_DIR}/eu27_import_from_vn.csv", dtype={"product": str}, encoding="utf-8-sig")
d4 = pd.read_csv(f"{DATA_DIR}/member_states_import_from_vn.csv", dtype={"product": str}, encoding="utf-8-sig")
fx = pd.read_csv(f"{DATA_DIR}/ecb_eurusd_yearly.csv", encoding="utf-8-sig")
fx = pd.Series(fx.iloc[:, 2].values, index=fx.iloc[:, 1].astype(int))
d3["year"] = d3["TIME_PERIOD"].astype(int)
d4["year"] = d4["TIME_PERIOD"].astype(int)
d4_nl = d4[d4["reporter"] == "NL"]


def yearly(df, code_col, val_col, year_col, codes):
    return df[df[code_col].isin(codes)].groupby(year_col)[val_col].sum()


# ---------- chart 1: what importers record for every $100 Vietnam reports ----------
groups = [("All goods", "TOTAL"), ("Electronics (HS 85)", "85"), ("Footwear (HS 64)", "64"),
          ("Machinery (HS 84)", "84"), ("Clothing, woven (HS 62)", "62"),
          ("Clothing, knitted (HS 61)", "61"), ("Coffee, tea, spices (HS 09)", "09")]
rows = []
for name, code in groups:
    x_nl = yearly(d1, "cmdCode", "primaryValue", "refYear", [code]).loc[YEARS]
    x_eu = yearly(d2, "cmdCode", "primaryValue", "refYear", [code]).loc[YEARS]
    m_nl = (yearly(d4_nl, "product", "OBS_VALUE", "year", [code]) * fx).loc[YEARS]
    m_eu = (yearly(d3, "product", "OBS_VALUE", "year", [code]) * fx).loc[YEARS]
    rows.append([name, (m_nl / x_nl).mean() * 100, (m_eu / x_eu).mean() * 100])
h = pd.DataFrame(rows, columns=["group", "netherlands_records_per_100", "eu27_records_per_100"])
h.round(1).to_csv("headline_numbers.csv", index=False)
print(h.round(1).to_string(index=False))

fig, ax = plt.subplots(figsize=(9, 5.2), facecolor="white")
y = range(len(h))
ax.barh([i - 0.2 for i in y], h["netherlands_records_per_100"], height=0.4, color="#E8722A", label="Netherlands records")
ax.barh([i + 0.2 for i in y], h["eu27_records_per_100"], height=0.4, color="#9AA5B1", label="EU-27 records")
for i, r in h.iterrows():
    ax.text(r["netherlands_records_per_100"] + 2, i - 0.2, f"${r['netherlands_records_per_100']:.0f}", va="center", fontsize=9)
    ax.text(r["eu27_records_per_100"] + 2, i + 0.2, f"${r['eu27_records_per_100']:.0f}", va="center", fontsize=9, color="#52606D")
ax.set_yticks(list(y), h["group"])
ax.invert_yaxis()
ax.axvline(100, color="#1F2933", linewidth=1, linestyle="--")
ax.set_xlim(0, 180)
ax.set_xlabel("Dollars recorded as imports for every 100 dollars Vietnam reports exporting (average 2019 to 2023)")
ax.set_title("The total looks normal. The product groups do not.", loc="left", fontsize=13, fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="lower right")
fig.tight_layout()
fig.savefig("chart1_per_100_dollars.png", dpi=160)

# ---------- chart 2: machinery and electronics share over time ----------
def share(df, code_col, val_col, year_col):
    return yearly(df, code_col, val_col, year_col, ["84", "85"]) / yearly(df, code_col, val_col, year_col, ["TOTAL"]) * 100


series = [("Netherlands records", share(d4_nl, "product", "OBS_VALUE", "year"), "#E8722A", "-"),
          ("Vietnam reports to Netherlands", share(d1, "cmdCode", "primaryValue", "refYear"), "#1F6FB2", "-"),
          ("EU-27 records", share(d3, "product", "OBS_VALUE", "year"), "#9AA5B1", "-")]
fig, ax = plt.subplots(figsize=(9, 4.6), facecolor="white")
for name, s, colour, style in series:
    ax.plot(s.index, s.values, label=name, color=colour, linewidth=2.4, linestyle=style, marker="o", markersize=4)
    ax.text(s.index[-1] + 0.15, s.values[-1], f"{s.values[-1]:.0f}%", va="center", color=colour, fontsize=9)
ax.axvline(2020.6, color="#1F2933", linewidth=1, linestyle="--")
ax.text(2020.7, 73, "EVFTA starts (Aug 2020)", fontsize=9)
ax.set_ylim(30, 76)
ax.set_xlim(2014.7, 2025.9)
ax.set_xticks(range(2015, 2026))
ax.set_ylabel("% of total (HS 84 + 85)")
ax.set_title("Electronics and machinery share rose most in the Dutch records", loc="left", fontsize=13, fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig("chart2_electronics_share.png", dpi=160)
