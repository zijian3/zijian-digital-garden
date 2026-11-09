from collections import deque
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


OUTPUT = Path(__file__).with_suffix(".png")
TILE = 24
COLS = 54
ROWS = 15
SURFACE_ORIGIN = (92, 210)
UNDERGROUND_ORIGIN = (92, 665)

COLORS = {
    "forest": "#d8e5d4",
    "wall": "#354941",
    "path": "#edf1e8",
    "root": "#816548",
    "home": "#c3a58d",
    "market": "#df9b72",
    "water": "#8ec4d0",
    "medicine": "#9fbd80",
    "watch": "#658a76",
    "prep": "#e3ca7d",
    "storage": "#a99379",
    "mask": "#b59ac2",
    "archive": "#d2b66f",
    "theater": "#93849a",
    "festival": "#ead18b",
    "altar": "#ce987d",
    "stairs": "#4d817a",
    "ramp": "#a7b784",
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


def make_grid(background):
    return [[background for _ in range(COLS)] for _ in range(ROWS)]


def paint(grid, x1, y1, x2, y2, kind):
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            grid[y][x] = kind


surface = make_grid("forest")
underground = make_grid("wall")

# Surface: a small but inhabited village wrapped around the same central trunk.
paint(surface, 2, 7, 48, 9, "path")
paint(surface, 7, 4, 14, 10, "path")
paint(surface, 18, 3, 36, 11, "path")
paint(surface, 39, 5, 51, 11, "path")
paint(surface, 24, 1, 29, 13, "root")
paint(surface, 22, 5, 31, 10, "root")
paint(surface, 18, 11, 23, 14, "path")
paint(surface, 30, 11, 39, 14, "path")
paint(surface, 18, 14, 39, 14, "path")
paint(surface, 2, 6, 5, 7, "watch")
paint(surface, 8, 4, 12, 5, "home")
paint(surface, 7, 9, 11, 10, "home")
paint(surface, 14, 6, 19, 8, "market")
paint(surface, 17, 9, 20, 10, "home")
paint(surface, 34, 4, 38, 6, "water")
paint(surface, 39, 6, 44, 8, "medicine")
paint(surface, 46, 7, 51, 10, "prep")
paint(surface, 21, 11, 24, 13, "home")
paint(surface, 30, 10, 33, 12, "home")
paint(surface, 20, 6, 22, 8, "stairs")
paint(surface, 34, 7, 36, 9, "ramp")

# Underground: a broader root city with an asymmetric loop and two return routes.
for y, spans in {
    2: [(18, 35)],
    3: [(9, 43)],
    4: [(5, 47)],
    5: [(3, 50)],
    6: [(3, 51)],
    7: [(4, 51)],
    8: [(4, 51)],
    9: [(5, 50)],
    10: [(7, 49)],
    11: [(10, 47)],
    12: [(15, 44)],
}.items():
    for x1, x2 in spans:
        paint(underground, x1, y, x2, y, "path")

paint(underground, 24, 1, 29, 13, "root")
paint(underground, 21, 4, 32, 10, "root")
paint(underground, 18, 12, 23, 14, "path")
paint(underground, 30, 12, 36, 14, "path")
paint(underground, 18, 14, 36, 14, "path")
paint(underground, 20, 2, 22, 4, "stairs")
paint(underground, 34, 2, 36, 4, "ramp")
paint(underground, 6, 4, 10, 6, "home")
paint(underground, 5, 8, 9, 10, "home")
paint(underground, 12, 3, 16, 5, "storage")
paint(underground, 12, 8, 17, 10, "home")
paint(underground, 34, 5, 39, 7, "mask")
paint(underground, 39, 4, 44, 6, "archive")
paint(underground, 35, 9, 41, 11, "theater")
paint(underground, 43, 7, 50, 10, "festival")
paint(underground, 45, 11, 49, 12, "altar")


def assert_connected(grid, starts, blocked):
    reachable = set(starts)
    queue = deque(starts)
    while queue:
        x, y = queue.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < COLS and 0 <= ny < ROWS and (nx, ny) not in reachable:
                if grid[ny][nx] not in blocked:
                    reachable.add((nx, ny))
                    queue.append((nx, ny))
    walkable = {
        (x, y)
        for y, row in enumerate(grid)
        for x, kind in enumerate(row)
        if kind not in blocked
    }
    assert walkable <= reachable, sorted(walkable - reachable)


assert_connected(surface, [(2, 7)], {"forest", "root"})
assert_connected(underground, [(20, 2), (34, 2)], {"wall", "root"})

image = Image.new("RGB", (1480, 1140), "#f5f7f2")
draw = ImageDraw.Draw(image)
draw.text((92, 36), "羽隐村 · 地表前村与地下根城", fill="#24372f", font=font(36, True))
draw.text(
    (92, 88),
    "小型遮蔽聚落在上，更广的生活根城在下；同一主榕对齐，两条日常路线形成上下回环",
    fill="#52685c",
    font=font(19),
)


def draw_grid(grid, origin, title, subtitle):
    ox, oy = origin
    draw.text((ox, oy - 58), title, fill="#263a31", font=font(25, True))
    draw.text((ox + 175, oy - 53), subtitle, fill="#66786e", font=font(17))
    for y, row in enumerate(grid):
        for x, kind in enumerate(row):
            x1 = ox + x * TILE
            y1 = oy + y * TILE
            outline = "#b8c6bb" if kind not in ("wall", "forest") else "#607269"
            draw.rectangle(
                (x1, y1, x1 + TILE, y1 + TILE),
                fill=COLORS[kind],
                outline=outline,
                width=1,
            )


def tile_text(origin, x1, y1, x2, y2, value, size=16, light=False):
    ox, oy = origin
    box = (
        ox + x1 * TILE,
        oy + y1 * TILE,
        ox + (x2 + 1) * TILE,
        oy + (y2 + 1) * TILE,
    )
    draw.text(
        ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2),
        value,
        anchor="mm",
        fill="#f7f8f3" if light else "#26372f",
        font=font(size, True),
    )


draw_grid(surface, SURFACE_ORIGIN, "地表前村", "住屋、补给、巡守和祭典准备都在地上发生")
draw_grid(underground, UNDERGROUND_ORIGIN, "地下根城", "住屋、储藏、面具工坊、姓名档案与祭典共同构成内村")

tile_text(SURFACE_ORIGIN, 2, 6, 5, 7, "守望")
tile_text(SURFACE_ORIGIN, 8, 4, 12, 5, "住屋")
tile_text(SURFACE_ORIGIN, 7, 9, 11, 10, "住屋")
tile_text(SURFACE_ORIGIN, 14, 6, 19, 8, "集市")
tile_text(SURFACE_ORIGIN, 34, 4, 38, 6, "水窖")
tile_text(SURFACE_ORIGIN, 39, 6, 44, 8, "药圃")
tile_text(SURFACE_ORIGIN, 46, 7, 51, 10, "祭典\n准备", 15)
tile_text(SURFACE_ORIGIN, 20, 6, 22, 8, "树心梯", 14)
tile_text(SURFACE_ORIGIN, 34, 7, 36, 9, "缓坡", 14)
tile_text(SURFACE_ORIGIN, 24, 1, 29, 13, "主榕", 20, True)

tile_text(UNDERGROUND_ORIGIN, 20, 2, 22, 4, "树心梯", 14)
tile_text(UNDERGROUND_ORIGIN, 34, 2, 36, 4, "缓坡", 14)
tile_text(UNDERGROUND_ORIGIN, 6, 4, 10, 6, "住屋")
tile_text(UNDERGROUND_ORIGIN, 5, 8, 9, 10, "住屋")
tile_text(UNDERGROUND_ORIGIN, 12, 3, 16, 5, "储藏")
tile_text(UNDERGROUND_ORIGIN, 12, 8, 17, 10, "住屋")
tile_text(UNDERGROUND_ORIGIN, 34, 5, 39, 7, "面具工坊", 15)
tile_text(UNDERGROUND_ORIGIN, 39, 4, 44, 6, "姓名档案", 15)
tile_text(UNDERGROUND_ORIGIN, 35, 9, 41, 11, "影幕剧场", 15)
tile_text(UNDERGROUND_ORIGIN, 43, 7, 50, 10, "羽冠祭坪", 16)
tile_text(UNDERGROUND_ORIGIN, 45, 11, 49, 12, "祭台", 15)
tile_text(UNDERGROUND_ORIGIN, 24, 1, 29, 13, "地下主根", 19, True)

# Vertical relationship markers align the two everyday connections without crossing the layer title.
for x, color in ((21.5, "#4d817a"), (35.0, "#7c8f63")):
    px = SURFACE_ORIGIN[0] + x * TILE
    y1 = SURFACE_ORIGIN[1] + ROWS * TILE + 8
    y2 = UNDERGROUND_ORIGIN[1] - 12
    draw.line((px, y1, px, y1 + 22), fill=color, width=4)
    draw.line((px, y2 - 18, px, y2), fill=color, width=4)
    draw.polygon([(px - 7, y2 + 8), (px + 7, y2 + 8), (px, y2)], fill=color)

draw.text((92, 1050), "图例", fill="#26372f", font=font(19, True))
legend = [
    ("path", "可走生活路"),
    ("root", "同一主榕 / 主根"),
    ("home", "住屋"),
    ("market", "集市"),
    ("water", "水窖"),
    ("medicine", "药圃"),
    ("mask", "面具工坊"),
    ("archive", "姓名档案"),
    ("theater", "影幕剧场"),
    ("festival", "祭坪"),
    ("stairs", "树心梯"),
    ("ramp", "水窖缓坡"),
]
for i, (kind, label) in enumerate(legend):
    col = i % 6
    row = i // 6
    x = 92 + col * 220
    y = 1082 + row * 28
    draw.rectangle((x, y, x + 18, y + 18), fill=COLORS[kind], outline="#75887c", width=1)
    draw.text((x + 25, y - 2), label, fill="#40564a", font=font(15))

image.save(OUTPUT)
print(OUTPUT)
