# Senate permitting bill scorecard

A provision-by-provision scorecard of the **Bipartisan American Affordability and Jobs Act of 2026** (as passed by the Senate on November 19, 2026). For each provision it shows who it helps today (clean energy, fossil fuels, or both) and the likely direction and rough scale of its effect on US emissions.

**View it:** https://hausfath.github.io/permitting-scorecard-2026/

By Zeke Hausfather, [The Climate Brink](https://www.theclimatebrink.com/).

## What's here

| File | What it is |
|---|---|
| `index.html` | The web page (served by GitHub Pages) |
| `permitting_provisions.csv` | The scorecard as data, one row per provision |
| `permitting_infographic_social.png` | The graphic for social media |
| `permitting_infographic.png` | The same graphic with a "Not in this bill" box |
| `permitting_infographic_compact.png` | A 4:5 summary card (one line per provision) for blog posts and social media |
| `METHODS.md` | How each provision was rated, with the numbers and reasoning behind every anchor |
| `infographic.py` | Holds all row content and computed anchors, and draws the three PNGs |
| `build_share.py` | Builds the CSV and web page from the same row content |

## How it's built

All provision text, ratings and context numbers live in one place, the `GROUPS` list in `infographic.py`. The numbers shown as anchors (the Rhodium Group, RFF, C2ES and NRDC model results and the Columbia timeline medians) are computed or stored in `anchors()` rather than typed in by hand.

```bash
pip install matplotlib        # Arial is used if installed; DejaVu Sans supplies the arrow glyphs
python infographic.py         # writes the full, social and compact PNGs
python build_share.py         # writes permitting_provisions.csv and index.html
```

To change a rating or a description, edit `GROUPS` in `infographic.py`, then run both scripts. The graphic, CSV and page will stay in sync.

## Important caveats

- **The ratings are the author's qualitative judgments.** Four models cover the grid provisions: [Rhodium Group](https://rhg.com/research/baaja-us-energy-system-impacts/) finds US emissions 5–148 Mt lower in 2040, [Resources for the Future](https://www.rff.org/publications/issue-briefs/projected-effects-of-the-bipartisan-american-affordability-and-jobs-act-on-the-power-sector/) finds power-sector CO₂ 107 Mt (6%) lower in 2041, and [C2ES and Greenline Insights](https://www.greenlineinsights.com/s/National-BAAJA-Modeling-Issue-Brief_C2ES_GLI-110626.pdf) find it 173 Mt (13%) lower in 2035, and [NRDC](https://www.nrdc.org/media/baaja-electric-sector-modeling) finds it about 100 Mt lower in 2035 in its favorable case. The first three modeled the Sept. 30 text and treat permit certainty only as added wind capacity, and no model covers the lawsuit limits. NRDC also reports an unfavorable case 90 Mt higher in 2050, but it has no matching run without the bill. One accounting exercise ([Kircher, Purdue](https://kevinjkircher.com/wp-content/uploads/2026/11/BAAJA-potential-impacts.pdf)) finds an increase of 120 Mt a year (95% range −129 to +369), which follows from an assumed 5% rise in fossil fuel production.
- **Transmission and interconnection are one row, rated large.** They were separate rows until Dec. 1, 2026. Every model result is for the two together (roughly 100–173 Mt a year from the power sector), and the models disagree on which of the two does the work. The scale key (small <10, moderate 10–100, large >100 MtCO₂/yr) sets rough orders of magnitude, not estimates.
- **The numbers are context anchors, not estimates of the bill's effect.** Assumptions (capacity factors, displaced emission rates) are stated in `METHODS.md`.
- **"Helps" reflects who faces federal obstacles and most NEPA reviews today.** Several provisions are neutral on their face and could protect either side under a future administration.
- **§1401 appears twice.** Its protection of issued permits could shield wind and solar ("Permit certainty" row), but legal analysts warn its broad wording could also hinder future pollution rules for operating facilities ("Limits on future regulation" row).
- **The scorecard reflects the bill as passed by the Senate on Nov. 19, 2026** (H.R. 2347 as amended by substitute SA 6883, printed in the Congressional Record on Nov. 10; updated Nov. 30, 2026). The House had not voted as of this update. The models cited ran on the Sept. 30 text.

## Sources

- Bill text as amended: [SA 6883, Congressional Record, Nov. 10, 2026](https://www.govinfo.gov/content/pkg/CREC-2026-11-10/pdf/CREC-2026-11-10-pt1-PgS5471-13.pdf); as introduced: [S. 5653](https://www.govinfo.gov/content/pkg/BILLS-119s5653is/html/BILLS-119s5653is.htm)
- [Rhodium Group (Nov. 2, 2026)](https://rhg.com/research/baaja-us-energy-system-impacts/) and [Resources for the Future (Oct. 29, 2026)](https://www.rff.org/publications/issue-briefs/projected-effects-of-the-bipartisan-american-affordability-and-jobs-act-on-the-power-sector/), model runs of the grid and pipeline provisions
- [C2ES & Greenline Insights (Nov. 6, 2026)](https://www.greenlineinsights.com/s/National-BAAJA-Modeling-Issue-Brief_C2ES_GLI-110626.pdf), national GenX modeling of interconnection queue reform and interregional transmission
- [NRDC (Nov. 30, 2026)](https://www.nrdc.org/media/baaja-electric-sector-modeling), power-sector modeling with favorable and unfavorable cases
- [Kircher (Purdue), Nov. 16, 2026 version](https://kevinjkircher.com/wp-content/uploads/2026/11/BAAJA-potential-impacts.pdf), the one analysis finding higher emissions
- Senate roll call votes [267](https://www.senate.gov/legislative/LIS/roll_call_votes/vote1192/vote_119_2_00267.htm) and [270](https://www.senate.gov/legislative/LIS/roll_call_votes/vote1192/vote_119_2_00270.htm)
- [NRDC, Assessment of BAAJA (Oct. 19, 2026)](https://www.nrdc.org/media/nrdc-assessment-baaja-2026-permitting-transmission-bill) and [Biber, Legal Planet (Oct. 16, 2026)](https://legal-planet.org/2026/10/16/a-major-problem-with-permit-certainty/), on §1401 and future regulation
- [Princeton REPEAT (2022)](https://zenodo.org/records/7106176), transmission and the IRA (cited in METHODS)
- [Bennon & Wilson (2023)](https://www.elr.info/sites/default/files/files-general/53.10836.pdf), NEPA litigation over large energy and transport projects (Table 1 recounted by the author)
- [LBNL, Queued Up: 2026 edition](https://emp.lbl.gov/publications/queued-2026-edition-characteristics), interconnection queues
- [Resources for the Future (Prest, 2024)](https://www.rff.org/publications/issue-briefs/federal-permitting-reform-expand-oil-and-gas-leasing-carbon-emissions/), federal leasing and global emissions
- [Utility Dive (April 2026)](https://www.utilitydive.com/news/court-trump-wind-solar-permitting/818152/), on the Charles River Associates estimate cited in *Renew Northeast v. DOI*
- EIA CO₂ emission factors for natural gas

## License

- **Code** (`*.py`): MIT License; see `LICENSE`.
- **Content** (the graphics, CSV, page text and METHODS): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please credit "Zeke Hausfather, The Climate Brink".
- **Data sources:** the bill text is a US government work in the public domain. Cited studies and articles remain under their publishers' terms; only short factual figures are reproduced here.
