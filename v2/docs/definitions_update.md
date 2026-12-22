# Definitions and rules (v2)

- I wrote the rules in this file before I looked at any v2 data, so I could not bend them to fit the results.
- Anything I changed afterwards is listed in the last table, with the date and the reason.

## In one minute

- Every trade flow is counted twice: Vietnam counts an export, the importing side counts an import. The two counts rarely match.
- Rotterdam is Europe's biggest port of entry, so Dutch numbers may include goods that only pass through.
- My plan: compare the Dutch gap with the gap for the whole EU-27. If the Netherlands behaves differently from the EU as a whole, that difference is my estimate of the Rotterdam Effect.

## Key terms

| Term | Meaning |
|---|---|
| Mirror data | The same trade flow, counted by both countries |
| FOB vs CIF | Exports are usually valued FOB (price at the exporter's border). Imports are usually valued CIF (price plus shipping and insurance). So imports come out higher even when nobody makes a mistake |
| Origin vs destination | The EU records imports by country of origin (where the goods were made). Vietnam records exports by destination. I still have to confirm how Vietnamese customs defines "destination" |
| Rotterdam Effect | Goods arrive at a Dutch port, get recorded as Dutch imports, and travel on to other EU countries. The opposite can happen too: Vietnam books goods to the Netherlands, but customs clearance happens in Germany. My measure shows the net of both |
| HS chapter | The 2-digit product code. Chapter 84 is machinery and computers. Chapter 85 is electrical equipment, including phones and chips |
| EVFTA | The EU-Vietnam trade agreement, in force since 1 August 2020. I leave 2020 out of the before/after test because it was a partial year and a COVID year |

## What I look at

| Item | My choice |
|---|---|
| Sources | UN Comtrade (what Vietnam reports exporting), Eurostat Comext (what the EU and its members record importing), ECB (yearly average EUR/USD rate) |
| Years | I downloaded 2015 to 2025. The gap analysis uses **2019 to 2023**. The before/after test compares **2015 to 2019** with **2021 to 2023** (Vietnam's data end in 2023, see the changes table) |
| EU-27 | The 27 current members, kept fixed for every year (the UK is out of all years): Austria, Belgium, Bulgaria, Croatia, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Lithuania, Luxembourg, Malta, Netherlands, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden |
| Italy | I also check it because my v1 notes mention it |
| Money | USD. Eurostat gives euros, so I convert with the ECB yearly average rate, and I log the rates |
| Japan | I will not quote my v1 Japan numbers until I recheck them |

## Formulas

| Name | Formula | How I read it |
|---|---|---|
| Match ratio | What the EU side records ÷ what Vietnam reports | Calculated for the Netherlands and for the EU-27. A ratio above 1 is normal because of CIF vs FOB |
| Netherlands signal | Dutch match ratio minus EU-27 match ratio, in percentage points | Below zero: the Dutch side records less than expected (goods may be booked to the Netherlands but cleared elsewhere). Above zero: it records more (goods may be cleared in the Netherlands but booked elsewhere). The sign gives me a hypothesis, not proof |
| Netherlands share of EU imports | Dutch imports from Vietnam ÷ EU-27 imports from Vietnam (Eurostat for both) | I compare it with the Vietnam-side share: Vietnam's exports to the Netherlands ÷ Vietnam's exports to the EU-27 |
| Electronics share | Electronics ÷ total of the same series | **E1** = HS 85 only. **E2** = HS 84 + 85. I always say which one I mean |
| Growth | Change in total, nominal USD | Three versions: 2019 to 2023, 2020 to 2023, and the average of 2021 to 2023 against the average of 2015 to 2019 |

## What counts as a big gap

These cutoffs are my own judgement, not official numbers. I picked them now so I cannot pick them later to fit the results.

| Question | Rule |
|---|---|
| 1. Is the Netherlands different from the EU-27? | **Different:** the signal is 5 points or more in at least 4 of the 5 years, with the same sign each time. **No material difference:** under 5 points in at least 4 of the 5 years. **Mixed:** anything else |
| 2. Which chapters show the biggest gap? | I rank chapters by the average size of the signal (2019 to 2023). I only include chapters that average at least 1% of Vietnam's exports to the EU-27, so small numbers do not create fake gaps |
| 3. Did electronics grow after the agreement? | I compare the electronics share before (2015 to 2019 average) and after (2021 to 2023 average). **Rising:** up 5 points or more in both the Vietnam-side and the Netherlands-recorded series. **Flat:** up less than 2 points in both. **Unclear:** anything in between, and I show both. I run the same test for the EU-27 and say whether the Netherlands differs by 3 points or more |

## v1 claims I re-test

A claim counts as reproduced only if one of my definitions gives the number (within 2 points for growth, within 1 point for shares) and I name that definition. The results are in `corrections_v1.md`.

| v1 claim | How I test it |
|---|---|
| Exports to the Netherlands grew 51% since the trade agreement | The three growth versions above |
| Electronics were 58% of exports to the Netherlands in 2019 | E1 and E2, 2019, Vietnam side and Netherlands-recorded |
| Electronics were 72% in 2024 | E1 and E2, 2024 on the Netherlands-recorded series, 2023 on the Vietnam side |
| Electronics were about 27% of exports to Italy | E1 and E2, 2023 and 2015, Vietnam side |
| The Netherlands was 24.56% of EU imports | Both shares from the formulas above |

## Checks before I trust the data

- The chapters add up to the total in every file (within 1%).
- The EU-27 total matches the sum of the member states (within 1%), and all 27 countries show up in the Vietnam-side file.
- My 2025 EU-27 total matches the EU factsheet (about 63.9 billion euros, within 1%).
- Chapters 84 + 85 as a share of EU-27 imports in 2025 match the factsheet (about 52.9%, within 0.3 points).
- My 2023 Vietnam-to-Netherlands total is close to the reference (about 10.24 billion USD, within 3%).

If a check fails, I look for the reason and write it in `data_log.md`. I do not change the tolerance.

## Changes after I wrote this

| Date | What I changed | Originally | Why |
|---|---|---|---|
| 21 Dec 2026 | Gap analysis years | 2019 to 2025 | Comtrade has no Vietnam data for 2024 and 2025. Now 2019 to 2023 |
| 21 Dec 2026 | Before/after window | 2021 to 2025 | Same reason. Now 2021 to 2023 |
| 21 Dec 2026 | Rule for question 1 | 5 of 7 years | Only 5 years are left. Now 4 of 5 years |
| 21 Dec 2026 | Growth versions | 2019 to 2024, 2020 to 2024, 2019 to 2025 | Same reason. Now they end in 2023 |
| 21 Dec 2026 | Check on the Vietnam-to-Netherlands total | 2025, about 13.5 billion USD | No Vietnam 2025 data. Now 2023, about 10.24 billion USD |
| 21 Dec 2026 | The 72% claim | Tested for 2024 on the Vietnam side | Tested on the Netherlands-recorded series for 2024, and on the Vietnam side for 2023 |
| 21 Dec 2026 | The Italy claim | Tested for 2024 and 2015 | Now 2023 and 2015 |
