"""
make-web-images.py
==================

The original artwork files in images/ are huge (some PNGs are 20 MB), which
would make the website painfully slow. This script makes small copies that
the website actually shows:

    images/paintings/floral-aura.png              <- original (untouched)
    images/web/paintings/floral-aura.jpg          <- big version for the lightbox
    images/web/paintings/floral-aura-thumb.jpg    <- small version for the grid

HOW TO USE (whenever you add or replace artwork):

    1. Put the original file in the right folder, e.g. images/paintings/
    2. Run:   python make-web-images.py
    3. Copy the HTML line it prints for the new image into the gallery page
       (e.g. paintings/index.html), wherever you want it to appear.

Requires Python with the Pillow package (pip install pillow).
Files that are already up to date are skipped, so it is safe to re-run.
"""

from pathlib import Path
from PIL import Image, ImageOps

Image.MAX_IMAGE_PIXELS = None  # allow very large scans

FOLDERS = ["paintings", "paper-pulp", "works-on-paper-and-prints", "nikon-coolpix-4600"]
LARGE_SIZE = 2000  # longest side, in pixels, for the lightbox version
THUMB_SIZE = 1000  # longest side, in pixels, for the grid version
EXTENSIONS = {".png", ".jpg", ".jpeg"}

root = Path(__file__).parent / "images"
done = set()

for folder in FOLDERS:
    print(f"\n<!-- {folder} -->")
    for src in sorted((root / folder).rglob("*")):
        if src.suffix.lower() not in EXTENSIONS:
            continue

        relative = src.relative_to(root).with_suffix("")  # e.g. paintings/floral-aura
        if relative in done:  # e.g. life.jpg and life.png would both become life.jpg
            print(f"<!-- skipped {src.name}: another file with the same name was used -->")
            continue
        done.add(relative)
        large = root / "web" / relative.with_suffix(".jpg")
        thumb = root / "web" / relative.parent / (relative.name + "-thumb.jpg")

        image = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        ratio = image.width / image.height

        if not thumb.exists() or thumb.stat().st_mtime < src.stat().st_mtime:
            large.parent.mkdir(parents=True, exist_ok=True)
            for path, size in [(large, LARGE_SIZE), (thumb, THUMB_SIZE)]:
                copy = image.copy()
                copy.thumbnail((size, size))
                copy.save(path, quality=85, optimize=True, progressive=True)

        # A ready-to-paste line for the gallery page.
        title = relative.name.replace("-", " ").replace("_", " ").title()
        web = f"../images/web/{relative.as_posix()}"
        print(
            f'<a href="{web}.jpg" style="--ratio: {ratio:.3f}">'
            f'<img src="{web}-thumb.jpg" alt="{title}" loading="lazy"></a>'
        )
