"""Generated illustrations for Nashville High.

Everything is drawn from code so the site needs no stock photos:
- skyline_svg(): the dusk-over-the-Cumberland hero scene (static/skyline.svg)
- building_svg(): a small building drawn to scale for each rooftop or tower card,
  with the rooftop deck lit up in neon at the top
- motif_svg(): header art for guides (fireworks, snow, water, air, hotel)
Randomness is seeded, so every build draws the same picture.
"""
import hashlib
import math
import random

NIGHT = "#1c1030"
DUSK = "#4a1f6b"
NEON = "#ff3d8b"
AMBER = "#ffc46b"

SKY_STOPS = [(0, "#1c1030"), (0.34, "#45206a"), (0.6, "#b23c7c"), (0.8, "#ff7a59"), (0.95, "#ffc07a")]


def _rng(key):
    return random.Random(int(hashlib.md5(str(key).encode()).hexdigest()[:8], 16))


def _stops(stops):
    return "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)


# ---------------------------------------------------------------- hero skyline
def skyline_svg(animated=True):
    W, H, HORIZON = 1600, 760, 610
    r = _rng("skyline")
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice">']
    out.append(f'''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{_stops([(o * HORIZON / H, c) for o, c in SKY_STOPS])}</linearGradient>
<radialGradient id="sun" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff1c9"/><stop offset="0.55" stop-color="#ffcf8a"/><stop offset="1" stop-color="#ff9a6b" stop-opacity="0"/></radialGradient>
<linearGradient id="bldg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c1747"/><stop offset="1" stop-color="{NIGHT}"/></linearGradient>
<linearGradient id="river" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a1a55"/><stop offset="1" stop-color="#140a24"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{NEON}" stop-opacity="0.85"/><stop offset="1" stop-color="{NEON}" stop-opacity="0"/></radialGradient>
</defs>
''')
    if animated:
        out.append(f'''<style>
.w{{fill:{AMBER}}}
@media (prefers-reduced-motion: no-preference){{
.w{{opacity:0;animation:on .6s ease-out forwards}}
.g{{animation:pulse 3.2s ease-in-out infinite alternate}}
@keyframes on{{to{{opacity:var(--o,1)}}}}
@keyframes pulse{{from{{opacity:.55}}to{{opacity:1}}}}
}}
</style>''')
    out.append(f'<rect width="{W}" height="{HORIZON}" fill="url(#sky)"/>')
    # stars in the upper sky
    for _ in range(70):
        x, y = r.uniform(0, W), r.uniform(0, HORIZON * 0.42)
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([0.8, 1, 1.3])}" fill="#fff" opacity="{r.uniform(.25, .8):.2f}"/>')
    # setting sun, low and to the right
    out.append(f'<circle cx="1210" cy="{HORIZON - 40}" r="190" fill="url(#sun)" opacity="0.9"/>')

    # far layer: hazy low buildings
    x = -20
    far = []
    while x < W:
        w = r.randint(40, 110)
        h = r.randint(60, 190)
        far.append(f'<rect x="{x}" y="{HORIZON - h}" width="{w}" height="{h}"/>')
        x += w + r.randint(-10, 6)
    out.append(f'<g fill="#6a2d7c" opacity="0.55">{"".join(far)}</g>')

    # main skyline: (x, width, height, crown) — loosely Nashville-shaped
    towers = [
        (40, 70, 150, None), (115, 90, 210, "flat"), (210, 60, 260, "slant"), (275, 95, 190, "deck"),
        (375, 70, 300, "stepped"), (450, 110, 230, "deck"), (565, 60, 340, "spire"),
        (630, 80, 280, "flat"), (715, 105, 395, "batman"), (825, 70, 300, "deck"),
        (900, 85, 360, "slant"), (990, 65, 250, "flat"), (1060, 95, 420, "pinnacle"),
        (1160, 70, 230, "deck"), (1235, 100, 300, "stepped"), (1340, 70, 200, "flat"),
        (1415, 90, 260, "deck"), (1510, 100, 170, None),
    ]
    shapes, windows, glows = [], [], []
    delay = 0.0
    for i, (x, w, h, crown) in enumerate(towers):
        top = HORIZON - h
        shapes.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}"/>')
        if crown == "batman":  # two "ears" and a peaked middle
            shapes.append(f'<polygon points="{x},{top} {x + 14},{top - 95} {x + 24},{top - 30} {x + w / 2},{top - 55} {x + w - 24},{top - 30} {x + w - 14},{top - 95} {x + w},{top}"/>')
        elif crown == "spire":
            shapes.append(f'<polygon points="{x + w / 2 - 4},{top} {x + w / 2},{top - 70} {x + w / 2 + 4},{top}"/>')
        elif crown == "slant":
            shapes.append(f'<polygon points="{x},{top} {x + w},{top - 38} {x + w},{top}"/>')
        elif crown == "pinnacle":
            shapes.append(f'<polygon points="{x + 8},{top} {x + w / 2},{top - 60} {x + w - 8},{top}"/>')
        elif crown == "stepped":
            shapes.append(f'<rect x="{x + 12}" y="{top - 22}" width="{w - 24}" height="22"/><rect x="{x + 26}" y="{top - 40}" width="{w - 52}" height="18"/>')
        elif crown == "deck":  # a rooftop bar: glow, railing, string lights
            cx = x + w / 2
            glows.append(f'<ellipse class="g" cx="{cx}" cy="{top - 8}" rx="{w * 1.15}" ry="40" fill="url(#glow)"/>')
            shapes.append(f'<rect x="{x + 4}" y="{top - 10}" width="{w - 8}" height="10"/>')
            windows.append(f'<rect x="{x + 2}" y="{top - 12}" width="{w - 4}" height="3" fill="{NEON}"/>')
            for k in range(7):
                lx = x + 6 + k * (w - 12) / 6
                ly = top - 18 + 4 * ((k - 3) ** 2) / 9
                windows.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="1.8" fill="#fff4c2"/>')
        # windows
        cols = max(2, w // 14)
        rows = int(h // 16)
        for rr in range(rows):
            for c in range(cols):
                if r.random() < 0.34:
                    wx = x + 6 + c * (w - 12) / cols
                    wy = top + 10 + rr * 16
                    if wy > HORIZON - 12:
                        continue
                    delay += 0.0025
                    o = r.choice([0.55, 0.75, 0.95])
                    windows.append(f'<rect class="w" fill="{AMBER}" x="{wx:.1f}" y="{wy}" width="{(w - 12) / cols - 4:.1f}" height="6" style="--o:{o};animation-delay:{0.15 + delay:.2f}s" opacity="{o}"/>')
    out.append("".join(glows))
    skyline = f'<g fill="url(#bldg)">{"".join(shapes)}</g>'
    out.append(skyline)
    out.append(f'<g>{"".join(windows)}</g>')

    # the Cumberland: reflection and shimmer
    out.append(f'<rect y="{HORIZON}" width="{W}" height="{H - HORIZON}" fill="url(#river)"/>')
    out.append(f'<g transform="translate(0,{2 * HORIZON}) scale(1,-1)" opacity="0.28"><g fill="#2c1747">{"".join(shapes)}</g></g>')
    for _ in range(60):
        y = r.uniform(HORIZON + 6, H - 8)
        x = r.uniform(0, W)
        w = r.uniform(20, 120)
        col = r.choice([AMBER, NEON, "#ffd9a0"])
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="2" fill="{col}" opacity="{r.uniform(.12, .4):.2f}"/>')
    out.append(f'<rect y="{HORIZON - 1}" width="{W}" height="2" fill="#ffb86b" opacity="0.35"/>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- card art
def building_svg(key, floors, max_floors, sunset=False, label=None, tall=False):
    """A building drawn to scale against max_floors, with its rooftop lit.

    floors=None draws a short building with no deck number (floor unconfirmed).
    """
    W, H = 320, 190 if not tall else 300
    base = H - 14
    usable = H - 52
    r = _rng(key)
    uid = "b" + hashlib.md5(str(key).encode()).hexdigest()[:6]
    known = bool(floors)
    n = floors if known else 3
    per = usable / max(max_floors, 1)
    bh = max(n * per, 22)
    bw = 76 if not tall else 96
    bx = W - bw - 46
    top = base - bh
    sky = [(0, "#2a1546"), (0.55, "#6b2a7c"), (1, "#ff8a5c" if sunset else "#c2457f")]
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{label or ""}" preserveAspectRatio="xMidYMax slice">',
         f'<defs><linearGradient id="{uid}s" x1="0" y1="0" x2="0" y2="1">{_stops(sky)}</linearGradient>'
         f'<radialGradient id="{uid}g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{NEON}" stop-opacity=".9"/><stop offset="1" stop-color="{NEON}" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#{uid}s)"/>']
    if sunset:
        s.append(f'<circle cx="70" cy="{base - 8}" r="46" fill="#ffd28c" opacity=".85"/>')
    for _ in range(14):
        s.append(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, H * .35):.0f}" r="1" fill="#fff" opacity="{r.uniform(.3, .8):.2f}"/>')
    # neighbours, low and hazy
    x = -10
    while x < W:
        w = r.randint(26, 60)
        h = r.randint(16, 60)
        if not (bx - 8 < x + w and x < bx + bw + 8):
            s.append(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="#3b1a55" opacity=".85"/>')
        x += w + r.randint(2, 10)
    # glow behind the deck
    if known:
        s.append(f'<ellipse cx="{bx + bw / 2}" cy="{top - 4}" rx="{bw}" ry="26" fill="url(#{uid}g)"/>')
    s.append(f'<rect x="{bx}" y="{top:.1f}" width="{bw}" height="{base - top:.1f}" fill="{NIGHT}"/>')
    # windows per floor (draw at most ~40 rows so tall towers stay light)
    rows = min(n, 40)
    fh = (base - top) / rows
    for k in range(rows):
        for c in range(4):
            if r.random() < 0.45:
                s.append(f'<rect x="{bx + 7 + c * (bw - 14) / 4:.1f}" y="{top + k * fh + fh * .3:.1f}" width="{(bw - 14) / 4 - 4:.1f}" height="{max(fh * .4, 1.2):.1f}" fill="{AMBER}" opacity="{r.choice([.5, .75, .95])}"/>')
    if known:
        # deck: railing, string lights
        s.append(f'<rect x="{bx - 3}" y="{top - 7:.1f}" width="{bw + 6}" height="3" fill="{NEON}"/>')
        for k in range(9):
            lx = bx + k * bw / 8
            ly = top - 15 + 5 * ((k - 4) ** 2) / 16
            s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="1.6" fill="#fff4c2"/>')
    s.append(f'<rect y="{base}" width="{W}" height="{H - base}" fill="{NIGHT}"/>')
    s.append("</svg>")
    return "".join(s)


# ---------------------------------------------------------------- guide motifs
MOTIF_SKY = {
    "nye": [(0, "#120a24"), (0.6, "#2b1250"), (1, "#5b1f6e")],
    "winter": [(0, "#1d2350"), (0.6, "#4b3d86"), (1, "#b88ad6")],
    "pool": [(0, "#0e4f6e"), (0.6, "#1f8fa6"), (1, "#ffcf8a")],
    "air": [(0, "#2d3f8c"), (0.6, "#6a7fd0"), (1, "#ffb38a")],
    "hotel": [(0, "#2a1546"), (0.55, "#8a2f7c"), (1, "#ff8a5c")],
    "views": [(0, "#1c1030"), (0.5, "#6b2a7c"), (1, "#ffb86b")],
}


def motif_svg(theme):
    W, H = 1600, 420
    r = _rng("motif-" + theme)
    sky = MOTIF_SKY.get(theme, MOTIF_SKY["hotel"])
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true">',
         f'<defs><linearGradient id="m{theme}" x1="0" y1="0" x2="0" y2="1">{_stops(sky)}</linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#m{theme})"/>']
    if theme == "nye":
        for cx, cy, rad, col in [(1180, 120, 95, NEON), (1390, 190, 70, AMBER), (980, 210, 60, "#b9a6ff"), (1480, 80, 50, "#fff4c2")]:
            for k in range(22):
                a = 2 * math.pi * k / 22
                x1, y1 = cx + math.cos(a) * rad * .25, cy + math.sin(a) * rad * .25
                x2, y2 = cx + math.cos(a) * rad, cy + math.sin(a) * rad
                s.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="3" stroke-linecap="round" opacity=".9"/>')
                s.append(f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="3" fill="{col}"/>')
    elif theme == "winter":
        for _ in range(90):
            s.append(f'<circle cx="{r.uniform(0, W):.0f}" cy="{r.uniform(0, H - 60):.0f}" r="{r.uniform(1.5, 4):.1f}" fill="#fff" opacity="{r.uniform(.35, .9):.2f}"/>')
    elif theme == "pool":
        s.append('<circle cx="1250" cy="95" r="58" fill="#ffe2a8" opacity=".9"/>')
        for k in range(6):
            y = 250 + k * 28
            s.append(f'<path d="M0 {y} ' + " ".join(f"Q {x + 50} {y - 14} {x + 100} {y} T {x + 200} {y}" for x in range(0, W, 200)) + f'" fill="none" stroke="#bff3ff" stroke-width="4" opacity="{.7 - k * .08:.2f}"/>')
    elif theme == "air":
        for cx, cy, sc in [(260, 90, 1.2), (1460, 110, 1.1)]:
            s.append(f'<g fill="#fff" opacity=".75" transform="translate({cx},{cy}) scale({sc})"><ellipse cx="0" cy="0" rx="70" ry="22"/><ellipse cx="-30" cy="-14" rx="34" ry="22"/><ellipse cx="22" cy="-18" rx="40" ry="26"/></g>')
        # a small helicopter
        s.append(f'<g transform="translate(1100,90)" fill="{NIGHT}"><ellipse cx="0" cy="0" rx="34" ry="16"/><rect x="20" y="-4" width="70" height="6" rx="3"/><rect x="86" y="-16" width="5" height="20"/><rect x="-60" y="-26" width="120" height="3"/><rect x="-2" y="-25" width="4" height="10"/><rect x="-26" y="16" width="52" height="3"/></g>')
    # low skyline along the bottom for every motif
    x = -10
    while x < W:
        w = r.randint(40, 100)
        h = r.randint(40, 150)
        s.append(f'<rect x="{x}" y="{H - h}" width="{w}" height="{h}" fill="{NIGHT}" opacity=".92"/>')
        for _ in range(int(h / 22)):
            if r.random() < .6:
                s.append(f'<rect x="{x + r.randint(6, max(7, w - 16))}" y="{H - h + r.randint(8, max(9, h - 12))}" width="8" height="5" fill="{AMBER}" opacity=".8"/>')
        x += w + r.randint(0, 8)
    if theme == "hotel":  # drawn in front of the low skyline
        bx, bw, top = 1180, 150, 70
        s.append(f'<defs><radialGradient id="hg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{NEON}" stop-opacity=".85"/><stop offset="1" stop-color="{NEON}" stop-opacity="0"/></radialGradient></defs><ellipse cx="{bx + bw / 2}" cy="{top - 6}" rx="{bw * 1.2}" ry="44" fill="url(#hg)"/>')
        s.append(f'<rect x="{bx}" y="{top}" width="{bw}" height="{H - top}" fill="{NIGHT}"/>')
        s.append(f'<rect x="{bx - 4}" y="{top - 8}" width="{bw + 8}" height="4" fill="{NEON}"/>')
        for k in range(9):
            s.append(f'<circle cx="{bx + k * bw / 8:.0f}" cy="{top - 18 + 6 * ((k - 4) ** 2) / 16:.0f}" r="2.4" fill="#fff4c2"/>')
        for row in range(int((H - top) / 22)):
            for c in range(5):
                if r.random() < .5:
                    s.append(f'<rect x="{bx + 10 + c * 27}" y="{top + 14 + row * 22}" width="18" height="7" fill="{AMBER}" opacity=".85"/>')
    s.append("</svg>")
    return "".join(s)
