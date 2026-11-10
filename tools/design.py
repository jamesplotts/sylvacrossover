# Searches for the crossover from the paperboard lead (Sn9c, north of switch Ncxm) to the main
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

sn9c = south('Sn9c'); sgoj = south('Sgoj'); sgru = south('Sgru')
# The lead from the north: Sn9c, then Sgoj down to switch Ncxm.
north = sn9c + sgoj[1:]
lead = [p for sid in ['Sn9c', 'Sgoj', 'Scvf', 'Swl7'] for p in south(sid, 300)]
main = [p for sid in ['Swap', 'Syzf', 'Sx93'] for p in south(sid, 300)]
siding = [p for sid in ['Sgru', 'Stlm'] for p in south(sid, 300)]

def design(dA, dB):
    """dA: metres down the lead from Nll7 (negative is north of it, on Sn9c); dB: metres down
    Sgru from switch Np66."""
    pA, vA = at(north, length(sn9c) + dA); pB, vB = at(sgru, dB)
    A = node(pA, vA); B = node(pB, vB)
    return A, B, bez(A, B, 200)

if __name__ == '__main__':
    # The lead and the main are only about 11 m apart at switches Ncxm and Np66, so rank by the
    # tightest of: clearance from each of those switches, and from the main.
    nc = N['Ncxm']['position']; np6 = N['Np66']['position']
    flat = lambda q, p: math.dist([q[0], q[2]], [p[0], p[2]])
    res = []
    for dA in range(-40, 17, 4):
        for dB in range(54, 68, 2):
            A, B, link = design(dA, dB)
            g1 = min(flat(q, nc) for q in link); g5 = min(flat(q, np6) for q in link); gm = min(gap(link, main))
            res.append((min(g1, g5, gm), dA, dB, radius(link), g1, g5, gm))
    for worst, dA, dB, r, g1, g5, gm in sorted(res, reverse=True)[:10]:
        print(f'dA {dA} dB {dB}: R {r:.0f}, clear of Ncxm {g1:.1f} m, Np66 {g5:.1f} m, main {gm:.1f} m')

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
