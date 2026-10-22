from collections import deque
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


OUTPUT = Path(__file__).with_suffix('.png')
TILE = 25
COLS = 50
ROWS = 30
ORIGIN = (75, 320)

COLORS = {
    'wall': '#34473f',
    'floor': '#e8eee8',
    'hidden_path': '#c7b6ce',
    'root': '#8a6a4a',
    'home': '#b5a18a',
    'entrance': '#317c73',
    'water': '#90c5d1',
    'market': '#dc9b77',
    'mask': '#b29bc1',
    'medicine': '#a9bd84',
    'theater': '#9d8a9e',
    'festival': '#ead28e',
    'altar': '#d6a185',
}


def font(size, bold=False):
    candidates = [
        Path('C:/Windows/Fonts/msyhbd.ttc' if bold else 'C:/Windows/Fonts/msyh.ttc'),
        Path('C:/Windows/Fonts/simhei.ttf'),
    ]
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


grid = [['wall' for _ in range(COLS)] for _ in range(ROWS)]


def paint(x1, y1, x2, y2, kind):
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            grid[y][x] = kind


# The inhabited cave opens into several short lanes; the ritual cave sits behind a root screen.
floor_rows = {
    4: [(8, 16)],
    5: [(6, 18)],
    6: [(5, 19)],
    7: [(5, 20)],
    8: [(6, 29)],
    9: [(7, 32)],
    10: [(5, 34)],
    11: [(4, 35)],
    12: [(3, 19), (21, 35)],
    13: [(3, 19), (21, 35)],
    14: [(3, 35)],
    15: [(4, 35)],
    16: [(4, 35)],
    17: [(5, 35)],
    18: [(7, 21), (24, 38)],
    19: [(9, 19), (33, 39)],
    20: [(11, 17), (35, 44)],
    21: [(37, 46)],
    22: [(39, 48)],
    23: [(39, 48)],
    24: [(40, 48)],
    25: [(40, 48)],
    26: [(41, 48)],
    27: [(42, 48)],
    28: [(44, 47)],
}
for y, spans in floor_rows.items():
    for x1, x2 in spans:
        paint(x1, y, x2, y, 'floor')


# Root curtains separate everyday corners and hide the southeast turn.
paint(17, 5, 18, 7, 'root')
paint(19, 11, 20, 14, 'root')
paint(18, 18, 19, 19, 'root')
paint(33, 12, 35, 15, 'root')
paint(34, 16, 35, 18, 'root')
paint(36, 18, 37, 19, 'root')

hidden_path = [
    (32, 17), (33, 17), (33, 18), (33, 19), (34, 19),
    (35, 19), (35, 20), (36, 20), (37, 20), (37, 21),
    (38, 21), (39, 21), (40, 22), (41, 22),
]
for x, y in hidden_path:
    assert grid[y][x] == 'floor', (x, y)
    grid[y][x] = 'hidden_path'

paint(9, 5, 9, 5, 'entrance')
paint(8, 8, 11, 9, 'water')
paint(9, 14, 14, 16, 'market')
paint(13, 6, 14, 7, 'home')
paint(6, 16, 7, 17, 'home')
paint(7, 12, 8, 13, 'home')
paint(16, 16, 17, 17, 'home')
paint(24, 9, 28, 10, 'medicine')
paint(26, 15, 30, 16, 'mask')
paint(30, 10, 31, 11, 'home')
paint(22, 16, 23, 17, 'home')
paint(30, 13, 31, 14, 'home')
paint(40, 22, 43, 23, 'theater')
paint(44, 23, 47, 25, 'festival')
paint(44, 27, 47, 28, 'altar')

reachable = {(9, 5)}
queue = deque(reachable)
while queue:
    x, y = queue.popleft()
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if 0 <= nx < COLS and 0 <= ny < ROWS and (nx, ny) not in reachable:
            if grid[ny][nx] not in ('wall', 'root'):
                reachable.add((nx, ny))
                queue.append((nx, ny))
assert all(point in reachable for point in ((9, 8), (11, 15), (26, 9), (28, 15), (41, 22), (45, 24), (45, 27)))
unreachable = [(x, y) for y, row in enumerate(grid) for x, kind in enumerate(row)
               if kind not in ('wall', 'root') and (x, y) not in reachable]
assert not unreachable, unreachable


image = Image.new('RGB', (1400, 1150), '#f6f8f5')
draw = ImageDraw.Draw(image)

draw.text((75, 35), '羽隐村 · 榕根生活区与隐祭路', fill='#26372e', font=font(35, True))
draw.text((75, 85), '地表榕树入口 / 地下生活巷院 / 根幕后祭典区', fill='#5a6b60', font=font(18))

# A small separate surface grid makes the tree-to-cave descent explicit.
sx, sy = 75, 132
surface = [
    '....rrrr....',
    '..rggggggr..',
    '.rggggggggr.',
    '.rgggttgggr.',
    '..rggtEgggr.',
    '....rrrr....',
]
surface_colors = {'.': '#dcead8', 'r': '#90745a', 'g': '#7ba776', 't': '#6a503c', 'E': '#263f38'}
for y, row in enumerate(surface):
    for x, code in enumerate(row):
        box = (sx + x * TILE, sy + y * TILE, sx + (x + 1) * TILE, sy + (y + 1) * TILE)
        draw.rectangle(box, fill=surface_colors[code], outline='#f4f7f1', width=1)
draw.text((75, 289), '地表：榕树气根围住树洞', fill='#355148', font=font(18, True))
draw.text((405, 132), '布局目标', fill='#26372e', font=font(21, True))
draw.text((405, 171), '生活区：水窖、集市、工坊和住处由短巷相连', fill='#37544b', font=font(20))
draw.text((405, 210), '祭典区：从工坊侧后的榕根缝隙转入，才看见剧场与祭台', fill='#64766b', font=font(18))
draw.text((405, 248), '回村补给在前段完成；追查村史才深入根后。', fill='#a46d41', font=font(18, True))

for y, row in enumerate(grid):
    for x, kind in enumerate(row):
        x1 = ORIGIN[0] + x * TILE
        y1 = ORIGIN[1] + y * TILE
        draw.rectangle((x1, y1, x1 + TILE, y1 + TILE), fill=COLORS[kind], outline='#c2cec4' if kind != 'wall' else '#455a4f', width=1)


def tile_text(x1, y1, x2, y2, value, size=18):
    box = (ORIGIN[0] + x1 * TILE, ORIGIN[1] + y1 * TILE,
           ORIGIN[0] + (x2 + 1) * TILE, ORIGIN[1] + (y2 + 1) * TILE)
    draw.text(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), value,
              anchor='mm', fill='#26372e', font=font(size, True))


tile_text(8, 8, 11, 9, '水窖')
tile_text(9, 14, 14, 16, '集市')
tile_text(24, 9, 28, 10, '药房')
tile_text(26, 15, 30, 16, '面具匠')
tile_text(40, 22, 43, 23, '影幕剧场', 16)
tile_text(44, 23, 47, 25, '羽冠祭坪', 16)
tile_text(44, 27, 47, 28, '祭台')
for x1, y1, x2, y2 in [(13, 6, 14, 7), (6, 16, 7, 17), (7, 12, 8, 13),
                       (16, 16, 17, 17), (30, 10, 31, 11), (22, 16, 23, 17),
                       (30, 13, 31, 14)]:
    tile_text(x1, y1, x2, y2, '住', 17)

draw.text((ORIGIN[0] + 5 * TILE, ORIGIN[1] + 2 * TILE), '榕根生活区', fill='#f7f9f3', font=font(22, True))
draw.text((ORIGIN[0] + 23 * TILE, ORIGIN[1] + 6 * TILE), '面具与药房', fill='#f7f9f3', font=font(22, True))
draw.text((ORIGIN[0] + 23 * TILE, ORIGIN[1] + 21 * TILE), '根幕偏路 →', fill='#f7f9f3', font=font(19, True))
draw.text((ORIGIN[0] + 39 * TILE, ORIGIN[1] + 18 * TILE), '祭典区', fill='#f7f9f3', font=font(22, True))
draw.text((ORIGIN[0] + 7 * TILE, ORIGIN[1] + 3 * TILE), '↓ 树洞入口', fill='#f7f9f3', font=font(17, True))

legend = [
    ('wall', '洞壁'), ('floor', '可走'), ('hidden_path', '根后小路'), ('root', '榕根'),
    ('home', '民居'), ('water', '水窖'), ('market', '集市'), ('mask', '面具'),
    ('medicine', '药房'), ('theater', '剧场'), ('festival', '祭坪'), ('altar', '祭台'),
]
for i, (kind, label) in enumerate(legend):
    col = i % 6
    row = i // 6
    x = 75 + col * 210
    y = 1085 + row * 30
    draw.rectangle((x, y, x + 19, y + 19), fill=COLORS[kind], outline='#789082', width=1)
    draw.text((x + 27, y - 2), label, fill='#40554a', font=font(17))

image.save(OUTPUT)
print(OUTPUT)
