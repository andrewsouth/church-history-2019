"""Settings for the Church History Road Trip 2019 site, built with trip-kit (../travel/trip-kit).

Everything here is about this trip; the code that builds the pages, photos, and maps is shared in trip-kit.
Run from this folder:  python3 build.py   (see build.py for the other steps).
"""

# ---- Site
SITE = "https://andrewsouth.github.io/church-history-2019/"
DESC = "The South family's two-week Church history road trip in the family bus, 2019: Palmyra, Kirtland, Nauvoo, Carthage, the Missouri sites, and Winter Quarters."
BRAND = "Church History 2019"
OG_IMAGE = "nauvootemple.jpg"      # social-preview photo, in images/

PAGES = [("index.html", "Tour"), ("east.html", "Palmyra to Kirtland"), ("west.html", "Nauvoo to Winter Quarters"), ("journal.html", "Journal")]
REGION_PAGES = {"east": "east.html", "west": "west.html"}
TRIM = "2-Week Church History Road Trip"


def post_title(t):
    """Short blog post titles for the links."""
    t = t.replace(TRIM, "").strip(" -")
    return t.replace("(The Church of Jesus Christ of Latter-day Saints)", "").replace(" (Adam-ondi-ahman, Far West, Liberty Jail, Independence)", "").strip() or "Overview"


def no_base(day): return ""      # the itinerary leaves "Overnight" blank when a day has no base


MAP_CREDITS = "Maps: relief and street basemaps by Esri (with USGS, HERE, and Garmin); roads © OpenStreetMap contributors, routed with OSRM."

# ---- Photos
# PICKS maps a short name to (post number, photo number) in data/blog-posts.json (posts sorted by date,
# photos in the order they appear in the post). Post 0 is the overview, whose photos are the best group shot at each site.
# To swap a photo, change its pair, move the old JPEG to the Trash, and run  python3 build.py photos
PICKS = {
    # overview: one group photo per site
    "cumorahvc": (0, 0), "moroni": (0, 1), "loghome": (0, 2), "grove": (0, 3), "harris": (0, 5), "alvin": (0, 6),
    "palmyratemple": (0, 7), "whitneystore": (0, 9), "kirtlandtemple": (0, 10), "johnson": (0, 11), "nauvootemple": (0, 12),
    "pastimes": (0, 13), "carthage": (0, 14), "adam": (0, 15), "farwest": (0, 16), "liberty": (0, 17), "wqtemple": (0, 21),
    # Days 1 to 4: the drive and Palmyra
    "bus": (1, 1), "inbus": (1, 6), "feet": (1, 13), "dinners": (1, 17), "pool": (1, 19),
    "cumorahpath": (1, 36), "fourcorners": (1, 62),
    # Day 5
    "templecouple": (1, 71), "grandin": (1, 74), "press": (1, 84), "journals": (1, 112), "grovepath": (1, 111),
    # Day 5 evening and Day 6: Niagara and Kirtland
    "niagarafam": (2, 2), "whitneyhome": (2, 13), "sawmill": (2, 30), "templedoor": (2, 54), "rock": (2, 68),
    # Days 7 to 9: Nauvoo and Carthage
    "wagon": (3, 8), "performers": (3, 13), "nauvootower": (3, 22), "lastride": (3, 25), "show": (3, 44),
    "churchbus": (3, 50), "culturalhall": (3, 53), "bread": (3, 63), "school": (3, 72), "brickyard": (3, 76), "blacksmith": (3, 81),
    "register": (3, 86), "bonnets": (3, 96), "stilts": (3, 111), "cemetery": (3, 114), "flood": (3, 117),
    # Days 9 and 10: Missouri
    "waffle": (4, 26), "science": (4, 32), "unionstation": (4, 53), "wwi": (4, 58), "bbq": (4, 64), "wagons": (4, 73), "templelot": (4, 80),
    # Days 11 and 12
    # extras so each day's strip fills its grid (5 or 9 photos)
    "stones": (1, 47), "kickball": (1, 49), "pizza": (1, 96), "framehome": (1, 105), "kirtlandinside": (2, 47), "translate": (2, 58),
    "familyliving": (3, 55), "horseshoe": (3, 85), "eyeswest": (3, 125), "skyline": (4, 62), "kcpool": (4, 85),
    "busind": (0, 19), "waitgrass": (5, 17), "waittable": (5, 18),
    "sonic": (5, 3), "trailcenter": (5, 4), "handcart": (5, 6), "wqbus": (5, 14), "tire": (5, 19), "sleepbus": (5, 20),
}

# Photo for each numbered stop
STOP_PHOTO = {"hill-cumorah": "moroni", "palmyra-temple": "palmyratemple", "alvin-grave": "alvin", "harris-farm": "harris",
              "four-corners": "fourcorners", "grandin": "grandin", "smith-farm": "loghome", "sacred-grove": "grove", "niagara": "niagarafam",
              "kirtland": "kirtlandtemple", "johnson-farm": "johnson", "nauvoo-vc": "wagon", "nauvoo-temple": "nauvootemple",
              "cultural-hall": "culturalhall", "family-living": "bread", "pendleton": "school", "webb": "blacksmith", "pastimes": "pastimes",
              "smith-cemetery": "cemetery", "carthage": "carthage", "adam-ondi-ahman": "adam", "far-west": "farwest", "liberty-jail": "liberty",
              "union-station": "unionstation", "independence": "templelot", "winter-quarters": "wqtemple"}

# ---- Maps
# The whole road trip, the two regions, and the two walking towns (Palmyra and Nauvoo).
# "relief" maps draw the bus route; "town" maps (light gray streets) number the sights on foot.
# Each place in data/trip.json names the map it is numbered on in its "map" field (MAP_MARKERS = "scaled").
# Sights are numbered per region (east, west) in the order the days visit them, across that region's maps:
# Palmyra 1 to 8, then Niagara, Kirtland, and Hiram on the east map; Nauvoo first, then Carthage and Missouri on the west map.
# hubs: towns that have their own map, shown on a region map as one marker (place id, label, sub-label, dx, dy, anchor).
# pointers: places just off a town map, drawn as an arrow at the edge (place id, label).
# bbox is (west, east, south, north); scale is the scale-bar length in miles. See trip-kit/tripkit/maps.py for all keys.
MAP_MARKERS = "scaled"
MAPS = {
    "overview": {"bbox": (-116.0, -72.0, 37.8, 46.6), "zoom": 6, "base": "relief", "width": 1400, "kind": "overview", "scale": 200,
                 "routes": "*",
                 "hubs": [("home", "Home", "Eastern Idaho", 18, 8, "start"),
                          ("palmyra-village", "Palmyra", "Days 3 to 5", 16, 10, "start"),
                          ("niagara", "Niagara Falls", "Day 5", -4, -40, "middle"),
                          ("kirtland", "Kirtland", "Day 6", 0, 36, "middle"),
                          ("nauvoo-temple", "Nauvoo", "Days 7 to 9", 18, -14, "start"),
                          ("union-station", "Kansas City", "Days 9 and 10", -18, 26, "end"),
                          ("winter-quarters", "Winter Quarters", "Day 11", -18, -16, "end")]},
    "east": {"bbox": (-82.1, -76.4, 40.95, 43.5), "zoom": 8, "base": "relief", "width": 1400, "kind": "region", "scale": 25,
             "routes": "*", "hubs": [("palmyra-village", "Palmyra", "Stops 1 to 8, Days 3 to 5", -14, 36, "end")]},
    "west": {"bbox": (-96.6, -90.25, 38.7, 41.6), "zoom": 8, "base": "relief", "width": 1400, "kind": "region", "scale": 25,
             "routes": "*", "hubs": [("nauvoo-temple", "Nauvoo", "Stops 1 to 8, Days 7 to 9", -16, -30, "end")]},
    "palmyra": {"bbox": (-77.258, -77.214, 43.032, 43.0725), "zoom": 15, "base": "streets", "width": 1100, "kind": "town", "scale": 0.5,
                "region": "east",
                "pointers": [("hill-cumorah", "Hill Cumorah, 2 miles south"), ("harris-farm", "Martin Harris Farm, 1 mile north")]},
    "nauvoo": {"bbox": (-91.399, -91.379, 40.538, 40.556), "zoom": 16, "base": "streets", "width": 1100, "kind": "town", "scale": 0.25,
               "region": "west"},
}
OVERVIEW_LABELS = [
    ('font-size="15" letter-spacing="4" fill="#3b4452" opacity=".55"',
     [(44.6, -107.2, "WYOMING"), (41.6, -99.6, "NEBRASKA"), (42.1, -93.4, "IOWA"), (40.15, -89.3, "ILLINOIS"),
      (40.3, -86.1, "INDIANA"), (40.3, -82.7, "OHIO"), (42.2, -76.0, "NEW YORK"), (44.9, -114.6, "IDAHO")]),
    ('font-size="16" font-style="italic" letter-spacing="2" fill="#4d6a86" opacity=".85"',
     [(42.25, -81.2, "Lake Erie"), (44.9, -86.8, "Lake Michigan")]),
]
SCALE_BAR = {"km_per_unit": 1.609344, "label": lambda d: f"{d:g} mile" + ("" if d <= 1 else "s"), "bottom": 40}
ATTRIBUTION = {"streets": "Streets: Esri, HERE, Garmin, © OpenStreetMap contributors"}

# Label positions: place id -> (dx, dy, anchor). Anything not listed goes to the right.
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

# ---- Routes (python3 build.py routes): the bus route from the public OSRM router.
# Points are (lat, lon). "Home" is a generic point in Idaho Falls (not the house).
# Walking and short local drives in Palmyra, Kirtland, Nauvoo, and Kansas City are not routed.
ROUTE_POINTS = {
    "home": (43.4917, -112.0339), "palmyra": (43.0639, -77.2331), "niagara": (43.0862, -79.0684), "kirtland": (41.6287, -81.3606),
    "hiram": (41.2960, -81.1678), "nauvoo": (40.5505, -91.3844), "carthage": (40.4156, -91.1388), "adam": (39.9799, -93.9529),
    "farwest": (39.6714, -94.1306), "liberty": (39.2485, -94.4206), "kc": (39.0844, -94.5840), "independence": (39.0903, -94.4270),
    "wq": (41.3350, -95.9650),
}
# key: (stops in order, label)
ROUTE_SEGMENTS = {
    "out": (["home", "palmyra"], "Days 1 to 3: Idaho to Palmyra"),
    "d5": (["palmyra", "niagara", "kirtland"], "Day 5: Palmyra to Niagara Falls and Kirtland"),
    "d6": (["kirtland", "hiram", "nauvoo"], "Days 6 and 7: Kirtland to Hiram and Nauvoo"),
    "d9": (["nauvoo", "carthage", "adam", "farwest", "liberty", "kc"], "Day 9: Carthage and the Missouri sites"),
    "d10": (["kc", "independence", "kc"], "Day 10: Independence"),
    "d11": (["kc", "wq"], "Day 11: Kansas City to Winter Quarters"),
    "home": (["wq", "home"], "Days 11 and 12: home"),
}
ROUTE_UNITS = "miles"
ROUTE_DIGITS = 4
ROUTE_TIMEOUT = 120
