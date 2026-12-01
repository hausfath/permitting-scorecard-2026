"""
Infographic: main provisions of the Bipartisan American Affordability and Jobs
Act of 2026 (substitute amendment SA 6883, as passed by the Senate on Nov 19
2026) and their likely
emissions direction.

This is a qualitative table, not a data chart. "Helps" and "scale" are author
judgments documented in METHODS.md; the only numbers shown are anchors that are
computed in anchors() below or quoted from a cited source.

Color: diverging blue (clean-leaning) / red (fossil-leaning) with a neutral
gray midpoint ("both"). Poles validated with the dataviz validator (CVD dE 23.8,
normal 31.6, both >= 3:1 on surface). Every chip carries a text label, so lean
is never encoded by color alone.

Designed standalone (no reference to an accompanying post). Body text is sized
at roughly 2% of image width so it stays legible when opened on a phone.

Outputs (1800 px wide): permitting_infographic.png (full table with the "Not in
this bill" box), permitting_infographic_social.png (full table without it) and
permitting_infographic_compact.png (4:5 summary card, one line per provision,
for the blog post and social media).
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

SURFACE = "#fcfcfb"
INK, INK2, INK3 = "#1a1a19", "#4f4c48", "#6f6c67"
RULE = "#e4e2dd"
LEAN = {  # color, chip label
    "clean":  ("#2a78d6", "CLEAN"),
    "both":   ("#6f6d68", "BOTH"),
    "fossil": ("#d03b3b", "FOSSIL"),
}
ARROW = {"down": "↓", "up": "↑", "depends": "↕"}
# Emissions pips colored by direction (not by who benefits): lowers = blue,
# raises = red, either way = gray. Text labels carry the meaning too.
EM_COL = {"down": LEAN["clean"][0], "up": LEAN["fossil"][0], "depends": LEAN["both"][0]}
SCALE = {3: "large", 2: "moderate", 1: "small", 0: "unknown"}

MER = (0.35, 0.50)   # ASSUMED marginal emission rate displaced, tCO2/MWh
OW_CF = (0.40, 0.45)  # ASSUMED offshore wind capacity factor


def anchors():
    """Numbers shown on the graphic (or in the post), computed here."""
    # Wind/solar capacity canceled or at material risk from federal actions:
    # 57.2 GW, Charles River Associates report cited in Renew Northeast v. DOI
    # (D. Mass., PI of Apr 21 2026), per Utility Dive. Includes some offshore.
    ws_gw = 57.2
    ws_cf = (0.25, 0.35)       # ASSUMED blended solar/wind capacity factor
    ws_twh = [ws_gw * c * 8.76 for c in ws_cf]
    ws_mt = (ws_twh[0] * MER[0], ws_twh[1] * MER[1])
    # Five offshore wind projects paused Dec 22 2025 (nameplate GW); used in post.
    ow = {"CVOW": 2.6, "Sunrise": 0.924, "Vineyard 1": 0.806,
          "Revolution": 0.704, "Empire 1": 0.81}
    ow_gw = sum(ow.values())
    ow_twh = [ow_gw * c * 8.76 for c in OW_CF]
    ow_mt = (ow_twh[0] * MER[0], ow_twh[1] * MER[1])
    # Gas pipeline: 1 Bcf/d fully utilized, EIA 53.06 kg CO2/MMBtu, 1.036 MMBtu/Mcf
    mt_per_bcfd = 1e6 * 53.06 * 1.036 * 365 / 1e9
    # Interconnection queue, end of 2025 (LBNL Queued Up 2026 edition), GW active.
    q = {"solar": 773, "storage": 749, "wind": 220, "gas": 253}
    q_total = 2061                     # LBNL total active capacity (generation + storage)
    q_clean_share = (q["solar"] + q["storage"] + q["wind"]) / q_total
    q_gas_share = q["gas"] / q_total
    q_median_months = 61               # median request-to-operation, projects built in 2025
    # C2ES / Greenline Insights national brief (Nov 6 2026): GenX, contiguous US, 2035,
    # power sector, Sept 30 text. Central Reform (queue reform + interregional transmission
    # + ~15 GW onshore wind under project certainty) vs BAU (clean build capped at historical
    # queue completion rates; no new interregional transfer capacity). gw: added wind, solar
    # and storage. no_ix_gw: the same with completion rates held at historical levels
    # ("under 15 GW"), where emissions reductions "essentially disappear".
    # Supersedes the four-region memo of 9/29/26 (71 Mt, 9%).
    c2es = {"mt": 173, "pct": 13, "year": 2035, "gw": 170, "no_ix_gw": 15}
    # Columbia CGEP timeline tool (Oct 21 2026), real-project replays: median months sooner
    # to the federal decision under the bill's caps (25 solar EISs, 10 wind EISs, 2010-2024).
    # Recomputed from their real_project_replays table: matches (0.7, 1.3).
    cgep = {"solar": 0.7, "wind": 1.3, "n_solar": 25, "n_wind": 10}
    # Rhodium Group (Nov 2 2026), RHG-NEMS, Sept 30 text: interregional transmission,
    # interconnection, interregional gas pipelines, ratepayer provisions. Economy-wide
    # GHG vs current policy in 2040 (low / mid / high emissions scenarios), MMT CO2e.
    # tx: interregional build rate, TW-mi/yr 2026-40 with the bill; tx_hist: 2015-24.
    # pipe_pct: pipeline build pace vs 2015-24 in the mid and high cases (text, p. 9).
    # dc_pct: grid-supplied vs off-grid-gas emissions for incremental data-center load.
    rhg = {"mt": (5, 107, 148), "year": 2040, "tx": (1.9, 2.6), "tx_hist": 0.7,
           "pipe_pct": (12, 34), "lng_pct": (8, 15), "dc_pct": (31, 90)}
    rhg["tx_x"] = tuple(t / rhg["tx_hist"] for t in rhg["tx"])
    # RFF (Rennert & Bergman, Oct 29 2026), ReEDS, power sector only, vs baseline in 2041.
    rff = {"mt": 107, "pct": 6, "year": 2041}
    # NRDC backgrounder (Nov 30 2026), power sector only; model not named, no methods appendix.
    # mt: Low Emissions with BAAJA vs Reference in 2035 ("about 100 MMT lower", text).
    # 2050 table, all vs a reference WITHOUT FERC Order 1920: Reference -75, Low -108, High +90,
    # so the bill adds 33 in the low case. The high case has no matching no-bill run.
    nrdc = {"mt": 100, "year": 2035, "o1920_2050": 75, "low_2050": 108, "high_2050": 90}
    nrdc["bill_2050"] = nrdc["low_2050"] - nrdc["o1920_2050"]
    return {"rhg": rhg, "rff": rff, "c2es": c2es, "nrdc": nrdc, "cgep": cgep, "q_total": q_total, "q_clean_share": q_clean_share, "q_gas_share": q_gas_share,
            "q_months": q_median_months, "ws_gw": ws_gw, "ws_mt": ws_mt, "ow_gw": ow_gw, "ow_mt": ow_mt,
            "pipe_mt": mt_per_bcfd}




A = anchors()
CO2 = "CO$_2$"
LO, HI = A["ws_mt"]      # 57 GW at-stake range: METHODS and page notes only
OLO, OHI = A["ow_mt"]    # shown on graphic

GROUPS = [
    ("Mostly helps clean energy", [
        dict(name="Transmission", sec="§§2101–2105, 2109",
             what="FERC backstop siting without a DOE corridor; interregional planning",
             lean="clean", dir="down", dlab="Lowers", scale=3,
             short="Federal backstop siting; interregional planning",
             anchor=f"Modeled long-distance build rate rises to {A['rhg']['tx_x'][0]:.1f}–{A['rhg']['tx_x'][1]:.1f}x "
                    f"the 2015–24 pace, the largest effect in Rhodium’s model"),
        dict(name="Interconnection queues", sec="§§2106, 2110, 2111",
             what="Planned zones with fixed connection costs in organized grid regions;\n"
                  "faster, automated studies",
             short="Planned connection zones; faster studies",
             lean="clean", dir="down", dlab="Lowers", scale=3,
             anchor=f"Power-sector emissions {A['c2es']['mt']} Mt ({A['c2es']['pct']}%) lower in {A['c2es']['year']} in C2ES’s national model;\n"
                    f"   nearly all of the cut depends on queue reform"),
        dict(name="Renewables and geothermal", sec="§§2213–2214, 2221–2228",
             what="Faster decisions on public land; annual geothermal lease sales",
             short="Faster public-land decisions; geothermal leasing",
             lean="clean", dir="down", dlab="Lowers", scale=1,
             anchor=f"Replayed under the bill, past solar and wind EISs finish a median "
                    f"{A['cgep']['solar']}–{A['cgep']['wind']} months sooner (Columbia CGEP)"),
        dict(name="Historic-preservation reviews", sec="§2301",
             what="Visual impacts on historic sites mostly no longer count as ‘adverse’",
             short="Visual impacts mostly no longer count",
             lean="clean", dir="down", dlab="Lowers", scale=1, anchor=None),
        dict(name="Offshore wind leasing", sec="§§2251–2252",
             what="Looser ‘interference with other uses’ test; preferred cable routes",
             short="Looser leasing test; preferred cable routes",
             lean="clean", dir="down", dlab="Lowers", scale=1, anchor=None),
    ]),
    ("Cuts both ways", [
        dict(name="NEPA deadlines and lawsuit limits", sec="§§1106, 1110, 2201",
             what="Tighter review deadlines; 150 days to sue; courts can’t cancel permits",
             short="Tighter deadlines; courts can’t cancel permits",
             lean="both", dir="depends", dlab="Either way", scale=0,
             anchor="Clean outnumbered fossil 2.4:1 in 2010–18 EISs (Bennon & Wilson); "
                    "by global emissions, fossil was larger"),
        dict(name="Permit certainty and deadlines", sec="§§1401, 1402(c), 1403",
             what="Protects issued permits; forces decisions on stalled non-NEPA permits",
             short="Protects issued permits; forces decisions",
             lean="both", dir="down", dlab="Lowers, later", scale=0,
             anchor="Unlikely to stop current actions against wind (CATF); "
                    "mostly binds future administrations"),
        dict(name="Damages for permit discrimination", sec="§1402",
             what="Damages if agencies deny or delay a project type in bad faith,\n"
                  "measured against a 10-year baseline",
             short="Damages for bad-faith denials or delays",
             lean="both", dir="depends", dlab="Either way", scale=0, anchor=None),
        dict(name="Data-center cost rules", sec="§§2107, 2114, 2117",
             what="Data centers must pay the full cost of grid service and upgrades built for them",
             short="Data centers pay their full grid costs",
             lean="both", dir="depends", dlab="Either way", scale=0,
             anchor=f"Grid power for new data centers emits {A['rhg']['dc_pct'][0]}–{A['rhg']['dc_pct'][1]}% less than "
                    "off-grid gas, but\n   higher costs could push them off-grid (Rhodium)"),
    ]),
    ("Mostly helps fossil fuels", [
        dict(name="Gas pipeline expansion", sec="§§2102(b), 1202, 1204",
             what="Looping and compression in existing corridors skip NEPA; state water-\n"
                  "quality vetoes narrowed, federal wetland permits eased (helps power lines too)",
             short="Expansions skip review; state vetoes narrowed",
             lean="fossil", dir="up", dlab="Likely raises", scale=2,
             anchor=f"Modeled long-distance pipeline building runs {A['rhg']['pipe_pct'][0]}–{A['rhg']['pipe_pct'][1]}% above its 2015–24 pace\n"
                    f"   in mid and high cases; LNG exports rise {A['rhg']['lng_pct'][0]}–{A['rhg']['lng_pct'][1]}% (Rhodium)"),
        dict(name="Onshore oil and gas drilling", sec="§§2211, 2229",
             what="No federal permit for many private-land wells; broader NEPA exemptions",
             short="Fewer federal permits for private-land wells",
             lean="fossil", dir="up", dlab="Raises", scale=1,
             anchor="Output is set mostly by prices; ~57% of added federal oil displaces "
                    "production elsewhere (RFF)"),
        dict(name="Limits on future regulation", sec="§1401",
             what="Bars agency actions that ‘interfere with’ permitted projects’ ‘operation at\n"
                  "normal capacity’, except those under ‘any applicable law or regulation’",
             short="Bars actions that ‘interfere with’ permitted projects",
             lean="fossil", dir="up", dlab="Could raise", scale=0,
             anchor="Supporters say the new exception covers new pollution rules (IFP); "
                    "critics call it\n   too vague to rely on (Earthjustice)"),
    ]),
]

# ---------------------------------------------------------------- layout
plt.rcParams["font.family"] = ["Arial", "DejaVu Sans"]  # DejaVu supplies arrows
W = 12
LINE = 0.3                      # height of one extra description line
ROW_BASE, ANCHOR_ADD, GROUP_H = 1.06, 0.36, 0.66


def row_h(r):
    a = (ANCHOR_ADD + 0.27 * r["anchor"].count("\n")) if r["anchor"] else 0
    return ROW_BASE + LINE * r["what"].count("\n") + a


BOX_H = 1.72   # "Not in this bill" box incl. gap above

def render(show_box, out):
    H = 3.65 + len(GROUPS) * GROUP_H + sum(row_h(r) for _, rs in GROUPS for r in rs) + 3.94 - (0 if show_box else BOX_H)

    fig = plt.figure(figsize=(W, H), dpi=150)
    fig.patch.set_facecolor(SURFACE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    renderer = fig.canvas.get_renderer()

    L, R = 0.5, W - 0.5
    X_LEAN, X_EM = 8.55, 9.55


    def pips(x, yc, n, color, r=0.1, gap=0.3):
        for i in range(3):
            ax.add_patch(Circle((x + i * gap, yc), r,
                                facecolor=color if i < n else SURFACE,
                                edgecolor=color, lw=1.8))


    def text_right_edge(t):
        bb = t.get_window_extent(renderer=renderer)
        return ax.transData.inverted().transform((bb.x1, bb.y0))[0]


    y = H - 0.5
    ax.text(L, y, "What’s in the Senate permitting bill", fontsize=30,
            fontweight="bold", color=INK, va="top")
    y -= 0.68
    ax.text(L, y, "…and what it could mean for US emissions", fontsize=21,
            color=INK2, va="top")
    y -= 0.58
    ax.text(L, y, "Bipartisan American Affordability and Jobs Act of 2026 "
            "(as passed by the Senate, Nov. 19, 2026) · updated Dec. 1, 2026", fontsize=14, color=INK3, va="top")

    # scale key
    y -= 0.78
    t = ax.text(L, y, "Emissions scale (author judgment):", fontsize=14, color=INK2,
                va="center", fontweight="bold")
    kx = text_right_edge(t) + 0.3
    for n, lab in [(1, "small <10"), (2, "moderate 10–100"),
                   (3, f"large >100 Mt{CO2}/yr")]:
        pips(kx, y, n, INK, r=0.075, gap=0.22)
        t = ax.text(kx + 0.7, y, lab, fontsize=14, color=INK2, va="center")
        kx = text_right_edge(t) + 0.35

    # column headers
    y -= 0.62
    for x, lab, ha in [(L, "PROVISION", "left"), (X_LEAN, "HELPS", "center"),
                       (X_EM, "EMISSIONS", "left")]:
        ax.text(x, y, lab, fontsize=12.5, color=INK3, fontweight="bold",
                va="center", ha=ha)
    y -= 0.24
    ax.plot([L, R], [y, y], color=INK3, lw=1.3)

    for gname, rows in GROUPS:
        y -= GROUP_H
        ax.text(L, y + 0.24, gname.upper(), fontsize=14, fontweight="bold",
                color=INK2, va="center")
        for r in rows:
            h = row_h(r)
            top = y - 0.04
            col, chip = LEAN[r["lean"]]
            t = ax.text(L, top, r["name"], fontsize=20, fontweight="bold",
                        color=INK, va="top")
            ax.text(text_right_edge(t) + 0.15, top - 0.06, r["sec"], fontsize=13,
                    color=INK3, va="top")
            ax.text(L, top - 0.44, r["what"], fontsize=16, color=INK2,
                    va="top", linespacing=1.3)
            if r["anchor"]:
                ya = top - 0.84 - LINE * r["what"].count("\n")
                ax.text(L, ya, "→ " + r["anchor"], fontsize=14,
                        color=INK, va="top", fontstyle="italic")
            yc = top - 0.22
            ax.add_patch(FancyBboxPatch((X_LEAN - 0.5, yc - 0.19), 1.0, 0.38,
                                        boxstyle="round,pad=0,rounding_size=0.09",
                                        facecolor=col, edgecolor="none"))
            ax.text(X_LEAN, yc, chip, fontsize=14, fontweight="bold",
                    color="white", ha="center", va="center")
            ax.text(X_EM, yc, f"{ARROW[r['dir']]} {r['dlab']}", fontsize=16,
                    color=INK, va="center", fontweight="bold")
            if r["scale"]:
                pips(X_EM + 0.12, yc - 0.46, r["scale"], EM_COL[r["dir"]])
                ax.text(X_EM + 0.98, yc - 0.46, SCALE[r["scale"]], fontsize=15,
                        color=INK2, va="center")
            else:
                ax.text(X_EM, yc - 0.46, "size unknown", fontsize=15,
                        color=INK2, va="center", fontstyle="italic")
            y -= h
            ax.plot([L, R], [y + 0.06, y + 0.06], color=RULE, lw=1.1)

    # not-in-bill box (omitted in the social version)
    if show_box:
        y -= 0.3
        bh = 1.42
        ax.add_patch(FancyBboxPatch((L, y - bh), R - L, bh,
                                    boxstyle="round,pad=0,rounding_size=0.12",
                                    facecolor="#f0efec", edgecolor="none"))
        ax.text(L + 0.25, y - 0.22, "Not in this bill (unlike the 2024 Manchin–Barrasso bill):",
                fontsize=16, fontweight="bold", color=INK, va="top")
        ax.text(L + 0.25, y - 0.64,
                "mandatory oil and gas lease sales, coal leasing, or an LNG-specific export deadline\n"
                "(general permit clocks could still reach DOE). The July 2025 budget law already "
                "mandated\noil, gas and coal leasing; DOE lifted the LNG export pause in Jan. 2025.",
                fontsize=15, color=INK2, va="top", linespacing=1.3)

    # footer
    foot = [
        "Also: faster Endangered Species Act consultations and limits on challenges "
        "(§§1302–1305), which cut both ways.",
        "‘Helps’ reflects who faces federal obstacles and most NEPA reviews today; "
        "neutral provisions can protect either side later.",
        f"Modeled net effect of the grid and pipeline provisions: US emissions {A['rhg']['mt'][0]}–{A['rhg']['mt'][2]} Mt lower in {A['rhg']['year']} "
        f"(Rhodium); power sector {A['rff']['mt']} Mt lower in {A['rff']['year']} (RFF).",
        f"Transmission and interconnection work together, so their sizes overlap: with both, power-sector {CO2} is "
        f"{A['nrdc']['mt']}–{A['c2es']['mt']} Mt lower in {A['c2es']['year']} (NRDC, C2ES).",
        "Rhodium, RFF and C2ES modeled the Sept. 30 text and treat permit certainty only as added wind; no model "
        "covers the lawsuit limits.",
        "NEPA anchor is a global comparison; US-only, it is roughly even and hinges on how much coal new pipelines displace.",
        "NEPA: federal environmental-review law · EIS: its most detailed review · "
        "FERC: federal grid regulator · LNG: liquefied natural gas",
    ]
    ax.text(L, 2.21, "\n".join(foot), fontsize=11.5, color=INK3, va="top",
            linespacing=1.5)
    ax.text(L, 0.62, "Sources: bill text (SA 6883); Rhodium; RFF; C2ES/Greenline; NRDC; Bennon & Wilson (2023); CEQ; "
            "Columbia CGEP; CATF; IFP; Earthjustice.",
            fontsize=11.5, color=INK3, va="top")
    ax.text(R, 0.3, "Zeke Hausfather · The Climate Brink", fontsize=12.5,
            color=INK3, va="top", ha="right")

    fig.savefig(out, dpi=150, facecolor=SURFACE)
    plt.close(fig)
    print("saved", out, f"{W*150:.0f}x{H*150:.0f}px")


def render_compact(out, W=12.0, H=15.0):
    """4:5 summary card (1800x2250 px): one line per provision plus the modeled
    headline. Sized for an inline blog image and for social feeds."""
    fig = plt.figure(figsize=(W, H), dpi=150)
    fig.patch.set_facecolor(SURFACE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    L, R = 0.55, W - 0.55
    X_LEAN, X_EM, X_SZ = 7.3, 8.05, 9.8

    def pips(x, yc, n, color, r=0.085, gap=0.25):
        for i in range(3):
            ax.add_patch(Circle((x + i * gap, yc), r, facecolor=color if i < n else SURFACE,
                                edgecolor=color, lw=1.6))

    y = H - 0.5
    ax.text(L, y, "What’s in the Senate permitting bill", fontsize=31, fontweight="bold",
            color=INK, va="top")
    y -= 0.72
    ax.text(L, y, "…and what each part could mean for US emissions", fontsize=20, color=INK2, va="top")

    # modeled headline band
    y -= 0.62
    bh = 1.08
    ax.add_patch(FancyBboxPatch((L, y - bh), R - L, bh, boxstyle="round,pad=0,rounding_size=0.12",
                                facecolor="#f0efec", edgecolor="none"))
    rh, rf, c2 = A["rhg"], A["rff"], A["c2es"]
    ax.text(L + 0.25, y - 0.2, f"Modeled together, the grid and pipeline provisions lower US emissions",
            fontsize=17, fontweight="bold", color=INK, va="top")
    ax.text(L + 0.25, y - 0.62,
            f"by {rh['mt'][0]}–{rh['mt'][2]} million tons in {rh['year']} (Rhodium); "
            f"power sector {rf['pct']}–{c2['pct']}% lower in {c2['year']}–{rf['year'] % 100} (RFF, C2ES)",
            fontsize=16, color=INK2, va="top")
    y -= bh

    y -= 0.52
    for x, lab, ha in [(L, "PROVISION", "left"), (X_LEAN, "HELPS", "center"), (X_EM, "EMISSIONS", "left"),
                       (X_SZ, "SIZE", "left")]:
        ax.text(x, y, lab, fontsize=12.5, color=INK3, fontweight="bold", va="center", ha=ha)
    y -= 0.22
    ax.plot([L, R], [y, y], color=INK3, lw=1.3)

    ROW, GH = 0.715, 0.47
    for gname, rows in GROUPS:
        y -= GH
        ax.text(L, y + 0.14, gname.upper(), fontsize=13, fontweight="bold", color=INK2, va="center")
        for r in rows:
            col, chip = LEAN[r["lean"]]
            top = y - 0.08
            ax.text(L, top, r["name"], fontsize=18.5, fontweight="bold", color=INK, va="top")
            ax.text(L, top - 0.36, r["short"], fontsize=14, color=INK2, va="top")
            yc = top - 0.3
            ax.add_patch(FancyBboxPatch((X_LEAN - 0.47, yc - 0.17), 0.94, 0.34,
                                        boxstyle="round,pad=0,rounding_size=0.08",
                                        facecolor=col, edgecolor="none"))
            ax.text(X_LEAN, yc, chip, fontsize=13, fontweight="bold", color="white", ha="center", va="center")
            ax.text(X_EM, yc, f"{ARROW[r['dir']]} {r['dlab']}", fontsize=15, color=INK, va="center",
                    fontweight="bold")
            if r["scale"]:
                pips(X_SZ + 0.1, yc, r["scale"], EM_COL[r["dir"]])
                ax.text(X_SZ + 0.8, yc, SCALE[r["scale"]], fontsize=13.5, color=INK2, va="center")
            else:
                ax.text(X_SZ, yc, "size unknown", fontsize=13.5, color=INK2, va="center",
                        fontstyle="italic")
            y -= ROW
            ax.plot([L, R], [y + 0.02, y + 0.02], color=RULE, lw=1.0)

    foot = (f"Sizes are author judgments: small <10, moderate 10–100, large >100 Mt{CO2} per year. "
            "Transmission and interconnection overlap.\n"
            "Models treat permit certainty mostly as added wind, and none covers the lawsuit limits.\n"
            "Passed by the Senate Nov. 19, 2026. Sources: bill text (SA 6883), Rhodium Group, Resources for the "
            "Future, C2ES/Greenline, NRDC, CATF.")
    ax.text(L, 1.2, foot, fontsize=11.5, color=INK3, va="top", linespacing=1.5)
    ax.text(L, 0.3, "Full scorecard: hausfath.github.io/permitting-scorecard-2026", fontsize=12.5,
            color=INK3, va="top")
    ax.text(R, 0.3, "Zeke Hausfather · The Climate Brink", fontsize=12.5, color=INK3, va="top", ha="right")
    fig.savefig(out, dpi=150, facecolor=SURFACE)
    plt.close(fig)
    print("saved", out, f"{W*150:.0f}x{H*150:.0f}px", "rows end y=", round(y, 2))


if __name__ == "__main__":
    render(show_box=True, out="permitting_infographic.png")          # for the post
    render(show_box=False, out="permitting_infographic_social.png")  # for social media
    render_compact(out="permitting_infographic_compact.png")         # blog post + social card
    print("anchors:", {k: (tuple(round(x, 1) for x in v) if isinstance(v, tuple)
                           else v if isinstance(v, dict) else round(v, 3))
                       for k, v in A.items()})

