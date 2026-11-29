# Church History Road Trip 2019

The South family's two-week Church history road trip in the family bus (May 26 to June 6, 2019), rebuilt as a small website from the family blog. Tour page, Palmyra to Kirtland, Nauvoo to Winter Quarters, and a journal that links every original post.

```bash
python3 build.py                  # rebuild the pages from src/ and data/trip.json
python3 tools/photos.py           # fetch any new photo picks from the blog
cd map && python3 tiles.py && python3 build_map.py    # redraw the maps
```
