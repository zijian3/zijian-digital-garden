from collections import deque
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


OUTPUT = Path(__file__).with_suffix(".png")
TILE = 25
COLS = 50
ROWS = 30
ORIGIN = (75, 320)

COLORS = {
    "wall": "#34473f",
    "floor": "#e8eee8",
    "hidden_path": "#c7b6ce",
    "return_path": "#d4d9bc",
    "root": "#8a6a4a",
    "home": "#b5a18a",
    "entrance": "#317c73",
    "water": "#90c5d1",
    "market": "#dc9b77",
    "mask": "#b29bc1",
    "medicine": "#a9bd84",
    "theater": "#9d8a9e",
    "festival": "#ead28e",
    "altar": "#d6a185",
}


def font(size, bold=False):
    candidates = [
        Path("C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc"),
        Path("C:/Windows/Fonts/simhei.ttf"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


grid = [["wall" for _ in range(COLS)] for _ in range(ROWS)]


def paint(x1, y1, x2, y2, kind):
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            grid[y][x] = kind


# The entrance turns twice; the inhabited cave opens around a solid banyan root.
floor_rows = {
    1: [(5, 6)],
    2: [(5, 6)],
    3: [(5, 8)],
    4: [(7, 8)],
    5: [(7, 8)],
    6: [(7, 10)],
    7: [(9, 10)],
    8: [(9, 10)],
    9: [(6, 27)],
    10: [(4, 30)],
    11: [(3, 31)],
    12: [(3, 32)],
    13: [(3, 32)],
    14: [(3, 32)],
    15: [(3, 32)],
    16: [(4, 32)],
    17: [(5, 34), (39, 45)],
    18: [(7, 47)],
    19: [(9, 48)],
    20: [(11, 48)],
    21: [(13, 48)],
    22: [(16, 48)],
    23: [(22, 48)],
    24: [(25, 48)],
    25: [(38, 48)],
    26: [(41, 48)],
    27: [(42, 48)],
}
for y, spans in floor_rows.items():
    for x1, x2 in spans:
        paint(x1, y, x2, y, "floor")

paint(16, 11, 20, 11, "root")
paint(15, 12, 21, 17, "root")
paint(17, 18, 19, 18, "root")
paint(32, 13, 34, 16, "root")
paint(33, 17, 35, 17, "root")
paint(32, 19, 35, 19, "root")

paint(29, 17, 32, 18, "hidden_path")
paint(36, 18, 39, 19, "hidden_path")
paint(29, 23, 38, 24, "return_path")

paint(5, 1, 5, 1, "entrance")
paint(5, 11, 8, 12, "water")
paint(7, 14, 11, 16, "market")
paint(4, 16, 5, 17, "home")
paint(10, 18, 11, 19, "home")
paint(24, 10, 25, 11, "home")
paint(23, 20, 24, 21, "home")
paint(29, 11, 30, 12, "home")
paint(24, 13, 28, 14, "medicine")
paint(25, 16, 29, 17, "mask")
paint(39, 18, 43, 20, "theater")
paint(42, 22, 47, 24, "festival")
paint(44, 26, 47, 27, "altar")

reachable = {(5, 1)}
queue = deque(reachable)
while queue:
    x, y = queue.popleft()
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if 0 <= nx < COLS and 0 <= ny < ROWS and (nx, ny) not in reachable:
            if grid[ny][nx] not in ("wall", "root"):
                reachable.add((nx, ny))
                queue.append((nx, ny))
unreachable = [
    (x, y)
    for y, row in enumerate(grid)
    for x, kind in enumerate(row)
    if kind not in ("wall", "root") and (x, y) not in reachable
]
assert not unreachable, unreachable

image = Image.new("RGB", (1400, 1150), "#f6f8f5")
draw = ImageDraw.Draw(image)
draw.text((75, 35), "羽隐村 · 榕树下的主根短环巷", fill="#26372e", font=font(35, True))
draw.text((75, 85), "树洞入口 / 转折窄道 / 围根生活区 / 根幕后祭典区", fill="#5a6b60", font=font(18))

sx, sy = 75, 132
surface = [
    "....rrrr....",
    "..rggggggr..",
    ".rggggggggr.",
    ".rgggttgggr.",
    "..rggtEgggr.",
    "....rrrr....",
]
surface_colors = {".": "#dcead8", "r": "#90745a", "g": "#7ba776", "t": "#6a503c", "E": "#263f38"}
for y, row in enumerate(surface):
    for x, code in enumerate(row):
        box = (sx + x * TILE, sy + y * TILE, sx + (x + 1) * TILE, sy + (y + 1) * TILE)
        draw.rectangle(box, fill=surface_colors[code], outline="#f4f7f1", width=1)
draw.text((75, 289), "地表：气根围住树洞", fill="#355148", font=font(18, True))
draw.text((405, 132), "空间体验", fill="#26372e", font=font(21, True))
draw.text((405, 171), "先收：窄根道转两次弯，隐藏地下村庄", fill="#37544b", font=font(19))
draw.text((405, 210), "再放：看见围主根而居的人家与村口集市", fill="#64766b", font=font(19))
draw.text((405, 249), "再探：根幕背后有祭典区，两条小路回接", fill="#a46d41", font=font(19, True))

for y, row in enumerate(grid):
    for x, kind in enumerate(row):
        x1 = ORIGIN[0] + x * TILE
        y1 = ORIGIN[1] + y * TILE
        draw.rectangle(
            (x1, y1, x1 + TILE, y1 + TILE),
            fill=COLORS[kind],
            outline="#c2cec4" if kind != "wall" else "#455a4f",
            width=1,
        )


def tile_text(x1, y1, x2, y2, value, size=18):
    box = (
        ORIGIN[0] + x1 * TILE,
        ORIGIN[1] + y1 * TILE,
        ORIGIN[0] + (x2 + 1) * TILE,
        ORIGIN[1] + (y2 + 1) * TILE,
    )
    draw.text(
        ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2),
        value,
        anchor="mm",
        fill="#26372e",
        font=font(size, True),
    )


tile_text(5, 11, 8, 12, "水窖")
tile_text(7, 14, 11, 16, "集市")
tile_text(24, 13, 28, 14, "药房")
tile_text(25, 16, 29, 17, "面具匠")
tile_text(39, 18, 43, 20, "影幕剧场", 16)
tile_text(42, 22, 47, 24, "羽冠祭坪", 16)
tile_text(44, 26, 47, 27, "祭台")
for x1, y1, x2, y2 in [
    (4, 16, 5, 17), (10, 18, 11, 19), (24, 10, 25, 11),
    (23, 20, 24, 21), (29, 11, 30, 12),
]:
    tile_text(x1, y1, x2, y2, "住", 17)

draw.text((ORIGIN[0] + 18.5 * TILE, ORIGIN[1] + 14.5 * TILE), "地下主根",
          anchor="mm", fill="#f7f9f3", font=font(20, True))
draw.text((ORIGIN[0] + 15 * TILE, ORIGIN[1] + 9 * TILE), "上绕路", fill="#426153", font=font(17, True))
draw.text((ORIGIN[0] + 14 * TILE, ORIGIN[1] + 20 * TILE), "下绕路", fill="#426153", font=font(17, True))
draw.text((ORIGIN[0] + 33 * TILE, ORIGIN[1] + 8 * TILE), "羽饰小路 →", fill="#f7f9f3", font=font(18, True))
draw.text((ORIGIN[0] + 29 * TILE, ORIGIN[1] + 26 * TILE), "村民回村小路 →", fill="#f7f9f3", font=font(17, True))
draw.text((ORIGIN[0] + 11 * TILE, ORIGIN[1] + 1 * TILE), "树洞入口 ↓", fill="#f7f9f3", font=font(17, True))
draw.text((ORIGIN[0] + 11 * TILE, ORIGIN[1] + 3 * TILE), "转折窄根道", fill="#f7f9f3", font=font(17, True))

legend = [
    ("wall", "洞壁"), ("floor", "可走"), ("root", "榕根"),
    ("hidden_path", "羽饰小路"), ("return_path", "回村小路"),
    ("home", "民居"), ("water", "水窖"), ("market", "集市"),
    ("mask", "面具"), ("medicine", "药房"), ("theater", "剧场"),
    ("festival", "祭坪"), ("altar", "祭台"),
]
for i, (kind, label) in enumerate(legend):
    col = i % 7
    row = i // 7
    x = 75 + col * 185
    y = 1085 + row * 30
    draw.rectangle((x, y, x + 19, y + 19), fill=COLORS[kind], outline="#789082", width=1)
    draw.text((x + 27, y - 2), label, fill="#40554a", font=font(16))

image.save(OUTPUT)
print(OUTPUT)
