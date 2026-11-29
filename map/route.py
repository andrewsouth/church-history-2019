"""Fetch the bus route from the public OSRM router into route.json.

Run from this folder:  python3 route.py
Points are (lat, lon). "Home" is a generic point in Idaho Falls (not the house).
Walking and short local drives in Palmyra, Kirtland, Nauvoo, and Kansas City are not routed.
"""
import json
import subprocess
import time

P = {
    "home": (43.4917, -112.0339), "palmyra": (43.0639, -77.2331), "niagara": (43.0862, -79.0684), "kirtland": (41.6287, -81.3606),
    "hiram": (41.2960, -81.1678), "nauvoo": (40.5505, -91.3844), "carthage": (40.4156, -91.1388), "adam": (39.9799, -93.9529),
    "farwest": (39.6714, -94.1306), "liberty": (39.2485, -94.4206), "kc": (39.0844, -94.5840), "independence": (39.0903, -94.4270),
    "wq": (41.3350, -95.9650),
}
# key: (stops in order, label)
SEG = {
    "out": (["home", "palmyra"], "Days 1 to 3: Idaho to Palmyra"),
    "d5": (["palmyra", "niagara", "kirtland"], "Day 5: Palmyra to Niagara Falls and Kirtland"),
    "d6": (["kirtland", "hiram", "nauvoo"], "Days 6 and 7: Kirtland to Hiram and Nauvoo"),
    "d9": (["nauvoo", "carthage", "adam", "farwest", "liberty", "kc"], "Day 9: Carthage and the Missouri sites"),
    "d10": (["kc", "independence", "kc"], "Day 10: Independence"),
    "d11": (["kc", "wq"], "Day 11: Kansas City to Winter Quarters"),
    "home": (["wq", "home"], "Days 11 and 12: home"),
}
out = {}
for k, (seq, label) in SEG.items():
    co = ";".join(f"{P[s][1]},{P[s][0]}" for s in seq)
    url = f"https://router.project-osrm.org/route/v1/driving/{co}?overview=full&geometries=geojson"
    d = json.loads(subprocess.run(["curl", "-s", "-A", "trip-map-builder/1.0", url], capture_output=True, text=True, timeout=120).stdout)
    r = d["routes"][0]
    out[k] = {"label": label, "coords": [[round(x, 4), round(y, 4)] for x, y in r["geometry"]["coordinates"]],
              "miles": round(r["distance"] / 1609.34), "hours": round(r["duration"] / 3600, 1),
              "legs": [round(l["distance"] / 1609.34) for l in r["legs"]]}
    print(k, out[k]["miles"], "mi", out[k]["hours"], "h", out[k]["legs"])
    time.sleep(1.2)
print("total", sum(v["miles"] for v in out.values()), "miles")
json.dump({"points": P, "routes": out}, open("route.json", "w"))
