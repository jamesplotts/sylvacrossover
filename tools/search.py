from design import *
def foul(link, track, fromEnd):
    pts = link if fromEnd == 'A' else link[::-1]
    g = gap(pts, track); d = 0
    for i in range(1, len(pts)):
        if g[i] >= 4.0: return d
        d += math.dist(pts[i-1], pts[i])
    return d
for sid in ['Swc5','Stky0j6z2','S8fo','Sd2v','S39w','Sn4u','Seqo','Suwu','Szya','Sgq6']:
    print(sid, 'R', round(radius(bez(N[S[sid]['a']], N[S[sid]['b']], 200))))
res = []
for dA in range(5, int(LSd2v) - 25, 5):
    for dB in range(60, 200, 5):
        A, B, link = design(dA, dB)
        r = radius(link); fA = foul(link, sd2v, 'A'); fB = foul(link, skmy, 'B'); g3 = min(gap(link, swc5))
        res.append((r, dA, dB, fA, fB, g3, length(link)))
for r, dA, dB, fA, fB, g3, L in sorted([x for x in res if x[4] < 45 and x[5] > 4.5], reverse=True)[:15]:
    print(f'R {r:.0f} dA {dA} dB {dB} foul A {fA:.0f} m B {fB:.0f} m  Swc5 {g3:.1f}  len {L:.0f}')
