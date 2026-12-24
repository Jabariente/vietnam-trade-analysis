# Notebook, My Thoughts and Notes
# Research Notes: Re-reading v1 and Rethinking the Numbers

**Date:** December 2026  
**Context:** Audit of `v1` claims ([corrections_v1.md](../docs/corrections_v1.md)) while building `v2` (*Beyond the Rotterdam Effect*)  
**Location:** `v2/notebooks/research_notes.md`

---

## 1. Initial Reaction When `v1` Failed to Reproduce

When I ran `04_v1_claims.py` against raw UN Comtrade and Eurostat files, almost none of my headline numbers from `v1` held up. 

* **First instinct:** Embarrassment. I had used those exact figures—like *"electronics reached 72% of exports to the Netherlands in 2024"* and *"exports grew 51%"*—in my `v1` README and even in an early college application essay.
* **Second instinct:** Curiosity. Instead of quietly deleting `v1`, I wanted to know *why* a student sitting in Vietnam looking at public trade summaries gets one story, while official bilateral mirror datasets tell a much more complicated one.
* **Core realization:** In `v1`, I treated trade statistics like fixed facts on a scoreboard. In `v2`, I realized trade data is a paper trail recorded by two different customs systems at opposite ends of a shipping route—and the gap between them is actually the real story.

---

## 2. How I Traced Each Mistake (Audit Log & Reflections)

| What I Claimed in `v1` | What `v2` Actually Found | What Went Wrong in My Thinking | What It Taught Me About Trade Data |
| :--- | :--- | :--- | :--- |
| **Exports to the Netherlands grew 51% post-EVFTA** | Vietnam side shows **+48.8%** (2019–2023), **+46.4%** (2020–2023), and **+48.4%** (2021–2023 vs. 2015–2019). I only hit **+51.6%** if I stop at 2022. | I picked an endpoint (2022) without stating it upfront because 2022 was a peak year before the 2023 global electronics slowdown. | **Choice of baseline and end-year changes the narrative.** Real analysis requires locking in rules before looking at the answer, not cherry-picking peak years. |
| **Electronics were 58% of exports to NL in 2019, rising to 72% in 2024** | In 2019, only Dutch import data (HS 84+85) comes close (**57.4%**); Vietnam's export records show **48.1%**. For 2024, Vietnam data doesn't even exist yet on Comtrade, and Dutch records show **65.0%**. | I mixed two incompatible sources: an estimate from secondary summaries for 2024, and Dutch import numbers treated as if they were Vietnamese export numbers. | **Who records the shipment matters.** A phone leaving Hai Phong or Bac Ninh for Rotterdam is logged differently by Vietnamese customs than by Dutch customs. |
| **Electronics made up ~27% of Vietnam's exports to Italy** | Vietnam records show **22.1%** (HS 85) and **28.2%** (HS 84+85) in 2023, down from **51.8%** in 2015. | I quoted a rough memory/secondary figure without checking whether it meant HS 85 alone or HS 84+85 combined, and missed the bigger downward shift since 2015. | **Definitions have to be written down first.** Saying "electronics" without specifying HS 85 vs. HS 84+85 makes a 6-to-13 percentage point difference. |
| **The Netherlands was 24.56% of EU imports from Vietnam (2024)** | Eurostat 2024 puts the Netherlands at **25.7%** (and **23.2%** in 2023). | I relied on a static snapshot from a public factsheet that was later revised by Eurostat. | **Official trade data gets revised.** Without saving raw files, timestamps, and reproducible scripts, a number from six months ago cannot be verified. |

---

## 3. The Turning Point: From "Wrong Numbers" to *Beyond the Rotterdam Effect*

Looking closely at why `v1` went wrong led me directly to the central question of `v2`:

* **The puzzle:** Why did Dutch import data show electronics at **57.4%–65.0%** of trade with Vietnam, while Vietnam's own export records showed **48.1%–54.9%**?
* **The economic intuition:** Growing up in Vietnam, you constantly hear about Samsung, Intel, and electronics factories driving export growth to Europe. Naturally, I assumed that if Dutch customs recorded $154 of electronics for every $100 Vietnam reported exporting to the Netherlands, all of those goods were staying in the Dutch market.
* **The Rotterdam Effect:** Once I compared the Netherlands against the rest of the EU-27, the pattern clicked. On total trade, the Netherlands looks completely normal (**$113** recorded per **$100** Vietnam reports, right next to the EU-27 average of **$114**). By product, however, electronics surge (**$154** vs. **$121** for EU-27) while footwear drops (**$77** vs. **$108**). Goods enter through the Port of Rotterdam, clear customs, and move across Europe—meaning Dutch import statistics reflect Europe's logistics gateway, not just Dutch consumer demand.

---

## 4. What I Would Tell Someone Reading This Repo

* **Why I kept `v1` public:** Hiding `v1` would make my GitHub look cleaner, but it would erase how I actually learned to do empirical work. Moving `v1` into `/v1` and publishing `corrections_v1.md` is my way of keeping an honest audit trail.
* **What changed in how I work:** 
  1. Never trust a number I cannot trace back to a raw CSV and a reproducible Python script.
  2. Never mix reporter-side and partner-side trade data without testing the mirror gap first.
  3. When a result contradicts what I expect, check the measurement system before assuming the economy changed.
