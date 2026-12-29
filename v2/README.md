# Beyond the Rotterdam Effect

**Can the Netherlands' import figures tell us what Vietnam sells there?**

Nguyen Dang Son · Grade 12, Edison Schools Ecopark, Vietnam · December 2026

**[Read the business memo](Vietnam_EU_Business_Memo_v2.pdf)**

## The short answer

- **On total trade, the Netherlands looks normal.** For every $100 Vietnam reports sending, the Dutch record $113 and the EU-27 records $114 (average 2019 to 2023).
- **By product, it does not.** Electronics: $154 (Dutch) against $121 (EU-27). Footwear: $77 against $108.
- A total that looks right can hide large gaps pointing in opposite directions.

![For every 100 dollars Vietnam reports, what the Netherlands and the EU-27 record, by product group](outputs/charts/chart1_per_100_dollars.png)

*Importers add shipping and insurance, so $100 often arrives as more than $100. That is why I compare the Netherlands with the EU-27 and not with $100.*

## Why I asked

Rotterdam is Europe's biggest port. Goods can be counted as Dutch imports and then travel on to Germany or elsewhere. My first project (v1) used Vietnam's figures only and never tested this.

## What I found

**1. The total hides the gap.**
The difference between the Dutch and EU-27 ratios changes sign from year to year (-7, 0, +8, -6, -2 points, 2019 to 2023). Under the rule I set, that counts as "mixed".

**2. Product groups tell a different story, in all five years.**
The Dutch side records more electronics than the EU pattern predicts (+21 to +46 points), and less footwear (-13 to -42), woven clothing (-30 to -40) and machinery (-22 to -32).
One possible reading: electronics pass through Rotterdam even when Vietnam books them elsewhere, while some shoes and clothes booked to the Netherlands clear customs in another country. My data cannot prove this.

**3. Did electronics grow after the EU-Vietnam trade agreement (EVFTA)? Unclear.**

![Electronics and machinery share of total trade, 2015 to 2025](outputs/charts/chart2_electronics_share.png)

| HS 84 + 85 share of total | 2015 to 2019 | 2021 to 2023 |
|---|---|---|
| Netherlands records | 52% | 63% |
| Vietnam reports to the Netherlands | 50% | 53% |
| EU-27 records | 50% | 47% |

My rule needs a rise of 5 points on both the Dutch and the Vietnamese side. Only the Dutch side shows one.

## What I got wrong in v1

v1 used figures I compiled from public sites, and its 2024 values were estimates. I re-tested its headline numbers.

| v1 said | v2 found | Verdict |
|---|---|---|
| Exports to the Netherlands grew 51% after EVFTA | 46% to 49% (to 2023) | Close, not reproduced |
| Electronics rose from 58% to 72% | 57% to 65% in Dutch records, 2019 to 2024 (HS 84+85) | It rose, about half as much as I claimed |
| Electronics were about 27% of exports to Italy | 22% (HS 85) or 28% (HS 84+85) in 2023 | Not reproduced |
| The Netherlands took 24.56% of EU imports | 25.7% in 2024 (EU figures) | Not reproduced |

Details: [corrections_v1.md](docs/corrections_v1.md)

## How I did it

```mermaid
flowchart LR
    A["UN Comtrade<br/>what Vietnam reports exporting"] --> C["01<br/>check raw files"]
    B["Eurostat<br/>what EU members record importing"] --> C
    E["European Central Bank<br/>exchange rates"] --> D
    C --> D["02 electronics share<br/>03 gap between the two sides<br/>04 re-test v1 claims"]
    D --> F["05<br/>charts"]
```

- I downloaded the files myself and logged them in [data_log.md](docs/data_log.md).
- The result tables regenerate from the raw files.
- I wrote down my cutoffs and later changes in [definitions.md](docs/definitions.md).

## Where this goes next

- **Follow the shoes.** Compare what Vietnam reports sending to Germany and Belgium with what those two record. If goods missing from Dutch records appear there, my reading gains support. The files are already in this repo.
- **Solve an open puzzle.** In 2015 to 2018 the Dutch side sat 23 to 33 points below the EU-27. By 2020 the difference was close to zero, and I don't know why.
- **At university** (business analytics, supply chain, international business): move to 6-digit product codes and ask how customs offices define "destination".
- **At Edison:** I want to turn this into a business class case: "a correct number can still mislead". Students would check a headline trade figure against the other country's records.
- **For exporters and students reading trade data:** check both sides, product by product, before treating "exports to the Netherlands" as Dutch demand.

## Limits

- I use 2-digit product codes. Products inside one group can behave differently.
- Vietnam's figures on UN Comtrade end in 2023.
- I have not confirmed how Vietnamese customs defines "destination country".
- A gap has several causes (shipping cost, timing, routing, Rotterdam), so my explanations are hypotheses.
- One data check missed its tolerance. I recorded it in the [data log](docs/data_log.md).

## Explore

| Folder | What you find |
|---|---|
| [docs](docs/) | Rules, corrections, data log, screenshots |
| [scripts](scripts/) | Five Python scripts, in order |
| [outputs](outputs/) | Charts and result tables |
| [data](data/) | Raw files as downloaded |

**Tools:** Python (pandas, matplotlib), Google Colab, GitHub.
**AI use:** I used an AI assistant (Claude) to plan the method and to draft code and text. I downloaded the data, ran the scripts and published the results.
