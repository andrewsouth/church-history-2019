"""Download the chosen photos from the family blog into images/<name>.jpg (max 1600 px).

Run from the repo root:  python3 tools/photos.py
PICKS maps a short name to (post number, photo number) in data/blog-posts.json (posts sorted by date,
photos in the order they appear in the post). Post 0 is the overview, whose photos are the best group shot at each site.
To swap a photo, change its pair, move the old JPEG to the Trash, and rerun.
python3 here has no HTTPS certificates set up, so this fetches through curl.
"""
import io
import json
import pathlib
import re
import subprocess

from PIL import Image, ImageOps

here = pathlib.Path(__file__).resolve().parent.parent
posts = json.loads((here / "data" / "blog-posts.json").read_text())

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

credits = []
for name, (pi, ii) in PICKS.items():
    post = posts[pi]
    url = re.sub(r"/(s\d+(-h)?|w\d+-h\d+)/", "/s1600/", post["images"][ii])
    out = here / "images" / f"{name}.jpg"
    credits.append({"name": name, "post": post["title"], "url": post["url"]})
    if out.exists():
        continue
    raw = subprocess.run(["curl", "-s", "-f", "-L", url], capture_output=True, check=True).stdout
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
    im.thumbnail((1600, 1600))
    im.save(out, quality=78, optimize=True, progressive=True)
    print(name, im.size, f"{out.stat().st_size // 1024} KB")
(here / "images" / "credits.json").write_text(json.dumps(credits, indent=1))
