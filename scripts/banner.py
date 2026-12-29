"""Draws assets/banner.svg: a breadth-first search finding its way past a name.

The letters are walls. Everything else is a real BFS on a real grid, so if you
change LINES the search is solved again. Run:  python scripts/banner.py
"""
from collections import deque
from pathlib import Path

LINES = ["DEVASHISH", "PATHRABE"]
COLS, ROWS, CELL, GAP = 61, 25, 14, 2
LEFT, TOPS = 5, [4, 14]            # where each line of letters starts
START, GOAL = (2, 1), (58, 23)
CROSS = [5, 5]                     # the path slips through after this letter, per line

GROUND, EMPTY, WALL = "#0F429A", "#17509F", "#FFFFFF"
SEEN = ["#3B86EC", "#1F62C4"]      # nearest the start, farthest from it
FLASH, PATH, PIN = "#BFE0FF", "#FF8375", "#FFD166"
LOOP, FLOOD, WALK = 16, 5.0, 2.6   # seconds

FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "B": "11110 10001 10001 11110 10001 10001 11110",
    "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "111 010 010 010 010 010 111",
    "P": "11110 10001 10001 11110 10000 10000 10000",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "V": "10001 10001 10001 10001 10001 01010 00100",
}

walls, gaps = set(), []
for line, top, cross in zip(LINES, TOPS, CROSS):
    x = LEFT
    for i, ch in enumerate(line, 1):
        rows = FONT[ch].split()
        walls |= {(x + c, top + r) for r, row in enumerate(rows)
                  for c, bit in enumerate(row) if bit == "1"}
        x += len(rows[0]) + 1
        if i == cross:
            gaps.append(x - 1)     # the empty column after this letter

# --- breadth-first search ---
dist, queue = {START: 0}, deque([START])
while queue:
    x, y = queue.popleft()
    for n in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)):
        if 0 <= n[0] < COLS and 0 <= n[1] < ROWS and n not in walls and n not in dist:
            dist[n] = dist[(x, y)] + 1
            queue.append(n)

# --- of the many equally short paths, take the one through the chosen gaps ---
stops = [START, (gaps[0], START[1]), (gaps[0], 12), (gaps[1], 12), (gaps[1], GOAL[1]), GOAL]
path = [START]
for sx, sy in stops[1:]:
    while path[-1] != (sx, sy):
        x, y = path[-1]
        path.append((x + (sx > x) - (sx < x), y + (sy > y) - (sy < y)))
assert all(p in dist for p in path), "path runs into a letter"
assert len(path) - 1 == dist[GOAL], "path is not a shortest path"


def cells(points):
    s = CELL - GAP
    return "".join(f"M{x*CELL+GAP//2} {y*CELL+GAP//2}h{s}v{s}h-{s}z" for x, y in points)


def mix(a, b, t):
    pa, pb = ([int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b))
    return "#" + "".join(f"{round(p + (q - p) * t):02X}" for p, q in zip(pa, pb))


far = max(dist.values())
rings = {}
for p, d in dist.items():
    rings.setdefault(d, []).append(p)
everything = [(x, y) for y in range(ROWS) for x in range(COLS) if (x, y) not in walls]
W, H = COLS * CELL, ROWS * CELL
name = " ".join(LINES).title()

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{name}">',
       f"<title>{name}</title><style>",
       f"@keyframes s{{0%{{fill:{EMPTY}}}.6%{{fill:{FLASH}}}5%,82%{{fill:var(--c)}}86%,to{{fill:{EMPTY}}}}}",
       "@keyframes p{0%{opacity:0}.5%,46%{opacity:1}49%,to{opacity:0}}",
       f"@media(prefers-reduced-motion:no-preference){{.s{{animation:s {LOOP}s linear infinite backwards}}.p{{animation:p {LOOP}s linear infinite backwards}}}}",
       "</style>",
       f'<rect width="{W}" height="{H}" rx="10" fill="{GROUND}"/>',
       f'<path fill="{EMPTY}" d="{cells(everything)}"/>']
for d, pts in sorted(rings.items()):
    c = mix(*SEEN, d / far)
    out.append(f'<path class="s" style="--c:{c};animation-delay:{d/far*FLOOD:.2f}s" fill="{c}" d="{cells(pts)}"/>')
for i, p in enumerate(path):
    out.append(f'<path class="p" style="animation-delay:{FLOOD+.3+i/len(path)*WALK:.2f}s" fill="{PATH}" d="{cells([p])}"/>')
out.append(f'<path fill="{WALL}" d="{cells(sorted(walls))}"/>')
for x, y in (START, GOAL):
    cx, cy = x * CELL + CELL / 2, y * CELL + CELL / 2
    out.append(f'<rect x="{cx-10}" y="{cy-10}" width="20" height="20" fill="{GROUND}"/>'
               f'<rect x="{cx-7}" y="{cy-7}" width="14" height="14" fill="{PIN}"/>')
out.append("</svg>")
Path(__file__).resolve().parent.parent.joinpath("assets/banner.svg").write_text("".join(out))
print(f"{COLS}x{ROWS} grid, {len(dist)} cells explored, shortest path {dist[GOAL]} steps")
