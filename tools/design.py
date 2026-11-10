# Searches for the crossover from the paperboard lead (Sgoj, before switch Ncxm) to the main
# line's siding (Sgru, after switch Np66), and has the helpers build.py and frogcheck.py use.
import sys, json
from track import *

def heading(v): return math.degrees(math.atan2(v[0], v[2])) % 360
def pitch(v): return -math.degrees(math.atan2(v[1], math.hypot(v[0], v[2])))
def node(p, v): return {'position': [round(x, 3) for x in p], 'rotation': [round(pitch(v), 4), round(heading(v), 4), 0.0]}

def south(sid, n=2000):
    """A segment's points, ordered southward (toward the mills)."""
    P = bez(N[S[sid]['a']], N[S[sid]['b']], n)
    return P if P[0][2] > P[-1][2] else P[::-1]

def at(P, d):
    """Point and direction d metres along a list of points."""
    acc = 0
    for i in range(1, len(P)):
        step = math.dist(P[i-1], P[i])
        if acc + step >= d:
            t = (d - acc) / step
            return [P[i-1][k] + t * (P[i][k] - P[i-1][k]) for k in range(3)], [P[i][k] - P[i-1][k] for k in range(3)]
        acc += step
    return P[-1], [P[-1][k] - P[-2][k] for k in range(3)]

def radius(pts):
    r = 1e9
    for i in range(1, len(pts)-1):
        a, b, c = [(p[0], p[2]) for p in pts[i-1:i+2]]
        A = math.dist(a, b); B = math.dist(b, c); C = math.dist(a, c)
        area = abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))/2
        if area > 1e-9: r = min(r, A*B*C/(4*area))
    return r

def gap(pts, track):
    return [min(math.dist([q[0], q[2]], [r[0], r[2]]) for r in track) for q in pts]

sgoj = south('Sgoj'); sgru = south('Sgru')
lead = [p for sid in ['Sgoj', 'Scvf', 'Swl7'] for p in south(sid, 300)]
main = [p for sid in ['Swap', 'Syzf', 'Sx93'] for p in south(sid, 300)]
siding = [p for sid in ['Sgru', 'Stlm'] for p in south(sid, 300)]

def design(dA, dB):
    """dA: metres down Sgoj from Nll7; dB: metres down Sgru from switch Np66."""
    pA, vA = at(sgoj, dA); pB, vB = at(sgru, dB)
    A = node(pA, vA); B = node(pB, vB)
    return A, B, bez(A, B, 200)

if __name__ == '__main__':
    res = []
    for dA in range(0, 41, 2):
        for dB in range(25, 68, 3):
            A, B, link = design(dA, dB)
            g = gap(link, main)
            res.append((radius(link), dA, dB, round(A['position'][2]), round(B['position'][2]), min(g), length(link)))
    for r, dA, dB, zA, zB, gm, L in sorted(res, reverse=True)[:12]:
        print(f'R {r:.0f}  dA {dA} (z {zA})  dB {dB} (z {zB})  closest to main {gm:.1f} m  len {L:.0f}')

def frog_diff(sw, through, other, nodes, n=600):
    """Height difference (m) where the inner rails of a switch's two legs cross, or None."""
    G = 1.435 / 2
    def curve(a, b):
        p = bez(nodes[a], nodes[b], n)
        return p if math.dist(p[0], nodes[a]['position']) < 0.01 else p[::-1]
    def rails(C):
        L = []; R = []
        for i in range(len(C)):
            j = min(i+1, len(C)-1); k = max(j-1, 0)
            dx, dz = C[j][0]-C[k][0], C[j][2]-C[k][2]; l = math.hypot(dx, dz)
            rx, rz = dz/l, -dx/l
            L.append((C[i][0]-rx*G, C[i][1], C[i][2]-rz*G)); R.append((C[i][0]+rx*G, C[i][1], C[i][2]+rz*G))
        return L, R
    A = curve(sw, through); B = curve(sw, other)
    AL, AR = rails(A); BL, BR = rails(B)
    for X, Y in [(AL, BR), (AR, BL)]:
        for i in range(3, len(X)):
            for j in range(1, len(Y)):
                p0, p1, q0, q1 = X[i-1], X[i], Y[j-1], Y[j]
                d = (p1[0]-p0[0])*(q1[2]-q0[2])-(p1[2]-p0[2])*(q1[0]-q0[0])
                if abs(d) < 1e-12: continue
                t = ((q0[0]-p0[0])*(q1[2]-q0[2])-(q0[2]-p0[2])*(q1[0]-q0[0]))/d
                u = ((q0[0]-p0[0])*(p1[2]-p0[2])-(q0[2]-p0[2])*(p1[0]-p0[0]))/d
                if 0 < t <= 1 and 0 < u <= 1:
                    return (q0[1]+u*(q1[1]-q0[1])) - (p0[1]+t*(p1[1]-p0[1]))
    return None
