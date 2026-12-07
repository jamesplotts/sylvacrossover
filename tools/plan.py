# Draws a plan of the crossover and the yard around it, looking south toward the mills, for the
# Header/catalog diagram: python3 plan.py <out.png> [--bare] (bare: tracks only, for the header)
import sys
from design import *
from PIL import Image, ImageDraw, ImageFont
mod = json.load(open('../Data/Map.json'))['graph']
nodes = dict(N); nodes.update(mod['nodes'])
segs = {k: v for k, v in S.items() if k not in mod['segments']}; segs.update(mod['segments'])
P = 'jamesplotts/sylvacrossover/'
W, H, SS = 1600, 620, 3
C = nodes[P + 'middle']['position']; h = math.radians(196.5); scale = 6.4 * SS
f = (math.sin(h), math.cos(h)); r = (math.cos(h), -math.sin(h))
def tp(p):
    dx, dz = p[0] - C[0], p[2] - C[2]
    return (W * SS / 2 + (dx * f[0] + dz * f[1]) * scale, H * SS / 2 + (dx * r[0] + dz * r[1]) * scale)
im = Image.new('RGB', (W * SS, H * SS), (34, 32, 29)); d = ImageDraw.Draw(im)
near = lambda p: math.dist([p[0], p[2]], [C[0], C[2]]) < 260
def rails(pts, col, ballast):
    pts = [tp(p) for p in pts]
    d.line(pts, fill=ballast, width=int(4.2 * scale), joint='curve')
    for side in (-1, 1):
        off = []
        for i in range(len(pts)):
            j = min(i + 1, len(pts) - 1); k = max(j - 1, 0)
            dx, dy = pts[j][0] - pts[k][0], pts[j][1] - pts[k][1]; l = math.hypot(dx, dy) or 1
            g = 0.72 * scale * side
            off.append((pts[i][0] - dy / l * g, pts[i][1] + dx / l * g))
        d.line(off, fill=col, width=max(2, int(0.22 * scale)), joint='curve')
new = set(mod['segments']) - {'Sn9c', 'Sgru'}
for pass_new in (False, True):
    for sid, s in segs.items():
        a, b = nodes[s['a']], nodes[s['b']]
        if not (near(a['position']) or near(b['position'])) or ((sid in new) != pass_new):
            continue
        cross = sid in (P + 'crossover-1', P + 'crossover-2')
        rails(bez(a, b, 300), (240, 150, 70) if cross else (205, 196, 182), (84, 64, 46) if cross else (66, 62, 57))
bare = '--bare' in sys.argv
if bare:
    im.resize((W, H), Image.LANCZOS).save(sys.argv[1]); sys.exit()
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26 * SS)
small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22 * SS)
for nid, label, dy in [(P + 'switch-lead', 'NEW SWITCH', 1), (P + 'switch-siding', 'NEW SWITCH', 1)]:
    x, y = tp(nodes[nid]['position'])
    d.ellipse([x - 16 * SS, y - 16 * SS, x + 16 * SS, y + 16 * SS], outline=(240, 150, 70), width=4 * SS)
    d.text((x, y + dy * 44 * SS), label, font=font, fill=(240, 150, 70), anchor='ms' if dy < 0 else 'mt')
for nid, label, dy in [('Ncxm', 'paperboard lead splits', 1), ('Np66', 'siding leaves the main', -1)]:
    x, y = tp(nodes[nid]['position'])
    d.ellipse([x - 7 * SS, y - 7 * SS, x + 7 * SS, y + 7 * SS], fill=(205, 196, 182))
    d.text((x, y + dy * 30 * SS), label, font=small, fill=(170, 162, 150), anchor='ms' if dy < 0 else 'mt')
def label_track(sids, text, sx, dy):
    best = None
    for sid in sids:
        s_ = segs[sid]
        for p in bez(nodes[s_['a']], nodes[s_['b']], 400):
            x, y = tp(p)
            if best is None or abs(x - sx * SS) < abs(best[0] - sx * SS):
                best = (x, y)
    d.text((best[0], best[1] + dy * 22 * SS), text, font=small, fill=(205, 196, 182), anchor='ms' if dy < 0 else 'mt')
label_track(['Swap', 'Syzf', 'Sx93'], 'MAIN', 640, -1)
label_track(['Sn9c', P + 'sn9c-south', 'Sgoj'], 'PAPERBOARD LEAD', 470, 1)
label_track([P + 'sgru-south', 'Sgru'], 'SIDING', 1280, -1)
d.line([(60 * SS, (H - 50) * SS), (60 * SS + 50 * scale, (H - 50) * SS)], fill=(205, 196, 182), width=4 * SS)
d.text((60 * SS, (H - 62) * SS), '50 m', font=small, fill=(205, 196, 182), anchor='ls')
d.text(((W - 60) * SS, 60 * SS), 'toward the mills  →', font=small, fill=(170, 162, 150), anchor='rs')
im.resize((W, H), Image.LANCZOS).save(sys.argv[1])
