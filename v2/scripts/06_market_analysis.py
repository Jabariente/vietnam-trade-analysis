"""
Business view for the memo: which EU countries record Vietnam's goods, how fast each product group grew and how steady it was.
Run in the folder that holds eu27_import_from_vn.csv and member_states_import_from_vn.csv.
"""
import matplotlib.pyplot as plt
import pandas as pd

DATA_DIR = "."
d3 = pd.read_csv(f"{DATA_DIR}/eu27_import_from_vn.csv", dtype={"product": str}, encoding="utf-8-sig")
d4 = pd.read_csv(f"{DATA_DIR}/member_states_import_from_vn.csv", dtype={"product": str}, encoding="utf-8-sig")
for d in (d3, d4):
    d["year"] = d["TIME_PERIOD"].astype(int)

groups = {"Electronics": ["85"], "Machinery": ["84"], "Footwear": ["64"], "Clothing": ["61", "62"],
          "Coffee, tea, spices": ["09"], "Furniture": ["94"], "Fish and seafood": ["03"]}
names = {"NL": "Netherlands", "DE": "Germany", "BE": "Belgium", "IT": "Italy", "FR": "France", "ES": "Spain",
         "AT": "Austria", "IE": "Ireland", "CZ": "Czechia", "SK": "Slovakia", "PL": "Poland"}

rows, shares = [], {}
for group, codes in groups.items():
    s = d3[d3["product"].isin(codes)].groupby("year")["OBS_VALUE"].sum()
    change = s.pct_change().loc[2020:2025] * 100
    by_country = d4[d4["product"].isin(codes) & (d4["year"] == 2025)].groupby("reporter")["OBS_VALUE"].sum()
    top = by_country.sort_values(ascending=False) / s[2025] * 100
    rows.append({"group": group, "value_2025_eur_bn": s[2025] / 1e9,
                 "growth_per_year_pct": ((s[2025] / s[2019]) ** (1 / 6) - 1) * 100,
                 "worst_year_pct": change.min(), "worst_year": int(change.idxmin()),
                 "swing_pct": change.std(),
                 "top_three": ", ".join(f"{names.get(c, c)} {v:.0f}%" for c, v in top.head(3).items())})
    shares[group] = top

table = pd.DataFrame(rows)
table.round(1).to_csv("market_table.csv", index=False)
print(table.round(1).to_string(index=False))

# chart: where each product group is recorded, 2025
countries = [("NL", "#E8722A"), ("DE", "#1F6FB2"), ("BE", "#F2B134"), ("IT", "#3A9D6E"), ("FR", "#7B5EA7"), ("ES", "#C0504D")]
chart_groups = ["Electronics", "Machinery", "Footwear", "Clothing", "Coffee, tea, spices", "Furniture"]
fig, ax = plt.subplots(figsize=(9, 4.3), facecolor="white")
left = [0.0] * len(chart_groups)
for code, colour in countries + [("Other", "#D3D8DE")]:
    if code == "Other":
        values = [100 - l for l in left]
    else:
        values = [shares[g].get(code, 0) for g in chart_groups]
    ax.barh(chart_groups, values, left=left, color=colour, label=names.get(code, "Other EU"), height=0.65)
    for i, v in enumerate(values):
        if v >= 9 and code != "Other":
            ax.text(left[i] + v / 2, i, f"{v:.0f}%", ha="center", va="center", color="white", fontsize=9, fontweight="bold")
    left = [l + v for l, v in zip(left, values)]
ax.invert_yaxis()
ax.set_xlim(0, 100)
ax.set_xlabel("Share of EU-27 recorded imports from Vietnam, 2025 (%)")
ax.spines[["top", "right", "left"]].set_visible(False)
ax.tick_params(left=False)
ax.legend(ncol=7, frameon=False, fontsize=8.5, loc="upper center", bbox_to_anchor=(0.45, 1.12), handlelength=1.2, columnspacing=1.0)
fig.tight_layout()
fig.savefig("chart3_markets.png", dpi=170)
