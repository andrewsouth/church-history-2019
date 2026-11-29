"""Shared settings for the maps: the whole road trip, the two regions, and the two walking towns (Palmyra and Nauvoo).

bbox is (west, east, south, north) in degrees. zoom is the tile zoom level. base is the Esri tile service.
kind "relief" maps draw the bus route; kind "town" maps (light gray streets) number the sights on foot.
Each place in ../data/trip.json names the map it is numbered on in its "map" field.
hubs: towns that have their own map, shown on a region map as one marker (place id, label, sub-label, dx, dy, anchor).
pointers: places just off a town map, drawn as an arrow at the edge (place id, label).
"""
BASES = {"relief": "World_Shaded_Relief", "streets": "Canvas/World_Light_Gray_Base"}

MAPS = {
    "overview": {"bbox": (-116.0, -72.0, 37.8, 46.6), "zoom": 6, "base": "relief", "width": 1400, "kind": "overview", "miles": 200},
    "east": {"bbox": (-82.1, -76.4, 40.95, 43.5), "zoom": 8, "base": "relief", "width": 1400, "kind": "region", "miles": 25,
             "hubs": [("palmyra-village", "Palmyra", "Stops 1 to 8, Days 3 to 5", -14, 36, "end")]},
    "west": {"bbox": (-96.6, -90.25, 38.7, 41.6), "zoom": 8, "base": "relief", "width": 1400, "kind": "region", "miles": 25,
             "hubs": [("nauvoo-temple", "Nauvoo", "Stops 1 to 8, Days 7 to 9", -16, -30, "end")]},
    "palmyra": {"bbox": (-77.258, -77.214, 43.032, 43.0725), "zoom": 15, "base": "streets", "width": 1100, "kind": "town", "miles": 0.5,
                "pointers": [("hill-cumorah", "Hill Cumorah, 2 miles south"), ("harris-farm", "Martin Harris Farm, 1 mile north")]},
    "nauvoo": {"bbox": (-91.399, -91.379, 40.538, 40.556), "zoom": 16, "base": "streets", "width": 1100, "kind": "town", "miles": 0.25},
}
