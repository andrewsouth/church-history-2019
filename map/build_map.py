"""Stitch the tiles into <map>-basemap.jpg and write <map>.svg for every map in maps.py.

Run from this folder after tiles.py and route.py:  python3 build_map.py
Places come from ../data/trip.json. Sights are numbered per region (east, west) in the order the days visit them, across
that region's maps: Palmyra 1 to 8, then Niagara, Kirtland, and Hiram on the east map; Nauvoo first, then Carthage and Missouri
on the west map. The numbers are saved to numbers.json so the region pages use the same ones.
Label positions: LABEL below, as place id -> (dx, dy, anchor). Anything not listed goes to the right.
"""
import glob
import json
import math

from PIL import Image, ImageEnhance

from maps import MAPS

trip = json.load(open("../data/trip.json"))
R = json.load(open("route.json"))
PLACES = {p["id"]: p for p in trip["places"]}
ISL = trip["islands"]

LABEL = {
    # Palmyra
    "palmyra-temple": (18, 26, "start"), "smith-farm": (0, -26, "middle"), "sacred-grove": (-18, 8, "end"),
    "alvin-grave": (-18, -4, "end"), "four-corners": (-14, 30, "end"), "grandin": (18, 10, "start"),
    # Nauvoo
    "nauvoo-vc": (-18, 8, "end"), "nauvoo-temple": (18, -10, "start"), "hotel-nauvoo": (14, 24, "start"),
    "cultural-hall": (18, -12, "start"), "family-living": (-18, -6, "end"), "pastimes": (18, 8, "start"),
    "pendleton": (18, 8, "start"), "webb": (-18, 8, "end"), "smith-cemetery": (18, 8, "start"),
    # East
    "niagara": (18, 8, "start"), "kirtland": (-18, -6, "end"), "johnson-farm": (18, 8, "start"),
    # West
    "carthage": (18, 8, "start"), "adam-ondi-ahman": (18, 8, "start"), "far-west": (-18, 8, "end"),
    "liberty-jail": (18, -6, "start"), "union-station": (-18, 4, "end"), "independence": (16, 26, "start"),
    "winter-quarters": (18, 8, "start"),
}
OVERVIEW_HUBS = [
    ("home", "Home", "Eastern Idaho", 18, 8, "start"),
    ("palmyra-village", "Palmyra", "Days 3 to 5", 16, 10, "start"),
    ("niagara", "Niagara Falls", "Day 5", -4, -40, "middle"),
    ("kirtland", "Kirtland", "Day 6", 0, 36, "middle"),
    ("nauvoo-temple", "Nauvoo", "Days 7 to 9", 18, -14, "start"),
    ("union-station", "Kansas City", "Days 9 and 10", -18, 26, "end"),
    ("winter-quarters", "Winter Quarters", "Day 11", -18, -16, "end"),
]


def numbering(island):
    order = []
    for d in trip["days"]:
        for pid in d["places"]:
            p = PLACES[pid]
            if p["island"] == island and p["kind"] == "sight" and pid not in order:
                order.append(pid)
    return {pid: i + 1 for i, pid in enumerate(order)}


def rdp(pts, eps):
    if len(pts) < 3: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True; stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop(); (x1, y1), (x2, y2) = pts[a], pts[b]; dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
        best, bi = 0, -1
        for i in range(a + 1, b):
            d = abs(dy * (pts[i][0] - x1) - dx * (pts[i][1] - y1)) / L if L > 1e-6 else math.hypot(pts[i][0] - x1, pts[i][1] - y1)
            if d > best: best, bi = d, i
        if best > eps: keep[bi] = True; stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]


HALO = 'paint-order="stroke" stroke="#f7f6f2" stroke-width="7" stroke-linejoin="round"'
numbers = {isl: numbering(isl) for isl in ("east", "west")}

for name, m in MAPS.items():
    W, E, S, N = m["bbox"]; Z = m["zoom"]; OUT_W = m["width"]

    def tx(lon): return (lon + 180) / 360 * 2 ** Z * 256
    def ty(lat):
        r = math.radians(lat)
        return (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 2 ** Z * 256

    X0, Y0 = tx(W), ty(N); CW, CH = tx(E) - X0, ty(S) - Y0
    K = OUT_W / CW; OUT_H = round(CH * K)

    def P(lat, lon): return ((tx(lon) - X0) * K, (ty(lat) - Y0) * K)
    def PP(pid): return P(PLACES[pid]["lat"], PLACES[pid]["lon"])

    def path(coords_lonlat, eps=0.8):
        pts = rdp([P(lat, lon) for lon, lat in coords_lonlat], eps)
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)

    tiles = glob.glob(f"tiles/{name}/{Z}_*.jpg")
    key = lambda t: tuple(int(v) for v in t.split("/")[-1][:-4].split("_")[1:])
    xs = sorted({key(t)[0] for t in tiles}); ys = sorted({key(t)[1] for t in tiles})
    big = Image.new("RGB", ((xs[-1] - xs[0] + 1) * 256, (ys[-1] - ys[0] + 1) * 256))
    for t in tiles:
        x, y = key(t)
        big.paste(Image.open(t).convert("RGB"), ((x - xs[0]) * 256, (y - ys[0]) * 256))
    ox, oy = X0 - xs[0] * 256, Y0 - ys[0] * 256
    im = big.crop((round(ox), round(oy), round(ox + CW), round(oy + CH))).resize((OUT_W, OUT_H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.6); im = ImageEnhance.Brightness(im).enhance(1.04)
    im.save(f"{name}-basemap.jpg", quality=72, optimize=True, progressive=True)

    o = [f'<svg viewBox="0 0 {OUT_W} {OUT_H}" xmlns="http://www.w3.org/2000/svg" font-family="Arial,Helvetica,sans-serif">',
         f'<image href="{{{{basemap:{name}}}}}" x="0" y="0" width="{OUT_W}" height="{OUT_H}"/>']

    if m["kind"] in ("overview", "region"):
        s = OUT_W / 1400
        for k, r in R["routes"].items():
            d = path(r["coords"])
            o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{8 * s:.1f}" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>')
            o.append(f'<path d="{d}" fill="none" stroke="#9b3b2e" stroke-width="{4.6 * s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')

    def hub(pid, label, sub, dx, dy, anc, size=27):
        x, y = PP(pid); c = ISL[PLACES[pid]["island"]]["color"]
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{c}" stroke="#fff" stroke-width="3"/>')
        o.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}" font-family="Georgia,serif" font-size="{size}" fill="#18263a" {HALO}>{label}</text>')
        o.append(f'<text x="{x + dx:.1f}" y="{y + dy + 23:.1f}" text-anchor="{anc}" font-family="Georgia,serif" font-style="italic" font-size="19" fill="#8a6a2e" {HALO}>{sub}</text>')

    if m["kind"] == "overview":
        for args in OVERVIEW_HUBS:
            hub(*args)
        for lat, lon, lab in [(44.6, -107.2, "WYOMING"), (41.6, -99.6, "NEBRASKA"), (42.1, -93.4, "IOWA"), (40.15, -89.3, "ILLINOIS"),
                              (40.3, -86.1, "INDIANA"), (40.3, -82.7, "OHIO"), (42.2, -76.0, "NEW YORK"), (44.9, -114.6, "IDAHO")]:
            x, y = P(lat, lon)
            o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="15" letter-spacing="4" fill="#3b4452" opacity=".55">{lab}</text>')
        for lat, lon, lab in [(42.25, -81.2, "Lake Erie"), (44.9, -86.8, "Lake Michigan")]:
            x, y = P(lat, lon)
            o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="16" font-style="italic" letter-spacing="2" fill="#4d6a86" opacity=".85">{lab}</text>')
    else:
        isl = "east" if name in ("east", "palmyra") else "west"
        nums = numbers[isl]
        town = m["kind"] == "town"
        r, big, k = (22, 30, 1.35) if town else (16, 23, 1)
        for args in m.get("hubs", []):
            hub(*args)
        inside = [p for p in trip["places"] if p.get("map") == name and p["kind"] != "town" and W <= p["lon"] <= E and S <= p["lat"] <= N]
        badges, labels = [], []
        for p in inside:
            x, y = P(p["lat"], p["lon"]); pid = p["id"]
            dx, dy, anc = LABEL.get(pid, (16, 8, "start"))
            if pid in nums:
                badges.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#18263a" stroke="#fff" stroke-width="3"/>'
                              f'<text x="{x:.1f}" y="{y + r * .44:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="{r * 1.2:.0f}" fill="#fff">{nums[pid]}</text>')
                size, font, fill = big, "Georgia,serif", "#18263a"
                dx, dy = dx * k, dy * k
            else:
                badges.append(f'<rect x="{x - 7:.1f}" y="{y - 7:.1f}" width="14" height="14" fill="#3b4452" stroke="#fff" stroke-width="2.5" transform="rotate(45 {x:.1f} {y:.1f})"/>')
                size, font, fill = (24 if town else 18), "Arial,Helvetica,sans-serif", "#3b4452"
                dx, dy = dx * k, dy * k
            labels.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anc}" font-family="{font}" font-size="{size}" fill="{fill}" {HALO}>{p["short"]}</text>')
        # places just off a town map: an arrow at the edge pointing their way, with their number
        for pid, text in m.get("pointers", []):
            x, y = PP(pid); cx, cy = OUT_W / 2, OUT_H / 2
            ang = math.atan2(y - cy, x - cx)
            t = min((OUT_W / 2 - 60) / max(abs(math.cos(ang)), 1e-6), (OUT_H / 2 - 60) / max(abs(math.sin(ang)), 1e-6))
            ex, ey = cx + t * math.cos(ang), cy + t * math.sin(ang)
            deg = math.degrees(ang) + 90
            badges.append(f'<g transform="translate({ex:.1f} {ey:.1f})"><path d="M0,-40 L19,-16 L7,-16 L7,6 L-7,6 L-7,-16 L-19,-16 Z" fill="#18263a" stroke="#fff" stroke-width="2.5" stroke-linejoin="round" transform="rotate({deg:.0f})"/></g>')
            up = ey < cy
            ly = ey + (62 if up else -50)
            n = nums.get(pid)
            badges.append(f'<circle cx="{ex - 230:.1f}" cy="{ly - 10:.1f}" r="{r}" fill="#18263a" stroke="#fff" stroke-width="3"/>'
                          f'<text x="{ex - 230:.1f}" y="{ly - 10 + r * .44:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="{r * 1.2:.0f}" fill="#fff">{n}</text>')
            labels.append(f'<text x="{ex - 200:.1f}" y="{ly:.1f}" text-anchor="start" font-family="Georgia,serif" font-size="{big}" fill="#18263a" {HALO}>{text}</text>')
        o += labels + badges

    mi = m["miles"]
    lat0 = (S + N) / 2
    bar = abs(P(lat0, W)[0] - P(lat0, W + mi * 1.609344 / (111.32 * math.cos(math.radians(lat0))))[0])
    sx, sy = OUT_W - 50 - bar, OUT_H - 40
    ax = OUT_W - 56
    o.append(f'<g transform="translate({ax} 70)" fill="#18263a"><path d="M0,-28 L11,10 L0,3 L-11,10 Z"/><text y="36" text-anchor="middle" font-size="20" font-family="Georgia,serif">N</text></g>')
    lab = f"{mi:g} mile" + ("" if mi <= 1 else "s")
    o.append(f'<g font-size="17" fill="#2b2f35"><rect x="{sx - 14:.0f}" y="{sy - 34}" width="{bar + 28:.0f}" height="50" rx="5" fill="#f7f6f2" fill-opacity=".85"/>'
             f'<line x1="{sx:.1f}" y1="{sy}" x2="{sx + bar:.1f}" y2="{sy}" stroke="#2b2f35" stroke-width="3"/>'
             f'<line x1="{sx:.1f}" y1="{sy - 7}" x2="{sx:.1f}" y2="{sy + 7}" stroke="#2b2f35" stroke-width="3"/>'
             f'<line x1="{sx + bar:.1f}" y1="{sy - 7}" x2="{sx + bar:.1f}" y2="{sy + 7}" stroke="#2b2f35" stroke-width="3"/>'
             f'<text x="{sx:.1f}" y="{sy - 12}">0</text><text x="{sx + bar:.1f}" y="{sy - 12}" text-anchor="end">{lab}</text></g>')
    attr = "Streets: Esri, HERE, Garmin, © OpenStreetMap contributors" if m["base"] == "streets" else "Relief: Esri, USGS · Roads: © OpenStreetMap contributors"
    o.append(f'<text x="12" y="{OUT_H - 12}" font-size="14" fill="#4a4f57" {HALO}>{attr}</text>')
    o.append("</svg>")
    open(f"{name}.svg", "w").write("\n".join(o))
    print(name, OUT_W, "x", OUT_H, f"{len(chr(10).join(o)) // 1024} KB")

json.dump(numbers, open("numbers.json", "w"), indent=1)
