#!/usr/bin/env python3
"""Generate the SVG figures for The "Pro Enough" Guide to Camping & Backpacking.

Plain hand-written SVG, no dependencies. Run from the repo root:
    python3 figures/make_figures.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent
INK = "#0f172a"; MUTED = "#475569"; BORDER = "#cbd5e1"; SURFACE = "#f8fafc"
BLUE = "#2563eb"; BLUE_SOFT = "#eff6ff"; RED = "#dc2626"; RED_SOFT = "#fef2f2"
GREEN = "#16a34a"; GREEN_SOFT = "#f0fdf4"; AMBER = "#d97706"; AMBER_SOFT = "#fffbeb"
BROWN = "#92400e"; BROWN_SOFT = "#fde68a"
FONT = "font-family=\"Helvetica, Arial, sans-serif\""


def wrap(w, h, body):
    marks = "".join(
        f'<marker id="a-{n}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="{c}"/></marker>'
        for n, c in (("ink", INK), ("red", RED), ("blue", BLUE), ("green", GREEN), ("amber", AMBER)))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" {FONT}><defs>{marks}</defs><rect width="{w}" height="{h}" fill="white"/>{body}</svg>\n')


def t(x, y, s, size=15, color=INK, anchor="start", weight="normal", italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
            f'font-weight="{weight}"{st}>{s}</text>')


def lines(x, y, rows, size=14, color=INK, anchor="start", gap=18, weight="normal"):
    return "".join(t(x, y + i * gap, r, size, color, anchor, weight) for i, r in enumerate(rows))


def arrow(x1, y1, x2, y2, color="ink", width=2.5, dash=""):
    c = {"ink": INK, "red": RED, "blue": BLUE, "green": GREEN, "amber": AMBER}[color]
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{width}"{d} '
            f'marker-end="url(#a-{color})"/>')


def save(name, svg):
    (OUT / name).write_text(svg)
    print("wrote", name)


# 1. Sleep system cross-section --------------------------------------------
def fig_sleep():
    b = []
    # tent fly
    b.append(f'<path d="M90 290 L360 40 L630 290" fill="none" stroke="{GREEN}" stroke-width="4"/>')
    b.append(t(520, 60, "Tent or tarp", 15, GREEN, weight="bold"))
    b.append(lines(520, 80, ["blocks wind and rain,", "holds still air"], 14, MUTED))
    # ground
    b.append(f'<rect x="40" y="290" width="640" height="60" fill="{BROWN_SOFT}" stroke="{BROWN}"/>')
    b.append(t(360, 335, "Cold ground pulls heat away by conduction", 15, BROWN, "middle", "bold"))
    # pad
    b.append(f'<rect x="200" y="262" width="320" height="26" rx="6" fill="{BLUE_SOFT}" stroke="{BLUE}" stroke-width="2"/>')
    b.append(t(360, 281, "Sleeping pad (R-value)", 14, BLUE, "middle", "bold"))
    # bag
    b.append(f'<rect x="210" y="190" width="300" height="70" rx="34" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="2"/>')
    b.append(f'<ellipse cx="360" cy="225" rx="115" ry="18" fill="white" stroke="{MUTED}" stroke-dasharray="4 3"/>')
    b.append(t(360, 230, "you", 14, MUTED, "middle", italic=True))
    b.append(lines(360, 150, ["Sleeping bag:", "lofted insulation traps warm air"], 14, AMBER, "middle", 17, "bold"))
    # arrows
    b.append(arrow(270, 290, 270, 318, "red"))
    b.append(arrow(450, 290, 450, 318, "red"))
    b.append(arrow(30, 230, 120, 230, "blue"))
    b.append(lines(20, 190, ["Wind and drafts", "(convection)"], 14, BLUE))
    b.append(t(360, 380, "Insulation crushed under your body does little; the pad does that job.", 14, MUTED, "middle", italic=True))
    save("fig01_sleep_system.svg", wrap(720, 395, "".join(b)))


# 2. Layering ---------------------------------------------------------------
def fig_layers():
    b = []
    layers = [
        ("Shell", "Blocks wind and rain. Rain jacket and rain pants.", GREEN, GREEN_SOFT),
        ("Insulating layer", "Traps warm air. Fleece, puffy (down or synthetic).", AMBER, AMBER_SOFT),
        ("Base layer", "Wicks sweat. Synthetic or wool, never cotton.", BLUE, BLUE_SOFT),
    ]
    x0, y0, w, h = 40, 30, 640, 300
    for i, (name, desc, c, soft) in enumerate(layers):
        inset = i * 45
        b.append(f'<rect x="{x0+inset}" y="{y0+inset}" width="{w-2*inset}" height="{h-2*inset}" rx="18" '
                 f'fill="{soft}" stroke="{c}" stroke-width="3"/>')
        b.append(t(x0 + inset + 18, y0 + inset + 28, name, 16, c, weight="bold"))
        b.append(t(x0 + inset + 18 + len(name) * 9 + 14, y0 + inset + 28, desc, 13, INK))
    b.append(f'<rect x="{x0+135}" y="{y0+135}" width="{w-270}" height="{h-270}" rx="12" fill="white" stroke="{MUTED}" stroke-dasharray="5 4"/>')
    b.append(t(360, y0 + 155, "Skin: aim for warm and dry, not hot and sweaty", 14, MUTED, "middle", italic=True))
    b.append(t(360, 360, "Add layers when you stop; shed them before you sweat when you start moving.", 14, INK, "middle"))
    save("fig02_layering.svg", wrap(720, 380, "".join(b)))


# 3. Pack loading -----------------------------------------------------------
def fig_pack():
    b = []
    # pack body
    b.append(f'<rect x="250" y="70" width="200" height="330" rx="40" fill="{SURFACE}" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<rect x="255" y="35" width="190" height="45" rx="18" fill="{GREEN_SOFT}" stroke="{GREEN}" stroke-width="2"/>')
    zones = [  # y, h, fill, stroke, label
        (85, 85, BLUE_SOFT, BLUE, "TOP"),
        (172, 140, RED_SOFT, RED, "CORE"),
        (314, 80, AMBER_SOFT, AMBER, "BOTTOM"),
    ]
    for y, h, f, s, lab in zones:
        b.append(f'<rect x="262" y="{y}" width="176" height="{h}" rx="14" fill="{f}" stroke="{s}" stroke-width="2"/>')
        b.append(t(350, y + h / 2 + 6, lab, 16, s, "middle", "bold"))
    # back side marker
    b.append(f'<line x1="245" y1="80" x2="245" y2="395" stroke="{INK}" stroke-width="7"/>')
    b.append(t(230, 240, "your back", 14, INK, "end", italic=True))
    b.append(t(350, 63, "LID", 14, GREEN, "middle", "bold"))
    b.append(lines(470, 50, ["Lid and hip-belt pockets:", "snacks, map, phone,", "sunscreen, headlamp"], 14, GREEN))
    b.append(lines(470, 120, ["Top: rain jacket, warm layer,", "first aid kit, water filter,", "lunch (things you grab by day)"], 14, BLUE))
    b.append(lines(470, 215, ["Core, close to your back:", "food, cook kit, fuel, water", "(the heavy, dense stuff)"], 14, RED))
    b.append(lines(470, 330, ["Bottom: sleeping bag,", "camp clothes (light, bulky,", "not needed until camp)"], 14, AMBER))
    b.append(lines(20, 120, ["Outside, strapped tight:", "pad, tent poles.", "Nothing dangling."], 14, MUTED))
    save("fig03_pack_loading.svg", wrap(720, 420, "".join(b)))


# 4. Bear-country triangle --------------------------------------------------
def fig_triangle():
    b = []
    A, B, C = (150, 330), (570, 330), (360, 70)  # tent, kitchen, storage
    b.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="{GREEN_SOFT}" stroke="{GREEN}" stroke-width="2" stroke-dasharray="8 5"/>')
    def node(p, label, sub, c, soft):
        return (f'<circle cx="{p[0]}" cy="{p[1]}" r="38" fill="{soft}" stroke="{c}" stroke-width="3"/>' +
                t(p[0], p[1] + 5, label, 15, c, "middle", "bold") + lines(p[0], p[1] + 58, sub, 13, INK, "middle", 16))
    b.append(node(A, "TENT", ["sleep here: no food,", "no scented items"], BLUE, BLUE_SOFT))
    b.append(node(B, "KITCHEN", ["cook and eat here,", "downwind of the tent"], RED, RED_SOFT))
    b.append(f'<circle cx="{C[0]}" cy="{C[1]}" r="38" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="3"/>' +
             t(C[0], C[1] + 5, "FOOD", 15, AMBER, "middle", "bold") +
             lines(C[0] + 52, C[1] - 6, ["canister, locker, or hang", "(follow local rules)"], 13, INK, "start", 16))
    b.append(t(360, 320, "about 200 ft (70 big steps)", 14, GREEN, "middle", "bold"))
    b.append(t(205, 190, "about 200 ft", 14, GREEN, "middle", "bold"))
    b.append(t(520, 190, "about 200 ft", 14, GREEN, "middle", "bold"))
    b.append(arrow(40, 60, 140, 60, "blue"))
    b.append(t(40, 45, "Wind", 14, BLUE, weight="bold"))
    b.append(t(360, 445, "Local rules win: some areas require canisters, lockers or specific distances.", 13, MUTED, "middle", italic=True))
    save("fig04_bear_triangle.svg", wrap(720, 460, "".join(b)))


# 5. Campsite selection (side profile) --------------------------------------
def fig_campsite():
    b = []
    # terrain
    b.append(f'<path d="M20 330 L120 330 Q150 345 180 330 L260 300 L470 300 L520 330 Q560 360 600 330 L700 300 L700 400 L20 400 Z" fill="{BROWN_SOFT}" stroke="{BROWN}" stroke-width="2"/>')
    # stream
    b.append(f'<path d="M120 330 Q150 345 180 330 Z" fill="{BLUE}"/>')
    b.append(t(150, 375, "stream", 14, BLUE, "middle", "bold"))
    # hollow puddle
    b.append(f'<path d="M520 330 Q560 360 600 330 Z" fill="{BLUE_SOFT}" stroke="{BLUE}"/>')
    b.append(t(560, 385, "low hollow:", 13, RED, "middle", "bold"))
    b.append(t(560, 400, "rain pools here", 13, RED, "middle"))
    # tent on bench
    b.append(f'<path d="M330 300 L370 255 L410 300 Z" fill="{GREEN_SOFT}" stroke="{GREEN}" stroke-width="3"/>')
    b.append(t(370, 325, "flat, durable, slightly raised", 14, GREEN, "middle", "bold"))
    # dead tree
    b.append(f'<line x1="640" y1="315" x2="640" y2="150" stroke="{MUTED}" stroke-width="8"/>')
    b.append(f'<line x1="640" y1="190" x2="600" y2="160" stroke="{MUTED}" stroke-width="5"/>')
    b.append(f'<line x1="600" y1="160" x2="585" y2="175" stroke="{RED}" stroke-width="4"/>')
    b.append(lines(540, 110, ["dead tree or hanging", "limb overhead: move"], 13, RED, "middle", 16, "bold"))
    # distance
    b.append(f'<line x1="150" y1="230" x2="365" y2="230" stroke="{INK}" stroke-width="2" marker-start="url(#a-ink)" marker-end="url(#a-ink)"/>')
    b.append(t(258, 220, "about 200 ft from water", 14, INK, "middle", "bold"))
    b.append(t(258, 205, "(where the area's rules allow)", 12, MUTED, "middle"))
    # wind
    b.append(arrow(40, 90, 140, 90, "blue"))
    b.append(t(40, 75, "Wind: point the tent's narrow end into it", 13, BLUE, weight="bold"))
    save("fig05_campsite.svg", wrap(720, 420, "".join(b)))


# 6. Cathole ---------------------------------------------------------------
def fig_cathole():
    b = []
    b.append(f'<rect x="40" y="160" width="400" height="170" fill="{BROWN_SOFT}" stroke="{BROWN}"/>')
    b.append(f'<rect x="40" y="150" width="400" height="12" fill="{GREEN}"/>')
    b.append(t(60, 145, "duff and topsoil (set aside, replace after)", 13, GREEN, weight="bold"))
    b.append(f'<path d="M200 162 L200 250 Q240 270 280 250 L280 162 Z" fill="white" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<line x1="300" y1="162" x2="300" y2="255" stroke="{RED}" stroke-width="2" marker-start="url(#a-red)" marker-end="url(#a-red)"/>')
    b.append(t(310, 215, "6 to 8 inches deep", 14, RED, weight="bold"))
    b.append(f'<line x1="200" y1="290" x2="280" y2="290" stroke="{BLUE}" stroke-width="2" marker-start="url(#a-blue)" marker-end="url(#a-blue)"/>')
    b.append(t(240, 315, "4 to 6 inches across", 14, BLUE, "middle", "bold"))
    b.append(t(60, 200, "dark, rich soil", 13, BROWN, italic=True))
    b.append(t(60, 216, "breaks waste down", 13, BROWN, italic=True))
    b.append(t(60, 232, "fastest", 13, BROWN, italic=True))
    # distances box
    b.append(f'<rect x="470" y="60" width="230" height="270" rx="12" fill="{SURFACE}" stroke="{BORDER}"/>')
    b.append(lines(485, 90, ["At least 200 ft", "(about 70 big steps)", "from:"], 15, INK, gap=20, weight="bold"))
    b.append(lines(495, 160, ["- water", "- camp", "- trails"], 15, INK, gap=22))
    b.append(lines(485, 250, ["Pack out toilet paper", "(animals dig it up);", "use a WAG bag where", "catholes aren't allowed."], 13, MUTED, gap=17))
    save("fig06_cathole.svg", wrap(720, 350, "".join(b)))


# 7. Tarp pitch -------------------------------------------------------------
def fig_tarp():
    b = []
    b.append(f'<rect x="40" y="60" width="26" height="300" fill="{BROWN}"/>')
    b.append(f'<rect x="654" y="60" width="26" height="300" fill="{BROWN}"/>')
    b.append(f'<line x1="20" y1="360" x2="700" y2="360" stroke="{BROWN}" stroke-width="3"/>')
    b.append(f'<line x1="66" y1="140" x2="654" y2="140" stroke="{INK}" stroke-width="2.5"/>')
    b.append(f'<polygon points="200,140 520,140 560,300 160,300" fill="{GREEN_SOFT}" stroke="{GREEN}" stroke-width="3"/>')
    b.append(f'<line x1="360" y1="140" x2="360" y2="300" stroke="{GREEN}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    for (x, y), (sx, sy) in (((160, 300), (110, 350)), ((560, 300), (610, 350))):
        b.append(f'<line x1="{x}" y1="{y}" x2="{sx}" y2="{sy}" stroke="{INK}" stroke-width="2"/>')
        # stake top leans away from the tarp, about 45 degrees
        lean = 12 if sx < 360 else -12
        b.append(f'<line x1="{sx}" y1="{sy}" x2="{sx+lean}" y2="{sy+12}" stroke="{INK}" stroke-width="4"/>')
    b.append(lines(70, 110, ["Bowline (fixed loop)", "around the first tree"], 14, BLUE, gap=17, weight="bold"))
    b.append(lines(650, 110, ["Trucker's hitch to", "tension the ridgeline"], 14, RED, "end", 17, "bold"))
    b.append(t(360, 385, "Taut-line hitch on each guyline (adjustable)", 14, AMBER, "middle", "bold"))
    b.append(lines(440, 225, ["sides angled steeply", "so rain runs off"], 13, GREEN, "start", 16))
    b.append(t(360, 412, "Pitch it low and taut on the windy side; stakes about 45 degrees away from the tarp.", 13, MUTED, "middle", italic=True))
    save("fig07_tarp_pitch.svg", wrap(720, 425, "".join(b)))


# 8. R-value bands ---------------------------------------------------------
def fig_rvalue():
    b = []
    x0, x1, y0 = 200, 680, 50
    scale = (x1 - x0) / 7.0
    for v in range(0, 8):
        x = x0 + v * scale
        b.append(f'<line x1="{x}" y1="{y0-10}" x2="{x}" y2="{y0+225}" stroke="{BORDER}"/>')
        b.append(t(x, y0 + 245, str(v), 14, MUTED, "middle"))
    b.append(t((x0 + x1) / 2, y0 + 270, "R-value (higher = more insulation from the ground)", 14, INK, "middle", "bold"))
    rows = [("Warm summer nights", 1, 3, BLUE), ("Three-season", 2, 4, GREEN),
            ("Cold shoulder season", 4, 5.5, AMBER), ("Winter, on snow", 5, 7, RED)]
    for i, (lab, lo, hi, c) in enumerate(rows):
        y = y0 + i * 55
        b.append(t(x0 - 12, y + 24, lab, 15, INK, "end"))
        b.append(f'<rect x="{x0+lo*scale}" y="{y+6}" width="{(hi-lo)*scale}" height="28" rx="8" fill="{c}" fill-opacity="0.85"/>')
    b.append(t(x1, y0 + 295, "Rough ranges; sources differ. Stacked pads: add the R-values.", 13, MUTED, "end", italic=True))
    save("fig08_rvalue.svg", wrap(720, 360, "".join(b)))


# 9. Scenario trail profile -------------------------------------------------
def fig_profile():
    b = []
    pts = [(0, 1200), (1.5, 1350), (3, 1900), (4, 2100), (5.5, 1800), (7, 1650),  # day 1 to camp
           (8.5, 2250), (10, 2400), (11.5, 1900), (13, 1500), (14, 1200)]
    X0, X1, Y0, Y1 = 80, 680, 300, 70
    def X(m): return X0 + m / 14 * (X1 - X0)
    def Y(e): return Y0 - (e - 1000) / 1600 * (Y0 - Y1)
    path = " ".join(f"{'M' if i == 0 else 'L'}{X(m):.1f} {Y(e):.1f}" for i, (m, e) in enumerate(pts))
    b.append(f'<path d="{path} L{X(14)} {Y0} L{X(0)} {Y0} Z" fill="{GREEN_SOFT}"/>')
    b.append(f'<path d="{path}" fill="none" stroke="{GREEN}" stroke-width="3"/>')
    b.append(f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="{INK}"/>')
    for m in range(0, 15, 2):
        b.append(t(X(m), Y0 + 20, str(m), 13, MUTED, "middle"))
    b.append(t((X0 + X1) / 2, Y0 + 42, "Miles from the trailhead", 14, INK, "middle", "bold"))
    for e in (1600, 2000, 2400):
        b.append(t(X0 - 8, Y(e) + 5, f"{e:,}", 12, MUTED, "end"))
        b.append(f'<line x1="{X0}" y1="{Y(e)}" x2="{X1}" y2="{Y(e)}" stroke="{BORDER}" stroke-dasharray="3 4"/>')
    b.append(t(20, 60, "Elevation (ft)", 13, INK, weight="bold"))
    for m, e, lab, c, dx, dy, anc in ((0, 1200, "Trailhead", INK, 10, -14, "start"),
                                      (7, 1650, "Camp (nights 1 and 2)", BLUE, 0, 26, "middle"),
                                      (10, 2400, "Overlook", AMBER, 0, -14, "middle")):
        b.append(f'<circle cx="{X(m)}" cy="{Y(e)}" r="7" fill="{c}"/>')
        b.append(t(X(m) + dx, Y(e) + dy, lab, 13, c, anc, "bold"))
    b.append(t(X(3.5), Y0 - 20, "Day 1: 7 mi, about 900 ft up", 13, INK, "middle"))
    b.append(t(X(10.5), Y0 - 20, "Day 3: 7 mi, about 750 ft up", 13, INK, "middle"))
    save("fig09_trip_profile.svg", wrap(720, 360, "".join(b)))


if __name__ == "__main__":
    for f in (fig_sleep, fig_layers, fig_pack, fig_triangle, fig_campsite, fig_cathole, fig_tarp, fig_rvalue, fig_profile):
        f()
