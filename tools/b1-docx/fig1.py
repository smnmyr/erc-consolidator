"""Generate Figure 1 of B1: the Web as a network of clients and servers, with
islands as regions of that network that raise the Web's contract.

  python3 fig1.py out.svg
Thin grey links carry the Web contract; thick links inside an island carry the
island's raised contract; dashed links cross an island border (admission
inbound, fallback to the Web contract outbound).
Render a PNG fallback with: inkscape out.svg --export-type=png --export-dpi=300
"""
import sys, math
from xml.sax.saxutils import escape

WEB_NFPS = ['scalability', 'simplicity', 'extensibility', 'evolvability', 'visibility', 'low coordination']
ISLANDS = [  # (name, two-line description, added NFPs, traded Web NFPs)
    ('Copyright Island', ('legal citation', 'and reuse'), ['persistence', 'span addressing', 'backlinks', 'attribution', 'credentials', 'purpose binding', 'capability discovery'], []),
    ('Supply Chain Island', ('confidential', 'supply-chain data'), ['persistence', 'attribution', 'credentials', 'confidential links',
                                                        'data sovereignty', 'capability discovery'], []),
    ('Civic Media Island', ('public-interest', 'social media'), ['persistence', 'attribution', 'credentials', 'confidential links', 'data sovereignty', 'purpose binding'], []),
    ('Science Island', ('signed research claims', '(nanopublications)'), ['persistence', 'span addressing', 'attribution'], []),
    ('Industry Island', ('fixed industrial', 'installations'), ['static binding', 'persistence', 'credentials'], []),
]
FONT = 'Arial, Arimo, Helvetica, sans-serif'
INK, SEL, WEB, WEBCHIP, SAND, SHORE = '#2B2B2B', '#1F5F7A', '#EEF4F9', '#5B7F99', '#F4ECDC', '#9C8556'
NODE_OUT, NODE_IN, LINK_OUT, RED = '#9AA9B5', '#1F5F7A', '#AEB9C2', '#B5533C'
W = 1130
IW, GAP = 186, 34
ix0 = (W - (5 * IW + 4 * GAP)) / 2
TOP, IH = 64, 302
MESH0, ROWGAP = 24, 26   # first mesh row below the islands, row spacing
LEGEND_Y = TOP + IH + MESH0 + 3 * ROWGAP + 34
H = LEGEND_Y + 26

o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
     f'<rect x="10" y="10" width="{W - 20}" height="{H - 20}" rx="14" fill="{WEB}" stroke="{WEBCHIP}" stroke-width="2"/>',
     ]
cx = 28
for n in WEB_NFPS:
    w = 14 + 8.2 * len(n)
    o.append(f'<rect x="{cx}" y="24" width="{w}" height="24" rx="12" fill="{WEBCHIP}"/>')
    o.append(f'<text x="{cx + w / 2}" y="41" text-anchor="middle" font-size="14" fill="white">{escape(n)}</text>')
    cx += w + 8
o.append(f'<text x="{cx + 6}" y="41" font-size="14" font-style="italic" fill="{INK}">+ classic Web links, no further guarantees</text>')

links, nodes = [], []      # links drawn first, nodes on top
island_nodes = []
for k, (name, sub, added, traded) in enumerate(ISLANDS):
    x = ix0 + k * (IW + GAP)
    ny = TOP + IH - 40
    pts = [(x + 40, ny + 12), (x + IW / 2, ny - 14), (x + IW - 40, ny + 12)]
    island_nodes.append(pts)
# outside nodes: a dense mesh below the islands and in the gaps between them, with links
# running off both edges, so that the Web reads as much larger than the islands
import random
rng = random.Random(7)
out_mid = []
for k in range(4):
    gx = ix0 + k * (IW + GAP) + IW + GAP / 2
    out_mid += [(gx + rng.uniform(-4, 4), TOP + 40 + j * (IH - 40) / 3 + rng.uniform(-10, 10)) for j in range(4)]
out_low = []
ROWS, COLS = 4, 24
for r in range(ROWS):
    for c in range(COLS):
        out_low.append((30 + (c + 0.5 * (r % 2)) * (W - 60) / (COLS - 0.5) + rng.uniform(-9, 9),
                        TOP + IH + MESH0 + r * ROWGAP + rng.uniform(-6, 6)))
def near(p, pool, n):
    return sorted((q for q in pool if q != p), key=lambda q: (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)[:n]
seen = set()
def add(kind, a, b):
    key = (kind,) + tuple(sorted([a, b]))
    if key not in seen:
        seen.add(key); links.append((kind, a, b))
for p in out_low:
    for q in near(p, out_low, 3): add('out', p, q)
for k in range(4):
    col = out_mid[4 * k:4 * k + 4]
    for a, b in zip(col, col[1:]): add('out', a, b)
    add('out', col[-1], near(col[-1], out_low, 1)[0])
# links that leave the frame: the Web continues beyond the figure
edge = [p for p in out_low if p[0] < 70 or p[0] > W - 70]
for p in edge:
    add('out', p, (12 if p[0] < W / 2 else W - 12, p[1] + rng.uniform(-14, 14)))
# border-crossing links from island nodes to outside nodes
for k, pts in enumerate(island_nodes):
    add('cross', pts[0], near(pts[0], out_low, 1)[0])
    add('cross', pts[2], near(pts[2], out_low, 1)[0])
    if k < 4: add('cross', pts[2], out_mid[4 * k + 3])
    if k > 0: add('cross', pts[0], out_mid[4 * (k - 1) + 3])
style = {'out': f'stroke="{LINK_OUT}" stroke-width="1.3"',
         'cross': f'stroke="{LINK_OUT}" stroke-width="1.6" stroke-dasharray="5 4"'}
for kind, a, b in links:
    if kind == 'out':
        o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" {style[kind]}/>')
# islands on top of the outside links, then their inner links and nodes
for k, (name, sub, added, traded) in enumerate(ISLANDS):
    x = ix0 + k * (IW + GAP)
    o.append(f'<rect x="{x}" y="{TOP}" width="{IW}" height="{IH}" rx="22" fill="{SAND}" stroke="{SHORE}" stroke-width="2"/>')
    o.append(f'<text x="{x + IW / 2}" y="{TOP + 25}" text-anchor="middle" font-size="16" font-weight="bold" fill="{INK}">{escape(name)}</text>')
    for li, line in enumerate(sub):
        o.append(f'<text x="{x + IW / 2}" y="{TOP + 44 + 16 * li}" text-anchor="middle" font-size="14" font-style="italic" fill="{INK}">{escape(line)}</text>')
    y = TOP + 72
    for n in added:
        o.append(f'<rect x="{x + 12}" y="{y}" width="{IW - 24}" height="20" rx="10" fill="{SEL}"/>')
        o.append(f'<text x="{x + IW / 2}" y="{y + 14.5}" text-anchor="middle" font-size="13.5" fill="white">+ {escape(n)}</text>')
        y += 24
    for n in traded:
        o.append(f'<rect x="{x + 12}" y="{y}" width="{IW - 24}" height="20" rx="10" fill="white" stroke="{RED}" stroke-width="1.2" stroke-dasharray="4 2"/>')
        o.append(f'<text x="{x + IW / 2}" y="{y + 14.5}" text-anchor="middle" font-size="13.5" fill="{RED}">− {escape(n)}</text>')
        y += 24
    pts = island_nodes[k]
    for kind, a, b in links:  # border crossings drawn on top of the island
        if kind == 'cross' and a in pts:
            o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{WEBCHIP}" stroke-width="1.8" stroke-dasharray="5 4"/>')
    for a, b in [(0, 1), (1, 2), (0, 2)]:
        o.append(f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}" stroke="{SEL}" stroke-width="4"/>')
    for (px, py) in pts:
        o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="8" fill="{NODE_IN}" stroke="white" stroke-width="2"/>')
for (px, py) in out_mid + out_low:
    o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="{NODE_OUT}" stroke="white" stroke-width="1.5"/>')
# legend
ly = LEGEND_Y
o.append(f'<line x1="40" y1="{ly}" x2="80" y2="{ly}" stroke="{LINK_OUT}" stroke-width="1.6"/>')
o.append(f'<text x="88" y="{ly + 5}" font-size="14" fill="{INK}">Web contract</text>')
o.append(f'<line x1="210" y1="{ly}" x2="250" y2="{ly}" stroke="{SEL}" stroke-width="4"/>')
o.append(f'<text x="258" y="{ly + 5}" font-size="14" fill="{INK}">raised contract inside an island</text>')
o.append(f'<line x1="490" y1="{ly}" x2="530" y2="{ly}" stroke="{WEBCHIP}" stroke-width="1.8" stroke-dasharray="5 4"/>')
o.append(f'<text x="538" y="{ly + 5}" font-size="14" fill="{INK}">border crossing: admission inbound, fallback to the Web contract outbound</text>')
o.append('</svg>')
open(sys.argv[1], 'w').write('\n'.join(o))
