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
    'route': '#e9d8a6',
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


# Three offset chambers are connected by narrow root passages, not a shared hall.
floor_rows = {
    4: [(7, 13)],
    5: [(5, 16)],
    6: [(4, 17)],
    7: [(3, 17)],
    8: [(3, 18)],
    9: [(4, 18)],
    10: [(4, 27)],
    11: [(6, 30)],
    12: [(8, 32)],
    13: [(17, 33)],
    14: [(18, 34)],
    15: [(18, 34)],
    16: [(19, 35)],
    17: [(20, 35)],
    18: [(21, 41)],
    19: [(23, 44)],
    20: [(31, 46)],
    21: [(31, 48)],
    22: [(32, 48)],
    23: [(32, 48)],
    24: [(33, 48)],
    25: [(34, 48)],
    26: [(35, 48)],
    27: [(36, 48)],
    28: [(38, 47)],
}
for y, spans in floor_rows.items():
    for x1, x2 in spans:
        paint(x1, y, x2, y, 'floor')


def route_between(a, b):
    x, y = a
    bx, by = b
    while x != bx:
        if grid[y][x] == 'floor':
            grid[y][x] = 'route'
        x += 1 if bx > x else -1
    while y != by:
        if grid[y][x] == 'floor':
            grid[y][x] = 'route'
        y += 1 if by > y else -1
    if grid[y][x] == 'floor':
        grid[y][x] = 'route'


waypoints = [
    (8, 5), (9, 8), (15, 10), (19, 12), (21, 15),
    (27, 16), (32, 18), (35, 21), (40, 23), (44, 25), (45, 27),
]
for start, end in zip(waypoints, waypoints[1:]):
    route_between(start, end)

# The banyan's hanging roots become partial screens with offset openings.
paint(15, 6, 16, 8, 'root')
paint(24, 11, 25, 13, 'root')
paint(25, 18, 26, 19, 'root')
paint(40, 20, 41, 22, 'root')
paint(47, 26, 47, 27, 'root')

paint(8, 5, 8, 5, 'entrance')
paint(6, 8, 8, 9, 'water')
paint(11, 8, 14, 9, 'market')
paint(11, 5, 12, 6, 'home')
paint(4, 10, 5, 11, 'home')
paint(20, 13, 23, 14, 'mask')
paint(28, 13, 31, 14, 'medicine')
paint(20, 16, 21, 17, 'home')
paint(28, 11, 29, 12, 'home')
paint(34, 22, 38, 23, 'theater')
paint(42, 22, 46, 25, 'festival')
paint(43, 27, 46, 28, 'altar')
paint(37, 26, 38, 27, 'home')

reachable = {(8, 5)}
queue = deque(reachable)
while queue:
    x, y = queue.popleft()
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if 0 <= nx < COLS and 0 <= ny < ROWS and (nx, ny) not in reachable:
            if grid[ny][nx] not in ('wall', 'root'):
                reachable.add((nx, ny))
                queue.append((nx, ny))
assert all(point in reachable for point in ((7, 8), (12, 8), (21, 13), (29, 13), (36, 22), (44, 23), (44, 27)))


image = Image.new('RGB', (1400, 1150), '#f6f8f5')
draw = ImageDraw.Draw(image)

draw.text((75, 35), '羽隐村 · 榕根幕巷', fill='#26372e', font=font(35, True))
draw.text((75, 85), '地表榕树入口 / 地下错位洞室 / 俯视格子布局', fill='#5a6b60', font=font(18))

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
draw.text((405, 132), '地下空间顺序', fill='#26372e', font=font(21, True))
draw.text((405, 171), '01 村口根厅    02 根幕工坊    03 祭典洞室', fill='#37544b', font=font(21))
draw.text((405, 210), '常用服务集中在前两段；深入祭典区时才走到深根处。', fill='#64766b', font=font(17))
draw.text((405, 248), '浅根  →  生活  →  深根', fill='#a46d41', font=font(19, True))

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


tile_text(6, 8, 8, 9, '水窖')
tile_text(11, 8, 14, 9, '集市')
tile_text(20, 13, 23, 14, '面具匠')
tile_text(28, 13, 31, 14, '药房')
tile_text(34, 22, 38, 23, '影幕剧场')
tile_text(42, 22, 46, 25, '羽冠祭坪')
tile_text(43, 27, 46, 28, '祭台')
for x1, y1, x2, y2 in [(11, 5, 12, 6), (4, 10, 5, 11), (20, 16, 21, 17), (28, 11, 29, 12), (37, 26, 38, 27)]:
    tile_text(x1, y1, x2, y2, '住', 17)

draw.text((ORIGIN[0] + 5 * TILE, ORIGIN[1] + 2 * TILE), '01 村口根厅', fill='#f7f9f3', font=font(22, True))
draw.text((ORIGIN[0] + 19 * TILE, ORIGIN[1] + 8 * TILE), '02 根幕工坊', fill='#f7f9f3', font=font(22, True))
draw.text((ORIGIN[0] + 37 * TILE, ORIGIN[1] + 16 * TILE), '03 祭典洞室', fill='#f7f9f3', font=font(22, True))
draw.text((ORIGIN[0] + 7 * TILE, ORIGIN[1] + 3 * TILE), '↓ 树洞入口', fill='#f7f9f3', font=font(17, True))

legend = [
    ('wall', '洞壁'), ('floor', '可走'), ('route', '主路'), ('root', '榕根'),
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
