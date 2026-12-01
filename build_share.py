"""
Build a shareable, reproducible version of the permitting infographic:
  - permitting_provisions.csv  (one row per provision; paste into a sheet/Datawrapper)
  - share/index.html           (web page with the table, copyable CSV, notes, sources)

Row content is imported from infographic.py (GROUPS, anchors), so the graphic,
the CSV and the page never drift apart. Run after editing infographic.py.
"""

import csv
import html
import io
import re

import infographic as ig

SCALE_MEANING = {3: "large (>100 MtCO2/yr)", 2: "moderate (10-100 MtCO2/yr)",
                 1: "small (<10 MtCO2/yr)", 0: "unknown"}
ANCHOR_SOURCE = {
    "Transmission": ("Rhodium Group (Nov. 2, 2026), interregional build rate with the bill vs 2015-24; author ratio",
                     "https://rhg.com/research/baaja-us-energy-system-impacts/"),
    "Data-center cost rules": ("Rhodium Group (Nov. 2, 2026), grid-supplied vs off-grid gas for added data-center load",
                               "https://rhg.com/research/baaja-us-energy-system-impacts/"),
    "Renewables and geothermal": (
        "Columbia CGEP, permitting-timeline tool, real-project replays (Oct. 21, 2026)",
        "https://www.energypolicy.columbia.edu/how-the-senate-permitting-reform-bill-could-impact-energy-project-timelines/"),
    "Limits on future regulation": (
        "Institute for Progress (Nov. 8, 2026); Earthjustice (Nov. 8, 2026); bill text as amended (SA 6883)",
        "https://ifp.org/wp-content/uploads/Project-Certainty-Fixes-in-the-Managers-Amendment.pdf"),
    "NEPA deadlines and lawsuit limits": (
        "Bennon & Wilson (2023), Table 1; emissions weighting: author's preliminary recount of CEQ EIS data",
        "https://github.com/hausfath/permitting-scorecard-2026/blob/main/bw_recount/SUMMARY.md"),
    "Interconnection queues": ("C2ES & Greenline Insights, national modeling brief (Nov. 6, 2026)",
                               "https://www.greenlineinsights.com/s/National-BAAJA-Modeling-Issue-Brief_C2ES_GLI-110626.pdf"),
    "Permit certainty and deadlines": (
        "Clean Air Task Force (Nov. 12, 2026)",
        "https://www.catf.us/2026/11/even-after-managers-amendment-baajas-permitting-certainty-provisions-may-not-prevent-near-term-actions-stop-clean-energy-projects/"),
    "Gas pipeline expansion": ("Rhodium Group (Nov. 2, 2026)",
                               "https://rhg.com/research/baaja-us-energy-system-impacts/"),
    "Onshore oil and gas drilling": (
        "Resources for the Future (Prest, 2024)",
        "https://www.rff.org/publications/issue-briefs/federal-permitting-reform-expand-oil-and-gas-leasing-carbon-emissions/"),
}
NOTES = [
    "Scale ratings are the author's qualitative judgments of how much each provision could change US "
    "emissions. Four models now cover the grid provisions, two of them with pipelines. Rhodium Group finds US "
    f"emissions {ig.A['rhg']['mt'][0]}-{ig.A['rhg']['mt'][2]} Mt lower in {ig.A['rhg']['year']} across its three scenarios "
    f"({ig.A['rhg']['mt'][1]} Mt in the middle one); Resources for the Future finds power-sector CO2 "
    f"{ig.A['rff']['mt']} Mt ({ig.A['rff']['pct']}%) lower in {ig.A['rff']['year']}; C2ES and Greenline Insights find it "
    f"{ig.A['c2es']['mt']} Mt ({ig.A['c2es']['pct']}%) lower in {ig.A['c2es']['year']}; "
    f"NRDC finds it about {ig.A['nrdc']['mt']} Mt lower in {ig.A['nrdc']['year']} in its favorable case. Rhodium, RFF "
    "and C2ES modeled the Sept. 30 text, not the text as passed, and represent permit certainty only as added wind "
    "capacity. No model covers the lawsuit limits. The row sizes remain judgments.",
    "Transmission and interconnection are both rated 'large' (interconnection moved up from 'moderate' on Nov. 30), "
    "but the two overlap and should not be added: modeled together they cut roughly "
    f"{ig.A['nrdc']['mt']}-{ig.A['c2es']['mt']} Mt a year from the power sector. The models disagree on which does the "
    "work. Rhodium reports transmission as its largest effect. In the C2ES model, emissions reductions 'essentially "
    f"disappear without interconnection reform': transmission alone adds under {ig.A['c2es']['no_ix_gw']} GW of wind, "
    f"solar and storage, against {ig.A['c2es']['gw']} GW with queue reform. That split follows from the C2ES baseline, "
    "which caps new clean capacity at historical queue completion rates.",
    "The C2ES figure is an upper-end case for the bill as passed. It assumes queue completion rates in every region "
    "rise toward the rate in Texas, while the revised text limits consolidated interconnection planning (sec. 2106) "
    "to regions with a Transmission Organization; its baseline allows no new transfer capacity between regions; and "
    "up to a fifth of its emissions cut comes from an assumed 15 GW of onshore wind released by permit certainty.",
    f"NRDC's power-sector modeling (Nov. 30) is the most cautious of the four. In its favorable case, with "
    f"assumptions like the other models', power-sector CO2 is about {ig.A['nrdc']['mt']} Mt lower in "
    f"{ig.A['nrdc']['year']}. By 2050 the bill adds {ig.A['nrdc']['bill_2050']} Mt of cuts beyond the "
    f"{ig.A['nrdc']['o1920_2050']} Mt NRDC credits to FERC Order 1920, which already requires regional transmission "
    "planning. Its unfavorable case, with cheaper gas, more data-center demand and wind and solar permits blocked "
    f"through 2028, ends {ig.A['nrdc']['high_2050']} Mt higher in 2050 than a reference without Order 1920. NRDC notes "
    "that those assumptions 'may not be fully attributable to BAAJA' and that it ran no matching case without the "
    "bill, so that figure bounds the outlook rather than measuring the bill's effect. NRDC opposes the bill.",
    f"Context for the interconnection row: about {ig.A['q_clean_share']*100:.0f}% of the {ig.A['q_total']:,} GW waiting "
    f"to connect is solar, wind and storage, and projects built in 2025 waited a median {ig.A['q_months']} months (LBNL).",
    "One analysis finds the opposite sign. Kevin Kircher (Purdue, Nov. 16) estimates domestic energy emissions 120 Mt "
    "a year higher (95% range -129 to +369). It is an energy-accounting exercise rather than a model of the bill's "
    "provisions, and the increase follows from an assumed 5% rise in US fossil fuel production; with no production "
    "effect it finds an 11 Mt decrease. It does raise gaps in the other models: the two power-sector models leave "
    "out methane from oil and gas production, and C2ES uses the same electricity demand with and without the bill. "
    "Those gaps are part of why the "
    "fossil rows are rated on judgment, with two of them 'size unknown'.",
    "Gas pipelines: C2ES finds that added pipeline capacity leaves its power-sector result unchanged, and Rhodium's "
    "economy-wide result stays at or below current policy with pipelines included. The 'likely raises' rating rests "
    "on effects outside the power sector (other gas demand, production methane and exports), which are less well "
    "modeled.",
    "Status: the Senate adopted substitute amendment SA 6883 on Nov. 18 (69-27) and passed the bill, H.R. 2347 as "
    "amended, on Nov. 19 (62-33). The House has not yet voted; if it changes the text, the bill returns to the Senate.",
    "Revised text (substitute amendment SA 6883, Nov. 10, 2026): sec. 1401 now bars interference with a project's "
    "'operation at normal capacity' (was 'full capacity') and adds an exception for actions 'taken pursuant to any "
    "applicable law or regulation' plus a general savings clause. Supporters read the exception as covering new "
    "pollution rules; critics call it too vague to rely on. The consolidated interconnection planning section "
    "(sec. 2106) applies to Transmission Organizations, so not to regions without one. The NEPA remedy limit "
    "(remand only, no vacatur or injunction) is unchanged.",
    "Permit certainty moved from 'moderate' to 'size unknown' on Nov. 15: the Clean Air Task Force concludes the "
    "provisions 'may have little deterrent effect' on the current administration's actions against wind, so the "
    "benefit depends mostly on future administrations. The models are more optimistic by assumption: C2ES lets "
    "about 15 GW of stalled onshore wind proceed, and Rhodium's state-level note lets a few GW of offshore wind finish.",
    "Data-center cost rules (sec. 2107) are a new row. Rhodium finds supplying added data-center load from the grid "
    f"emits {ig.A['rhg']['dc_pct'][0]}-{ig.A['rhg']['dc_pct'][1]}% less than off-grid gas, but the rules raise data centers' "
    "grid costs, which could push some off-grid. That leakage is not modeled.",
    "NEPA row: clean projects outnumber fossil in federal environmental reviews (2.4:1 in Bennon & Wilson's 2010-18 "
    "sample; about 1.5:1 in the author's recount of all CEQ energy EISs). Weighted by emissions in that recount "
    "(preliminary; internally reviewed), fossil projects were larger on a global basis in 2010-17 under most "
    "assumptions, driven by gas pipelines and coal leases. On a US-only basis the comparison is roughly even and "
    "hinges on how much coal new gas pipelines displaced. Reviews finished in 2017-20 leaned heavily fossil; those "
    "finished in 2021-24, which include offshore wind and BLM's Western Solar Plan, leaned clean, though much of that "
    "clean capacity is permitted but unbuilt. Hence 'either way, size unknown'.",
    "Sec. 1401 appears twice. Its protection of issued permits could shield wind and solar, but legal "
    "analysts warn its wording could also hinder future pollution rules for operating facilities.",
    "'Helps' reflects who faces federal obstacles and most NEPA reviews today; neutral provisions can "
    "protect either side under future administrations.",
    "Also in the bill: faster Endangered Species Act consultations and limits on challenges "
    "(secs. 1302-1305), which cut both ways.",
    "Not in this bill (unlike the 2024 Manchin-Barrasso bill): mandatory oil and gas lease sales, coal "
    "leasing, or an LNG-specific export deadline (general permit clocks could still reach DOE). The July "
    "2025 budget law already mandated oil, gas and coal leasing; DOE lifted the LNG export pause in Jan. 2025.",
]
SOURCES = [
    ("Bill text as amended (substitute amendment SA 6883, Congressional Record, Nov. 10, 2026)",
     "https://www.govinfo.gov/content/pkg/CREC-2026-11-10/pdf/CREC-2026-11-10-pt1-PgS5471-13.pdf"),
    ("Bill text as introduced (S. 5653, Sept. 30, 2026)",
     "https://www.govinfo.gov/content/pkg/BILLS-119s5653is/html/BILLS-119s5653is.htm"),
    ("Rhodium Group, Estimating the US energy system impacts of BAAJA (Nov. 2, 2026)",
     "https://rhg.com/research/baaja-us-energy-system-impacts/"),
    ("Resources for the Future, Projected effects of BAAJA on the power sector (Oct. 29, 2026)",
     "https://www.rff.org/publications/issue-briefs/projected-effects-of-the-bipartisan-american-affordability-and-jobs-act-on-the-power-sector/"),
    ("Clean Air Task Force, permitting certainty after the manager's amendment (Nov. 12, 2026)",
     "https://www.catf.us/2026/11/even-after-managers-amendment-baajas-permitting-certainty-provisions-may-not-prevent-near-term-actions-stop-clean-energy-projects/"),
    ("Institute for Progress, Project certainty fixes in the manager's amendment (Nov. 8, 2026)",
     "https://ifp.org/wp-content/uploads/Project-Certainty-Fixes-in-the-Managers-Amendment.pdf"),
    ("Earthjustice, takeaways on the manager's amendment (Nov. 8, 2026)",
     "https://earthjustice.org/document/baaja-updated-managers-amendment-analysis"),
    ("C2ES & Greenline Insights, National grid and economic impacts of BAAJA (Nov. 6, 2026)",
     "https://www.greenlineinsights.com/s/National-BAAJA-Modeling-Issue-Brief_C2ES_GLI-110626.pdf"),
    ("NRDC, BAAJA electric sector modeling (Nov. 30, 2026)",
     "https://www.nrdc.org/media/baaja-electric-sector-modeling"),
    ("Rhodium Group, The impact of permitting reform on state-level residential electricity prices and bills (Nov. 12, 2026)",
     "https://rhg.com/wp-content/uploads/2026/11/The-Impact-of-Permitting-Reform-on-State-level-Residential-Electricity-Prices-and-Bills.pdf"),
    ("Kevin Kircher, Potential impacts of BAAJA on United States energy systems (Nov. 16, 2026 version)",
     "https://kevinjkircher.com/wp-content/uploads/2026/11/BAAJA-potential-impacts.pdf"),
    ("US Senate roll call votes 267 (substitute amendment) and 270 (passage), Nov. 18-19, 2026",
     "https://www.senate.gov/legislative/LIS/roll_call_votes/vote1192/vote_119_2_00270.htm"),
    ("Bennon & Wilson, NEPA litigation over large energy and transport projects (ELR, 2023)",
     "https://www.elr.info/sites/default/files/files-general/53.10836.pdf"),
    ("CEQ, Environmental Impact Statement Timelines database (2010-2017 and 2010-2024 editions)",
     "https://ceq.doe.gov/nepa-practice/eis-timelines.html"),
    ("Columbia CGEP, How the Senate permitting reform bill could impact energy project timelines (Oct. 21, 2026)",
     "https://www.energypolicy.columbia.edu/how-the-senate-permitting-reform-bill-could-impact-energy-project-timelines/"),
    ("Author's preliminary emissions-weighted recount of energy EISs (code and data)",
     "https://github.com/hausfath/permitting-scorecard-2026/tree/main/bw_recount"),
    ("LBNL, Queued Up: 2026 edition (interconnection queues)", "https://emp.lbl.gov/publications/queued-2026-edition-characteristics"),
    ("Resources for the Future, federal leasing and global emissions (2024)",
     "https://www.rff.org/publications/issue-briefs/federal-permitting-reform-expand-oil-and-gas-leasing-carbon-emissions/"),
    ("NRDC, Assessment of BAAJA (Oct. 19, 2026)",
     "https://www.nrdc.org/media/nrdc-assessment-baaja-2026-permitting-transmission-bill"),
    ("Eric Biber, A major problem with \"permit certainty\" (Legal Planet, Oct. 16, 2026)",
     "https://legal-planet.org/2026/10/16/a-major-problem-with-permit-certainty/"),
]
CREDIT = "Zeke Hausfather, The Climate Brink"


def plain(s):
    """Strip matplotlib mathtext and line breaks for text output."""
    s = re.sub(r"\s+", " ", s.replace("CO$_2$", "CO₂"))
    s = re.sub(r"-\s+", "-", s) if "water-\n" in s else s
    return s.replace("water- quality", "water-quality").strip()


def rows():
    out = []
    for group, rs in ig.GROUPS:
        for r in rs:
            src, url = ANCHOR_SOURCE.get(r["name"], ("", ""))
            out.append({
                "group": group,
                "provision": r["name"],
                "bill_sections": r["sec"],
                "what_it_does": plain(r["what"]),
                "helps": ig.LEAN[r["lean"]][1].title(),
                "emissions_direction": r["dlab"],
                "emissions_scale": SCALE_MEANING[r["scale"]],
                "context_anchor": plain(r["anchor"]) if r["anchor"] else "",
                "anchor_source": src,
                "anchor_source_url": url,
            })
    return out


def write_csv(data, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0].keys()))
        w.writeheader(); w.writerows(data)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(data[0].keys()))
    w.writeheader(); w.writerows(data)
    return buf.getvalue()


def chip(helps):
    return f'<span class="chip chip-{helps.lower()}">{helps.upper()}</span>'


def em_cell(r):
    d = r["emissions_direction"]
    cls = "down" if d.startswith("Lowers") else ("up" if ("aise" in d) else "both")
    arrow = {"down": "↓", "up": "↑", "both": "↕"}[cls]
    n = {"large": 3, "moderate": 2, "small": 1}.get(r["emissions_scale"].split(" ")[0], 0)
    dots = "".join(f'<span class="dot{" on" if i < n else ""}"></span>' for i in range(3)) if n else ""
    scale = r["emissions_scale"].split(" (")[0]
    return (f'<div class="em em-{cls}"><strong>{arrow} {html.escape(d)}</strong>'
            f'<span class="scale">{dots}<span>{html.escape(scale)}</span></span></div>')


def build_html(data, csv_text):
    body_rows = []
    group = None
    for r in data:
        if r["group"] != group:
            group = r["group"]
            body_rows.append(f'<tr class="grp"><th colspan="4" scope="colgroup">{html.escape(group)}</th></tr>')
        anchor = ""
        if r["context_anchor"]:
            src = (f' <a href="{r["anchor_source_url"]}" target="_blank" rel="noopener">'
                   f'source</a>') if r["anchor_source_url"] else ""
            anchor = f'<p class="anchor">→ {html.escape(r["context_anchor"])}{src}</p>'
        body_rows.append(
            "<tr>"
            f'<td class="prov"><strong>{html.escape(r["provision"])}</strong>'
            f'<span class="sec">{html.escape(r["bill_sections"])}</span></td>'
            f'<td class="what"><p>{html.escape(r["what_it_does"])}</p>{anchor}</td>'
            f'<td class="helps">{chip(r["helps"])}</td>'
            f'<td>{em_cell(r)}</td>'
            "</tr>")
    notes = "".join(f"<li>{html.escape(n)}</li>" for n in NOTES)
    sources = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>'
                      for t, u in SOURCES)
    from PIL import Image
    img_w, img_h = Image.open("permitting_infographic_social.png").size
    return TEMPLATE.format(img_w=img_w, img_h=img_h, rows="\n".join(body_rows), notes=notes, sources=sources,
                           csv=html.escape(csv_text), credit=html.escape(CREDIT))


TEMPLATE = """<title>Senate Permitting Deal Scorecard</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:ital,wght@0,400;0,600;0,700;1,400&display=swap">
<style>
/* Layout: one reading column (~72ch) with a full-width scorecard table; notes and data below. */
:root {{
  --bg: #fbfbf9; --panel: #f0efeb; --ink: #1a1a19; --ink2: #4f4c48; --ink3: #6f6c67;
  --rule: #e2e0da; --clean: #2a78d6; --fossil: #d03b3b; --both: #6f6d68; --on-chip: #ffffff;
  --sans: "IBM Plex Sans", "Helvetica Neue", Arial, sans-serif;
  --mono: "IBM Plex Mono", ui-monospace, Menlo, monospace;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #171716; --panel: #232321; --ink: #f3f2ee; --ink2: #c9c6be; --ink3: #9d9a92;
  --rule: #35342f; --clean: #4b93e8; --fossil: #e26464; --both: #8d8a83; --on-chip: #0f0f0e; color-scheme: dark }} }}
:root[data-theme="dark"] {{
  --bg: #171716; --panel: #232321; --ink: #f3f2ee; --ink2: #c9c6be; --ink3: #9d9a92;
  --rule: #35342f; --clean: #4b93e8; --fossil: #e26464; --both: #8d8a83; --on-chip: #0f0f0e; color-scheme: dark }}
body {{ background: var(--bg); color: var(--ink); font: 16px/1.5 var(--sans); }}
.wrap {{ max-width: 1040px; margin: 0 auto; padding-inline: 20px; padding-block: 40px 56px; display: grid; gap: 28px; }}
header {{ display: grid; gap: 8px; }}
.wrap > * {{ min-width: 0; }}
h1 {{ font-size: clamp(1.7rem, 4vw, 2.4rem); line-height: 1.15; margin: 0; text-wrap: balance; }}
.dek {{ font-size: 1.15rem; color: var(--ink2); margin: 0; max-width: 68ch; }}
.meta {{ font-size: .9rem; color: var(--ink3); margin: 0; }}
.key {{ display: flex; flex-wrap: wrap; gap: 10px 22px; align-items: center; font-size: .92rem; color: var(--ink2); }}
.key b {{ color: var(--ink); }}
.tablebox {{ overflow-x: auto; border-top: 2px solid var(--ink3); }}
table {{ width: 100%; min-width: 760px; border-collapse: collapse; }}
thead th {{ text-align: left; font-size: .75rem; letter-spacing: .08em; text-transform: uppercase; color: var(--ink3); padding: 10px 12px 8px; }}
tr.grp th {{ text-align: left; font-size: .8rem; letter-spacing: .08em; text-transform: uppercase; color: var(--ink2); padding: 22px 12px 6px; }}
td {{ vertical-align: top; padding: 12px; border-bottom: 1px solid var(--rule); }}
td.prov {{ width: 26%; }}
td.prov strong {{ display: block; font-size: 1.05rem; line-height: 1.3; }}
.sec {{ font-family: var(--mono); font-size: .8rem; color: var(--ink3); }}
td.what p {{ margin: 0; color: var(--ink2); }}
p.anchor {{ margin-top: 6px !important; color: var(--ink) !important; font-style: italic; font-size: .93rem; }}
p.anchor a {{ font-style: normal; color: var(--ink3); }}
td.helps {{ width: 90px; }}
.chip {{ display: inline-block; padding: 3px 10px; border-radius: 6px; color: var(--on-chip); font-weight: 700; font-size: .78rem; letter-spacing: .04em; }}
.chip-clean {{ background: var(--clean); }} .chip-fossil {{ background: var(--fossil); }} .chip-both {{ background: var(--both); }}
.em {{ display: grid; gap: 4px; min-width: 170px; }}
.scale {{ display: flex; align-items: center; gap: 5px; color: var(--ink2); font-size: .92rem; }}
.scale > span:last-child {{ margin-left: 6px; }}
.dot {{ width: 12px; height: 12px; border-radius: 50%; border: 2px solid currentColor; box-sizing: border-box; }}
.dot.on {{ background: currentColor; }}
.em-down .scale .dot {{ color: var(--clean); }} .em-up .scale .dot {{ color: var(--fossil); }} .em-both .scale .dot {{ color: var(--both); }}
section h2 {{ font-size: 1.15rem; margin: 0 0 8px; }}
section ul {{ margin: 0; padding-left: 1.2em; display: grid; gap: 6px; color: var(--ink2); max-width: 80ch; }}
a {{ color: var(--clean); }}
a:focus-visible, button:focus-visible, textarea:focus-visible {{ outline: 3px solid var(--clean); outline-offset: 2px; }}
.data {{ background: var(--panel); border-radius: 10px; padding: 18px; display: grid; gap: 10px; }}
.data p {{ margin: 0; color: var(--ink2); }}
.data .row {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }}
button, .btn {{ display: inline-block; text-decoration: none; font: 600 .95rem var(--sans); padding: 8px 14px; border-radius: 8px; border: 1px solid var(--ink3); background: var(--bg); color: var(--ink); cursor: pointer; }}
#status {{ font-size: .9rem; color: var(--ink3); }}
textarea {{ width: 100%; box-sizing: border-box; min-height: 180px; font: .8rem/1.45 var(--mono); color: var(--ink); background: var(--bg); border: 1px solid var(--rule); border-radius: 8px; padding: 10px; resize: vertical; }}
footer {{ font-size: .9rem; color: var(--ink3); }}
@media (max-width: 640px) {{
  .tablebox {{ overflow-x: visible; }}
  table {{ min-width: 0; }}
  thead {{ display: none; }}
  tbody, tr, td, tr.grp th {{ display: block; }}
  tr.grp th {{ padding: 20px 0 4px; }}
  tbody tr:not(.grp) {{ border-bottom: 1px solid var(--rule); padding: 12px 0; }}
  td {{ border-bottom: none; padding: 3px 0; }}
  td.prov, td.helps {{ width: auto; }}
  td.helps, tbody tr:not(.grp) td:last-child {{ display: inline-block; vertical-align: top; margin-top: 6px; }}
  td.helps {{ margin-right: 16px; }}
  .em {{ min-width: 0; }}
}}
.fig img {{ display: block; width: 100%; max-width: 640px; height: auto; border: 1px solid var(--rule); border-radius: 8px; }}
</style>

<div class="wrap">
  <header>
    <h1>What's in the Senate permitting bill, and what it could mean for US emissions</h1>
    <p class="dek">A provision-by-provision scorecard of the Bipartisan American Affordability and Jobs Act of 2026: who each part helps today, and the likely direction and rough scale of its effect on US emissions.</p>
    <p class="meta">As passed by the Senate, Nov. 19, 2026 · Updated Dec. 1, 2026 · Analysis by {credit}</p>
  </header>

  <div class="key" aria-label="Emissions scale key">
    <b>Emissions scale (author judgment):</b>
    <span>small &lt;10</span><span>moderate 10–100</span><span>large &gt;100 MtCO₂/yr</span>
    <span>Dots are blue if a provision lowers emissions, red if it raises them, gray if either way.</span>
  </div>

  <div class="tablebox">
    <table>
      <thead><tr><th scope="col">Provision</th><th scope="col">What it does</th><th scope="col">Helps</th><th scope="col">Emissions</th></tr></thead>
      <tbody>
{rows}
      </tbody>
    </table>
  </div>

  <section>
    <h2>Notes</h2>
    <ul>{notes}</ul>
  </section>

  <section class="data" aria-labelledby="data-h">
    <h2 id="data-h">Reuse the data</h2>
    <p>The same table as CSV, one row per provision. Paste it into a spreadsheet or Datawrapper. Please credit {credit}.</p>
    <div class="row"><button id="copy" type="button">Copy CSV</button><span id="status" role="status"></span></div>
    <textarea id="csv" readonly aria-label="CSV data">{csv}</textarea>
  </section>

  <section class="fig">
    <h2>The graphic</h2>
    <img src="permitting_infographic_social.png" width="{img_w}" height="{img_h}" loading="lazy" alt="Scorecard graphic of the Senate permitting bill: provisions grouped as mostly helping clean energy, cutting both ways, or mostly helping fossil fuels, each with its likely emissions direction and scale, matching the table above.">
  </section>

  <section>
    <h2>Sources</h2>
    <ul>{sources}</ul>
  </section>

  <footer>Ratings are qualitative and reflect the bill as passed by the Senate on Nov. 19, 2026; they may change if the House amends it.</footer>
</div>

<script>
(function () {{
  var btn = document.getElementById('copy'), ta = document.getElementById('csv'), st = document.getElementById('status');
  btn.addEventListener('click', function () {{
    function fallback() {{ ta.focus(); ta.select(); st.textContent = 'Selected. Press Ctrl+C or Cmd+C to copy.'; }}
    try {{
      navigator.clipboard.writeText(ta.value).then(function () {{ st.textContent = 'Copied to clipboard.'; }}, fallback);
    }} catch (e) {{ fallback(); }}
  }});
}})();
</script>
"""


SITE_URL = "https://hausfath.github.io/permitting-scorecard-2026/"
DATA_ARTIFACT = """  <section class="data" aria-labelledby="data-h">
    <h2 id="data-h">Reuse the data</h2>
    <p>The same table as CSV, one row per provision. Paste it into a spreadsheet or Datawrapper. Please credit {credit}.</p>
    <div class="row"><button id="copy" type="button">Copy CSV</button><span id="status" role="status"></span></div>
    <textarea id="csv" readonly aria-label="CSV data">{csv}</textarea>
  </section>"""
DATA_SITE = """  <section class="data" aria-labelledby="data-h">
    <h2 id="data-h">Data</h2>
    <p>The same table as a CSV file, one row per provision. Please credit {credit}.</p>
    <div class="row"><a class="btn" href="permitting_provisions.csv" download>Download CSV</a></div>
  </section>"""


def build_site(data, csv_text):
    """Standalone page for GitHub Pages: full document, CSV download link, no script."""
    page = build_html(data, csv_text)
    art = DATA_ARTIFACT.format(credit=html.escape(CREDIT), csv=html.escape(csv_text))
    assert art in page, "data block not found"
    page = page.replace(art, DATA_SITE.format(credit=html.escape(CREDIT)))
    page = page[:page.index("<script>")].rstrip() + "\n"
    title_end = page.index("</title>") + len("</title>")
    title = page[:title_end]
    rest = page[title_end:]
    desc = ("Provision-by-provision scorecard of the 2026 Senate permitting bill: who each part helps "
            "and its likely effect on US emissions. By " + CREDIT + ".")
    head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{title}
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="What's in the Senate permitting bill">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:image" content="{SITE_URL}permitting_infographic_social.png">
<meta name="twitter:card" content="summary_large_image">
"""
    style_end = rest.index("</style>") + len("</style>")
    head_rest, body = rest[:style_end], rest[style_end:]
    head_rest = head_rest.replace("body {{", "body {{").replace(
        "body { background: var(--bg);", "body { margin: 0; background: var(--bg);")
    return head + head_rest + "\n</head>\n<body>" + body + "</body>\n</html>\n"


if __name__ == "__main__":
    import os
    data = rows()
    csv_text = write_csv(data, "permitting_provisions.csv")
    os.makedirs("share", exist_ok=True)
    import shutil
    shutil.copy("permitting_infographic_social.png", "share/permitting_infographic_social.png")
    shutil.copy("permitting_infographic_compact.png", "share/permitting_infographic_compact.png")
    with open("share/index.html", "w", encoding="utf-8") as f:
        f.write(build_html(data, csv_text))
    with open("index.html", "w", encoding="utf-8") as f:   # GitHub Pages site root
        f.write(build_site(data, csv_text))
    print(f"wrote permitting_provisions.csv ({len(data)} rows), share/index.html, index.html")
    for d in data:
        print(" -", d["provision"], "|", d["helps"], "|", d["emissions_direction"], "|", d["context_anchor"][:70])
