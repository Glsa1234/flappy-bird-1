"""Generate the Dumpling Dash app icons from the in-game pixel sprite.

Run from the repo root:  python3 scripts/make_icons.py
Needs Pillow (pip install pillow). Writes PNGs into icons/.
"""
from math import hypot
from pathlib import Path
from PIL import Image, ImageDraw

PAL = {
    "o": "#3a1a0c", "w": "#fff3dc", "s": "#e9c99a", "p": "#d4a86e",
    "e": "#2a1208", "c": "#ff9a8a", "m": "#9a2a1a",
}
DUMPLING = [
    ".....oooooo.....",
    "...oowpwpwpoo...",
    "..owwpwpwpwwso..",
    ".owwwwwwwwwwwso.",
    "owwweewwwweewsso",
    "owwweewwwweewsso",
    "owcwwwwmmwwwcsso",
    "owwwwwwmmwwwwsso",
    "owwwwwwwwwwwssso",
    ".owwwwwwwwwssso.",
    "..oooooooooooo..",
]
BG, RING1, RING2, SHADOW, STEAM = "#b8282a", "#cc3430", "#de4836", "#7a1618", "#fff3dc"
# steam wisps, (dx, dy) in sprite cells relative to the dumpling's top-left
WISPS = [(4, -2), (5, -3), (5, -4), (4, -5),
         (8, -2), (8, -3), (9, -4), (9, -5), (8, -6),
         (11, -2), (12, -3), (12, -4), (11, -5)]


def make(size, cell, path, steam=True, rings=True):
    n = size // cell
    off = (size - n * cell) // 2
    img = Image.new("RGB", (size, size), BG)
    d = ImageDraw.Draw(img)

    def px(x, y, col):
        if 0 <= x < n and 0 <= y < n:
            d.rectangle([off + x * cell, off + y * cell,
                         off + (x + 1) * cell - 1, off + (y + 1) * cell - 1], fill=col)

    cx = cy = n / 2
    if rings:
        for y in range(n):
            for x in range(n):
                r = hypot(x + 0.5 - cx, y + 0.5 - cy)
                if r <= n * 0.32:
                    px(x, y, RING2)
                elif r <= n * 0.44:
                    px(x, y, RING1)
    x0 = round(cx - 8)
    y0 = round(cy - 5.5) + (1 if steam else 0)
    if steam:
        for dx, dy in WISPS:
            px(x0 + dx, y0 + dy, STEAM)
    for x in range(x0 + 2, x0 + 14):
        px(x, y0 + 11, SHADOW)
    for y, row in enumerate(DUMPLING):
        for x, ch in enumerate(row):
            if ch != ".":
                px(x0 + x, y0 + y, PAL[ch])
    img.save(path)


out = Path(__file__).resolve().parent.parent / "icons"
out.mkdir(exist_ok=True)
make(512, 22, out / "icon-512.png")
make(192, 8, out / "icon-192.png")
make(512, 16, out / "maskable-512.png")       # dumpling inside the maskable safe zone
make(192, 6, out / "maskable-192.png")
make(180, 8, out / "apple-touch-icon.png")
make(32, 2, out / "favicon-32.png", steam=False, rings=False)
print("icons written to", out)
