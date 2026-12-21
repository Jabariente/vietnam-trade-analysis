# Data Definitions


Definitions

The idea in one minute
Every trade flow gets counted twice. Vietnam counts an export. The importing side counts an import.
The two counts rarely match.
Rotterdam is Europe's biggest port of entry, so Dutch numbers may include goods that only pass through.
My plan: compare the Dutch gap with the gap for the whole EU-27. If the Netherlands behaves differently from the EU as a whole, that difference is my estimate of the Rotterdam Effect.
Key terms
Mirror data: the same trade flow, counted by both countries.
FOB vs CIF: exports are usually valued FOB (price at the exporter's border). Imports are usually valued CIF (price plus shipping and insurance). So imports come out higher even when nobody makes a mistake.
Origin vs destination: the EU records imports by country of origin (where the goods were made). Vietnam records exports by destination. How Vietnamese customs defines "destination" is something I still have to confirm.
Rotterdam Effect: goods arrive at a Dutch port, get recorded as Dutch imports, and then travel on to other EU countries. The opposite can happen too: Vietnam books goods to the Netherlands, but customs clearance happens in Germany. My measure shows the net of both.
HS chapter: the 2-digit product code. Chapter 84 is machinery and computers. Chapter 85 is electrical equipment, including phones and chips.
EVFTA: the EU-Vietnam trade agreement, in force since 1 August 2020. I leave 2020 out of the before/after test. It was a partial year, and it was COVID.
What I look at
Years: I download 2015 to 2025. The gap analysis uses 2019 to 2025. The before/after test compares 2015 to 2019 with 2021 to 2025.
EU-27: the 27 current members, kept fixed for every year (the UK is out of all years): Austria, Belgium, Bulgaria, Croatia, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Lithuania, Luxembourg, Malta, Netherlands, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden.
Italy: I also check it because my v1 notes mention it.
Money: USD. Eurostat gives euros, so I convert with the ECB yearly average rate and I log the rates.
Japan: I won't quote my v1 Japan numbers until I recheck them.
Formulas
Match ratio = what the EU side records ÷ what Vietnam reports.
I calculate it for the Netherlands and for the EU-27.
A ratio above 1 is normal because of CIF vs FOB.
Netherlands signal = Dutch match ratio minus EU-27 match ratio, in percentage points.
Below zero: the Dutch side records less than expected. Goods may be booked to the Netherlands but cleared elsewhere.
Above zero: the Dutch side records more than expected. Goods may be cleared in the Netherlands but booked elsewhere.
The sign gives me a hypothesis. It does not prove one.
Netherlands share of EU imports = Dutch imports from Vietnam ÷ EU-27 imports from Vietnam (Eurostat for both). I compare it with the Vietnam-side share (Vietnam's exports to the Netherlands ÷ Vietnam's exports to the EU-27).
Electronics share = electronics exports ÷ total exports of the same series.
Growth: nominal USD. I report three versions (2019 to 2024, 2020 to 2024, 2019 to 2025), and I say which one, if any, gives the 51% from v1.
Electronics: two definitions
E1: HS 85 only (my v1 definition)
E2: HS 84 + 85 (the grouping Eurostat uses)


What counts as a big gap

These cutoffs are my own judgement, not official numbers. I picked them now so I can't pick them later to fit the results.

Question 1: I call the Netherlands different from the EU-27 if the signal is 5 points or more in at least 5 of the 7 years, with the same sign each time. If it is under 5 points in at least 5 of the 7 years, I call it no material difference. Anything else is "mixed".
Question 2: I rank chapters by the average size of the signal. I only include chapters that make up at least 1% of Vietnam's exports to the EU-27, so small numbers don't create fake gaps.
Question 3: I compare the electronics share before (2015 to 2019 average) and after (2021 to 2025 average).
Rising: up 5 points or more in both the Vietnam-side and the EU-side series.
Flat: up less than 2 points in both.
Anything in between: unclear, and I show both.
I do the same for the EU-27 and say whether the Netherlands differs by 3 points or more.
v1 claims I'm re-testing
v1 claim	How I test it
Exports to the Netherlands grew 51% since the trade agreement	Three growth versions (above). I report all three
Electronics were 58% of exports to the Netherlands in 2019	E1 and E2, Vietnam-side data, 2019
Electronics were 72% in 2024	E1 and E2, Vietnam-side data, 2024
Electronics were about 27% of exports to Italy	E1 and E2, Vietnam-side data, 2024 and 2015
The Netherlands was 24.56% of EU imports	Both shares from the formulas above, 2024

A claim counts as reproduced only if one of my definitions gives the number (within 2 points for growth, within 1 point for shares) and I name that definition.

Checks before I trust the data
The chapters add up to the total in every file (within 1%).
The EU-27 total matches the sum of the member states (within 1%), and all 27 countries show up in the Vietnam-side file.
My 2025 EU-27 total matches the EU factsheet (about 63.9 billion euros, within 1%).
My 2025 Vietnam-to-Netherlands total is close to the Vietnam Customs figure (about 13.5 billion USD). If the difference is over 3%, I look for the reason and write it in the data log.
Changes I made after writing this
Date	What I changed	Why
21 Dec 2026	Years: the gap analysis (questions 1 and 2) uses 2019 to 2023. The before/after test (question 3) compares 2015 to 2019 with 2021 to 2023. "5 of 7 years" becomes "4 of 5 years"	Comtrade has no Vietnam data for 2024 and 2025
21 Dec 2026	Check 5: I compare the 2023 Vietnam-to-Netherlands total (about 10.24 billion USD) instead of the 2025 total	No Vietnam data for 2025
21 Dec 2026	The v1 claim about 72% in 2024 is tested on the Netherlands-recorded series (Eurostat). The Italy claim is tested for 2023 and 2015	The Vietnam side ends in 2023
