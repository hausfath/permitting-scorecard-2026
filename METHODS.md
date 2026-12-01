# Methods: permitting bill infographic and emissions assessment

Source text: *Bipartisan American Affordability and Jobs Act of 2026*, Senate draft (S.L.C. KAT26639), 417 pp., posted 2026-09-30 at
https://www.energy.senate.gov/wp-content/uploads/2026/09/Bipartisan-American-Affordability-and-Jobs-Act.pdf.
Every provision description was checked against the bill text. An independent adversarial legal-reading pass then reviewed the readings, and its corrections are incorporated (see "Legal-reading corrections" below).

## Rating scheme (infographic)

- **Lean** (CLEAN / BOTH / FOSSIL): which resources benefit *under the current policy environment*. The BOTH label is used for provisions that are facially neutral and whose beneficiary depends on which projects agencies are blocking or which projects face review and litigation (§§1106, 1110, 2201, 1401–1403).
- **Direction**: sign of the likely effect on US emissions relative to no bill. The emissions pips are colored by direction, independent of the "Helps" chip: blue = lowers (including "on net" and "for now"), red = raises, gray = either way.
- **Scale** (small / moderate / large / unknown): author judgment of the plausible US emissions effect over roughly 2030–2040. The rough meaning of each bin:
  - small: well under 10 MtCO₂/yr;
  - moderate: roughly 10–100 MtCO₂/yr;
  - large: potentially >100 MtCO₂/yr.
- **Test applied to each provision**: is federal permitting the binding constraint on deployment of the affected resource? These are ordinal judgments, not model output. As of 2026-10-21 no one has modeled the full bill. The one published model run (C2ES/Greenline, GenX) covers only interconnection queue reform and interregional transmission in four regions; see "Published analyses to date" below.

| Provision | Lean | Scale | Rationale |
|---|---|---|---|
| Transmission (§§2101–2105, 2109) | Clean | Large | Transmission is the binding constraint (REPEAT 2022). The 'large' rating is generous after OBBBA cut the credits behind REPEAT's IRA-era numbers. Caveats: ERCOT is excluded. Backstop permits and plan-selected lines must "provide improved reliability" (new FPA 216(b)(4), §225(d)(3)), though the definition in §225(a)(4) is broad. The interregional mandate is procedural. FERC implementation risk. OBBBA reduces the marginal clean deployment unlocked. C2ES/Greenline's GenX run (queue reform + interregional transmission combined, four regions with ~54% of US demand) gives −71 MtCO₂ (−9% of power-sector CO₂) in 2035. Its BAU allows no new interregional lines, so this is closer to an upper bound for 2035. Naive scaling to the bill's footprint (ERCOT excluded) gives roughly 100–130 Mt for both levers together, which puts 'large' for transmission alone at the edge of plausible for 2035. The rating is kept because the bins cover 2030–2040, new lines take 5–10 years to build, and the run omits the FERC backstop and grid-enhancing technologies. The bins were deliberately left unchanged (<10 / 10–100 / >100) rather than lowered to fit the rating. |
| NEPA deadlines/litigation (§§1106, 1110, 2201) | Both (either way; was 'lowers, on net' until 2026-10-21) | Unknown (was Moderate) | The provisions are facially neutral, but clean energy dominates the EIS pipeline. Bennon & Wilson (2023, ELR Table 1) cover 171 energy EIS projects from 2010–18. Of these, 97 are clean (solar 22, wind 13, transmission 42, hydro 14, geothermal 3, nuclear 2, pumped storage 1), 40 are fossil (pipeline 18, liquefaction 7, regasification 1, gas plant 2, coal plant 2, coal mine 4, gas mine 6), and 34 are other (programmatic 15, waste 8, bio 3, CCS 2, other mine 4, other energy 2). Clean is 57% of all energy EISs and fossil 23%, a ratio of 2.4:1. Among litigated projects, clean is 34 of about 58 (~59%) and fossil 17 (~29%), about 2:1. Per-project litigation rates are clean 35% and fossil 42%. An earlier version of the graphic reported ~70% and 2/3; those shares used the clean+fossil subset only and were corrected. IFP (2024) reports 62% clean vs 16% fossil among energy EISs. Counterpoints behind the BOTH label: (1) §2201's 150-day limit covers oil and gas lease sales (§2201(a)(1)(B)(i)); (2) §1110's no-vacatur remedy covers EA-level reviews, where BLM oil and gas work sits (5 EISs vs 381 EAs vs 77 CEs), and B&W's EIS-only sample can't see this tier; (3) vacatur stopped several fossil projects (Lease Sale 257, Willow, the Dakota Access easement, Sabal Trail). The author's colleagues argued for the lowers-emissions lean, citing land intensity, visibility to opposition, location of shale on private land, and renewables' greater potential for growth. **Support for the size (added 2026-10-21): weak.** The Bennon & Wilson counts measure *exposure* (who goes through EISs and gets sued), not emissions. One fossil EIS (an LNG terminal, a long pipeline, Willow) can carry far more gross emissions than one solar or wind EIS, so an emissions-weighted mix could differ a lot from the 2.4:1 project ratio. **Changed 2026-10-21 after an emissions-weighted recount** (`bw_recount/SUMMARY.md` and `bw_recount/RESULTS_REVISED.md`; preliminary, reviewed by two independent internal reviewers, `bw_recount/reviews/`). The recount covers all CEQ energy EISs: 2010–17 from the 2018 workbook, extended to 2024 with the 2025 workbook. Clean outnumbers fossil about 1.5:1 in it, versus 2.4:1 in B&W's selection. Weighted by emissions (net of displacement and leakage, transmission included):
- **2010–17, global:** fossil is larger. Central 132 vs 246 MtCO₂/yr; MC median net +76 [−10, +148]. This holds in every scenario except ICF's pipeline factor and the all-clean-favorable corner.
- **2010–17, US only:** roughly even. Central +48; MC +8 [−74, +73]. The sign hinges on the pipeline displacement factor: ICF −86, EIA +48, Sabal Trail +105.
- **2017–20:** leans heavily fossil.
- **2021–24:** leans clean (US central −58), driven by the Western Solar Plan PEIS and offshore wind. Built-only it is about even.
- **Drivers:** gas pipelines and the Wright Area coal lease on the fossil side; nuclear COLs (mostly unbuilt) and solar programmatic plans on the clean side.
Hence 'either way, size unknown'. The anchor names the global basis; the US caveat is in the graphic footer and page notes. Timing-weighted estimates using Columbia CGEP's replays are internal only, because the replays end at the federal decision and miss post-approval suits. The 'moderate' size is a prior, not an estimate; no published analysis sizes this provision. **Overlap:** 42 of the 97 clean EISs are transmission lines, so much of this row's clean-side benefit runs through lines the Transmission row already rates. The rows should not be added. Pidot (Legal Planet, Oct 16 2026) argues the no-vacatur remedy (§1110) combined with §1401 effectively ends NEPA judicial review, which widens the effect on both sides without settling the net. |
| Offshore wind (§§2251–2252) | Clean | Small | Looser OCSLA 8(p)(4)(I) standard, preferred cable routes, and DOI as lead agency. Economics, not permits, are the main constraint after the IRA. |
| NHPA (§2301) | Clean | Small | Procedural; saves time and mitigation cost; §110(f) landmarks untouched. |
| Renewables/geothermal (§§2213–2214, 2221–2228) | Clean | Small | Federal land is a small share of wind and solar siting. **Anchor added 2026-10-21:** Columbia CGEP's timeline tool replays 25 solar and 10 wind EISs (2010–2024) under the bill's caps. The median project reaches its federal decision 0.7 (solar) and 1.3 (wind) months sooner; recomputed from their `real_project_replays` table, the values match. These medians come from CGEP's data download (number_ledger, "listed for reference"), not from the page's summary tiles, which show maxima. Geothermal is 0.0 across 27 reviews, because 16 of 25 exploration reviews already finish within the bill's 2 months under BLM categorical exclusions. CGEP's composite 'delays and challenges' cases save more (solar 35, wind 20, geothermal 29 months), but those assume a lawsuit and, for geothermal, a vacated permit. The replays cover only projects that reached an EIS and count time saved, not projects enabled. §2108 was removed from this row because its behind-the-meter definition includes fossil backup generators. |
| Interconnection queues (§§2106, 2110, 2111) | Clean | Moderate | §2106 requires consolidated 20-year generation-transmission planning with "resource and fuel-neutral planned interconnection locations", "upfront, fixed, zonal, per-megawatt" costs, single-decision-point cluster studies, nonrefundable financial security and withdrawal penalties. FERC has 18 months for the rule, and regions file within 2 years. §2110 covers AI and automation in queue processing; §2111 requires grid data within 15 days plus an automated-study specification. The provisions are fuel-neutral, but the queue is mostly clean. LBNL Queued Up 2026 (end of 2025) shows solar 773, storage 749, wind 220 and gas 253 GW of a 2,061 GW total, so solar+wind+storage = 84.5% and gas = 12.3% (computed in `anchors()`). The median wait was 61 months for projects built in 2025. Caveats: the gas queue grew 86% in 2025 while the others shrank; gas may have higher completion rates; withdrawal penalties mostly clear speculative solar and wind, which speeds up real projects of all types; FERC Order 2023 already required cluster studies, so part of this is codification. Added at Zeke's request. It was first rated Both and moved to Clean because ~85% of queued capacity is clean, far more lopsided than the NEPA row's EIS mix (clean 57% of all energy EISs), which stays Both. Gas still benefits. |
| Permit certainty and deadlines (§§1401–1403) | Both | Moderate | §1401 protects issued permits of any type (including pipelines and LNG) and is clean-leaning today. §§1402(c)/1403 force decisions (not approvals) on stalled non-NEPA permits. The §§1402(c)/1403 deadlines reach only permits that need no EIS or EA. Anchor: 57.2 GW of wind, solar, hybrid and offshore capacity canceled or delayed beyond 2029. This is a plaintiffs' consultant estimate (Charles River Associates) cited by the court in Renew Northeast v. DOI (PI of Apr 21 2026), via Utility Dive. At an ASSUMED 25–35% capacity factor and 0.35–0.50 t/MWh, that is 44–88 MtCO₂/yr if built. It is not all attributable to the bill, since deadlines force decisions, not approvals, and §1402 claims wait 180–280 days. **Anchor changed 2026-10-21.** The 57 GW range is what is at stake, not what the bill delivers. Most of that capacity awaits approvals, which §1401 does not protect. The graphic now shows what §1401 clearly protects: the five offshore projects paused Dec 22 2025 (5.84 GW, 7.2–11.5 MtCO₂/yr; see Anchors). The 57 GW figure moved to the page notes. A plausible attributable range is ~10–25 Mt/yr: the offshore five plus the three Atlantic projects whose permits the administration is seeking to revoke (Grist, Oct 16 2026; not sized), plus some share of stalled projects that deadlines force to approval. 'Moderate' is kept at low confidence. Points against: Littleton (ex-DOJ, via Grist) doubts it will deter the administration, and the wind/solar sidecar deal with the White House is unresolved. Points for: Heatmap (Oct 5 2026) reads §1401 as likely to have blocked the Dec 2025 stop-work orders, and with OBBBA's credit deadlines a delay can become a cancellation. The long-run, fossil-leaning side of §1401 is rated separately in 'Limits on future regulation'. |
| Disparate-treatment damages (§1402) | Both | Unknown | Deters future pauses (e.g., LNG); the magnitude depends on future administrations. Reviewed 2026-10-21 and unchanged: every analysis found treats its size as unquantifiable. NRDC and Westwise argue the five-year comparison period, dominated by Trump-era practice, would protect fossil projects after 2029. The same mechanism protects wind and solar against the current administration while its baseline still includes Biden-era years, so 'either way' holds. Biber (Legal Planet, Oct 14 2026) reads it as a rate freeze rather than a cross-type comparison. The comparison-period reading has not been checked against the bill text. |
| Pipeline expansion (§§2102(b), 1202, 1204) | Fossil | Moderate | Pipeline capacity is binding in the Northeast. Gross anchor: 20 MtCO₂/yr per Bcf/d. The net effect depends on displacement and methane. The 401 and 404 changes also help power lines. |
| Onshore oil and gas (§§2211, 2229) | Fossil | Small | Production is limited by prices and geology (Columbia CGEP on EPRA 2024). Substitution: RFF (Prest, Sept 2024) estimates a 57% leakage rate for added federal oil. Its expanded-leasing scenario (not in this bill) gives +1.2 GtCO₂e globally over 2024–2050 (range 0.6–2.1), of which ~0.2 Gt is within the US. The anchor text was revised on the recommendation of the author's colleagues. |
| Limits on future regulation (§1401) | Fossil (could raise) | Unknown | Added 2026-10-21. §1401 bars agency actions that would impede a permitted project's "operation at full capacity" and requires clear and convincing evidence for its exceptions. Biber ([Legal Planet, Oct 16 2026](https://legal-planet.org/2026/10/16/a-major-problem-with-permit-certainty/)) argues the undefined terms could raise the enforcement standard across much of federal regulatory law, calling it a possible "stealth repeal". He thinks this is unintended and fixable. NRDC ([Oct 19 2026](https://www.nrdc.org/media/nrdc-assessment-baaja-2026-permitting-transmission-bill)) says state permits implementing future EPA power-plant carbon standards "could face legal challenges". The lean is Fossil because the facilities that future pollution rules would target are mostly fossil, although the same wording also shields clean projects' operating permits. The size is unknown because the legal reach is disputed and the manager's amendment may narrow it. The only quantitative handle is CEEA's use of EIA's AEO 2026 EPA-rollback case (+595 Mt in 2040), which would apply only if re-regulation were fully blocked. That is an upper bound, not an estimate. This row is the long-run counterpart to the 'Permit certainty' row, which rates the same section's near-term protection of wind and solar. |
| ~~NEPA scope (§1101)~~ | Removed | n/a | Removed from the graphic. The bill limits NEPA to effects "on the human environment of the United States". But *Seven County* (2025) already held that agencies need not analyze effects of separate upstream/downstream projects and gave them substantial deference on scope, and the 2023 Fiscal Responsibility Act amendments already excluded actions with effects entirely outside the US. The marginal change from this bill is therefore small. |

## Anchors (computed in `infographic.py::anchors()`)

- **Wind/solar at risk (page notes only since 2026-10-21).** See the permit-certainty row above.

- **Offshore wind at stake (shown on graphic since 2026-10-21, permit-certainty row).**
  - Nameplate capacities: CVOW 2.6, Sunrise 0.924, Vineyard 1 0.806, Revolution 0.704, Empire 1 0.81 GW, for 5.84 GW total. These come from news coverage, not primary filings. Utility Dive's "7 GW" figure for the five projects doesn't reconcile with this sum.
  - Capacity factor **ASSUMED** at 40–45%, giving 20.5–23.0 TWh/yr.
  - Displacement rate **ASSUMED** at 0.35–0.50 tCO₂/MWh, bracketing older AVERT regional rates (Northeast 0.46, Mid-Atlantic 0.73; Synapse compilation). The result is 7.2–11.5 MtCO₂/yr.
  - Sensitivity: using the Mid-Atlantic 0.73 rate for CVOW's 2.6 GW would raise the upper end. Cambium LRMERs would be the better update.
- **Pipeline.** Uses EIA's 53.06 kg CO₂/MMBtu and 1.036 MMBtu/Mcf, giving 54.97 kg/Mcf. At 1 Bcf/d that is 20.1 MtCO₂/yr of gross combustion emissions. It excludes upstream methane and ignores displacement.
- **C2ES/Greenline (transmission anchor, shown on graphic).** The values are stored in `anchors()['c2es']` and come from the [summary PDF](https://static1.squarespace.com/static/65bfcbe2a8a54819d4edc27c/t/6abceed4da896235daa4db4b/1790766804200/C2ES+-+GLI+Transmission+Grid+Reform+Impact+Summary+9.29.26.pdf) dated 9/29/26, the day before bill text was released.
  - Model and inputs: GenX over 8,760 hours; NREL ATB 2025; AEO 2026 fuel prices.
  - Regions: PJM, MISO, SPP and the non-CAISO West.
  - Queue reform is represented as higher wind, solar and storage build limits, from improved queue completion rates modeled on SPP's Consolidated Planning Process.
  - Transmission is represented by expansion of three interregional interfaces up to the limits in DOE's National Transmission Planning Study.
  - The result (−71 Mt, −9%, 2035) is power-sector CO₂ against BAU. It does not cover NEPA, §§1401–1403, CWA or the oil and gas provisions.
  - Sensitivity cases are "available on request" and were not reviewed.
- **REPEAT (2022)** (formerly the transmission anchor; replaced 2026-10-21): ">80% of the potential emissions reductions delivered by IRA in 2030 are lost if transmission expansion is constrained to 1%/year" (~800 Mt/yr); https://zenodo.org/records/7106176.

## Legal-reading corrections incorporated
- §2229: the 5→10-year change applies only to EPAct §390(b)(4), pipeline placement in an approved corridor. It does not change the developed-field windows.
- §2211: exemptions (a)(2)/(a)(3) have no federal-share threshold.
- §1202: "direct point source discharge" is undefined. Stream-crossing fills remain discharges, so the change narrows the state 401 veto rather than ending it.
- LNG: there is no NGA §3 deadline. But new NEPA §3(18)(B)(xiii) combined with §1402(c)'s 1-year clock could create an indirect deadline for DOE export decisions.
- §1401 exception (B) and the presidential-permit gap were added to the caveats.

## Published analyses to date (scan of 2026-10-21)
- **Full bill:** no integrated model, CBO score or CRS product.
- **C2ES/Greenline:** published model, partial coverage (see Anchors).
- **Rhodium:** unpublished run of transmission plus interregional gas pipelines, −144 to +32 MtCO₂e in 2040. Known only via CEEA's spreadsheet and not verified with Rhodium.
- **NRDC:** own modeling, "initial results show modest power sector benefits". No numbers released; oil and gas not quantified.
- **Not modeling:**
  - ACP's "290 Mt/yr avoided" is project lists times an emission rate, with no baseline.
  - CEEA's nine-scenario compilation sets side by side non-bill scenarios, several of them buildout upper bounds.
  - ICF for API (May 2026) models generic pipeline-heavy permitting reform before the bill. It finds −2.4% (apparently power-sector) CO₂ from coal displacement, with methane not counted.

## Known limitations
- No integrated energy-system modeling by the author. The scale bins are subjective. The only bill-relevant model (C2ES) covers two levers in four regions for one year.
- The 2024 EPRA estimates (Third Way et al.) are not transferable to this text.
- The effect of Sept 16, 2026 as the §1401 cutoff date is not understood; I found no source explaining the choice of date.


## Update 2026-11-15: published models and the substitute amendment

This section supersedes the table rows above where they conflict. Evidence and tags are in `analyses_to_date.md` (local).

**Bill text.** Rows now follow substitute amendment SA 6883 as printed in the Congressional Record of Nov 10, 2026 (pp. S5471–S5521). Section numbers used on the scorecard are unchanged from the Sept 30 text. Not verified: that SA 6883 matches the sponsors' Nov 7 release, or that it was not modified after Nov 10.

**Model anchors (stored in `anchors()`).**
- Rhodium Group (Nov 2, 2026; RHG-NEMS; Sept 30 text): economy-wide GHG vs current policy in 2040 of −148 / −107 / −5 MMT in its low / mid / high emissions scenarios. Interregional transmission build 1.9–2.6 TW-mi/yr with the bill vs 0.7 in 2015–24; the 2.7–3.7x ratio on the graphic is computed from those. Interregional gas pipeline building "12% and 34% higher" than the 2015–24 pace in the mid and high cases (still below it in the low case). LNG exports +8–15% beyond current policy. Incremental data-center load emits 31–90% less from the grid than from off-grid gas. Rhodium modeled transmission, interconnection, interregional pipelines and ratepayer provisions; it did not model §§1401–1402, geothermal, advanced transmission technologies or VPPs, and gives no Mt split between provisions.
- RFF (Rennert & Bergman, Oct 29, 2026; ReEDS; power sector): −107 Mt (−6%) in 2041. It models §§1401–1403 as working as intended and removes baseline wind constraints; CATF (Nov 12) criticises that assumption.
- Check against the published numbers: values were read from the Rhodium PDF text (pp. 1, 9–10 and Fig. 6 labels) and the RFF page text.

**Rating changes (decided by Zeke, 2026-11-15).**
- Transmission: stays Large. The central modeled net of transmission, interconnection and pipelines together is ~100 Mt, so Large for transmission alone plus Moderate for interconnection exceeds the modeled combined effect unless the pipeline provisions offset part of it. Rhodium calls transmission its largest effect. Moderate would also be defensible; noted on the page.
- Permit certainty and deadlines: Moderate → size unknown, label "Lowers, later". CATF concludes the title "may have little deterrent effect" on current actions against wind. The offshore wind anchor (5.8 GW, 7–12 Mt) is dropped from the graphic; `anchors()` still computes it.
- Data-center cost rules (§§2107, 2114, 2117): new row, Both / Either way / unknown.
- Gas pipeline expansion: rating unchanged; anchor replaced with Rhodium's build-rate and LNG results. The 20 Mt per Bcf/d gross figure is no longer shown.
- Limits on future regulation: rating unchanged. Text now reflects "operation at normal capacity" (was "full capacity"), new exception §1401(b)(1)(F) "taken pursuant to any applicable law or regulation" and savings clause §1401(c). Readings differ: IFP says (F) "covers new regulations of general applicability"; Earthjustice calls it "exceptionally vague". "Clear and convincing evidence" was deleted from §1401.
- Interconnection queues: description notes that §2106 applies to "each Transmission Organization" (read in the text), so not to regions without one.
- Damages (§1402): description reflects the bad-faith test and 10-year baseline.
- NEPA remedy (§1110): unchanged word for word; row unchanged.

**Not used as anchors.** Climate Leadership Council "up to 13.5%" (a scaled-up C2ES result); SEIA (method unknown, original not read); CEBA and API/ICF (runs that predate the bill); ACP "290 Mt" (unsourced); a Purdue retrospective reported by MIT Technology Review (no paper found).

**Outputs.** `permitting_infographic_compact.png` (1800x2250, 4:5) is a one-line-per-provision card for the blog post and social media; it uses the same `GROUPS` rows via a `short` field.

## Update 2026-11-30: Senate passage, C2ES national run, row-by-row direction check

This section supersedes earlier sections where they conflict.

**Status.** The Senate adopted SA 6883 on Nov 18 (69–27, roll call 267) and passed H.R. 2347 as amended on Nov 19 (62–33, roll call 270); both read from senate.gov. That no other floor amendment changed the text is from a secondary tracker, not verified against the engrossed bill. The House had not voted at the time of this update.

**New anchor (stored in `anchors()['c2es']`).** C2ES and Greenline Insights, national brief of Nov 6, 2026 (GenX, contiguous US, 2035, power sector, Sept 30 text): Central Reform "cuts annual power sector CO₂ emissions by 173 million metric tons (13 percent)" and adds 170 GW of wind, solar and storage. It replaces the four-region result (71 Mt, 9%) used before Nov 15. Values were read from the brief's text (executive summary and Methods).
- Attribution: "emissions reductions essentially disappear without interconnection reform"; with transmission only, "under 15 GW" of added clean capacity.
- Why that attribution is partly built in: under BAU, "new wind, solar, and battery storage in each region is limited to the capacity it would add by 2035 at its current interconnection queue completion rate", and "no new transmission capacity can be added between regions". Under reform, "regional completion rates increase toward ERCOT's historical rate".
- Why it is an upper-end case for the bill as passed: completion rates rise in every region, but SA 6883 limits §2106 to Transmission Organizations (the brief's largest gains include 24 GW in the Southeast); about 15 GW of onshore wind is released by an assumed application of §§1401–1403 (without it, "more than 80 percent" of the emissions cut remains).
- Gas pipeline sensitivity: reductions "remain essentially unchanged at 173 million metric tons". Power sector only; modeled as smaller peak-season gas price spikes.
- Sensitivities use 11 representative weeks scaled to the full-year central result.

**Rating changes (decided by Zeke, 2026-11-30).**
- Interconnection queues: Moderate → Large; anchor is now the C2ES result. The LBNL queue figures moved to the page notes.
- Transmission: stays Large. The two rows overlap and are not additive: the modeled combined power-sector effect is about 107–173 Mt/yr (RFF 2041, C2ES 2035), and Rhodium's economy-wide range is 5–148 Mt in 2040. Rhodium attributes most of its effect to transmission, C2ES to queue reform. The graphic footer and page notes say so.

**Direction check of every row against the evidence available on Nov 30.** No direction changed.

| Row | Direction | Evidence for | Evidence against or missing |
|---|---|---|---|
| Transmission | Lowers | Rhodium (largest effect), RFF (+30% capacity by 2041) | C2ES: almost no emissions cut from transmission without queue reform |
| Interconnection queues | Lowers | C2ES national run | Depends on completion rates actually rising; §2106 excludes non-RTO regions |
| Renewables and geothermal | Lowers, small | C2ES geothermal sensitivity: +2.6 GW, 179 vs 173 Mt (about 6 Mt) | Columbia: reviews only 0.7–1.3 months faster |
| Historic-preservation reviews | Lowers, small | Judgment; no model | No quantitative evidence either way |
| Offshore wind leasing | Lowers, small | Judgment; no model | No leasing expected under the current administration |
| NEPA deadlines and lawsuit limits | Either way | Author recount (era-dependent) | No model covers it |
| Permit certainty and deadlines | Lowers, later | C2ES, Rhodium (state note) and RFF all assume near-term wind gains | CATF: little deterrent on current actions; the same protection covers fossil permits under a future administration |
| Damages for permit discrimination | Either way | Legal readings differ | No model |
| Data-center cost rules | Either way | Rhodium: grid supply emits 31–90% less than off-grid gas | Higher grid costs could push load off-grid; not modeled |
| Gas pipeline expansion | Likely raises | Rhodium: more pipeline building, LNG +8–15% | C2ES: no power-sector change; Rhodium's net stays ≤ current policy; non-power demand, production methane and exports not isolated by any model |
| Onshore oil and gas drilling | Raises, small | RFF (Prest 2024) leakage estimate | No bill-specific model |
| Limits on future regulation | Could raise | Earthjustice, Biber | IFP reads exception (F) as covering new rules |

The two weakest directional calls are permit certainty (a net "lowers" assumes protection of clean permits outweighs protection of fossil permits over time) and gas pipelines (the only two models that include pipelines find no net increase in what they cover).

**Kircher (Purdue, Nov 16 version): not used as an anchor.** Domestic energy CO2e +120 Mt/yr (95% interval −129 to +369). It is a six-flow energy-accounting identity for 2025 with Monte Carlo over four assumed scalars; no bill provision is mapped to an input. The sign follows from an assumed fossil production increase of 5% ± 3%; with that set to zero the paper reports −11 Mt (−231 to +252). Its methane baseline (0.98 Gt CO2e) comes from the author's own 2025 paper and is well above the EPA inventory. It is cited in the page notes as the dissent, with these reasons. Its code is public and was not run here.

## Update 2026-12-01: NRDC electric-sector modeling added

Source: [NRDC, BAAJA Electric Sector Modeling](https://www.nrdc.org/media/baaja-electric-sector-modeling) (backgrounder, Nov 30 2026), read in full including the chart and table. The model is not named and there is no methods appendix. Power sector only. Tariffs on generation and transmission capital costs run through 2040 in all cases.

| Scenario | 2050 power-sector CO2 (MMT, chart labels) | vs. Reference without Order 1920 (table) | Cumulative (table) |
|---|---|---|---|
| Reference without FERC Order 1920 | 1,273 | 0 | 0 |
| Reference (with Order 1920) | 1,199 | −75 | −921 |
| Low Emissions with BAAJA | 1,166 | −108 | −1,973 |
| High Emissions with BAAJA | 1,364 | +90 | +459 |

- **Low case:** "Power sector carbon emissions are about 100 million metric tons (MMT) lower in 2035 due to these provisions." This is stored as `nrdc["mt"]` and sets the lower end of the combined transmission and interconnection range, now 100–173 Mt (NRDC to C2ES, both 2035; RFF is 107 Mt in 2041). In 2050 NRDC attributes 75 MMT to Order 1920 "and an incremental 33 MMT from the bill"; `bill_2050` is computed as 108 − 75.
- **High case:** assumes lower gas prices, higher data-center demand and Trump administration permitting barriers through 2028. It is not a with/without-bill comparison. NRDC: "While these assumptions may not be fully attributable to BAAJA, they serve as a useful bound," and "We have not run a stand-alone high emissions scenario without BAAJA." It is therefore reported in the page notes as a bound and not used as an anchor.
- **Inconsistency in the source:** the text says the high case is 90 MMT above the "business-as-usual Reference case"; the table and chart show 90 is against the reference without Order 1920 (1,364 − 1,273 = 91). Against the Reference with Order 1920 it is 165. The page note uses the table's definition.
- **Ratings:** no change. The combined range now starts at the 100 Mt edge of the "large" bin, so rating both rows large is the generous reading; the overlap note stands. NRDC's judgment that lawsuits under §§1401–1402 will not resolve wind barriers before 2028 is consistent with "Lowers, later" for permit certainty.
- **What NRDC adds as critique:** other models hold demand and gas prices fixed across cases, assume administrative barriers ease, and credit regional planning to the bill although Order 1920 already requires it. In NRDC's chart the Order 1920 effect in 2035 is small (about 15 MMT, read by eye from the lines, not a labeled value).
- Not checked: which bill text NRDC modeled.

## Update 2026-12-01 (later): transmission and interconnection rows merged

Decided by Zeke, 2026-12-01. The separate "Transmission" and "Interconnection queues" rows are now one row, "Transmission and interconnection" (§§2101–2106, 2109–2111), rated Lowers, large. The scorecard has 11 rows.

- **Why:** every model figure is for the pair (NRDC about 100 Mt in 2035, RFF 107 Mt in 2041, C2ES 173 Mt in 2035), and the models disagree on attribution (C2ES credits queue reform, Rhodium transmission, NRDC consolidated planning and advanced transmission technologies). Two "large" rows implied more than 200 Mt to a reader who skipped the overlap footnote.
- **Anchor:** the 100–173 Mt range (bound to `nrdc["mt"]` and `c2es["mt"]`) plus Rhodium's interregional build-rate ratio. The 2035 range uses NRDC's favorable case; its unfavorable case is not a with/without-bill comparison (see the section above).
- **What is lost from the graphic:** interconnection as its own line. The detail that §2106 applies only to regions with a Transmission Organization stays in the page notes, with the LBNL queue context.
- **Layout:** the overlap footnote is removed from all three graphics; the compact card's row pitch went from 0.715 to 0.78 to keep 11 rows filling the same space.
- Earlier sections of this file that describe two rows are left as the historical record.
