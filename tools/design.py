# Searches for the crossover from Sd2v (the track that leaves the paperboard lead at N8f9 and
# heads for switch Nxsq) back to Skmy (the lead itself), and writes the new nodes.
import sys, json
from track import *

def heading(v): return math.degrees(math.atan2(v[0], v[2])) % 360
def pitch(v): return -math.degrees(math.atan2(v[1], math.hypot(v[0], v[2])))

def at(sid, d, n=2000):
    """Point and southbound direction at d metres along a segment from its a end."""
    P = bez(N[S[sid]['a']], N[S[sid]['b']], n)
    acc = 0
    for i in range(1, len(P)):
        step = math.dist(P[i-1], P[i])
        if acc + step >= d:
            t = (d - acc) / step
            p = [P[i-1][k] + t * (P[i][k] - P[i-1][k]) for k in range(3)]
            v = [P[i][k] - P[i-1][k] for k in range(3)]
            return p, v
        acc += step
    return P[-1], [P[-1][k] - P[-2][k] for k in range(3)]

def node(p, v): return {'position': [round(x, 3) for x in p], 'rotation': [round(pitch(v), 4), round(heading(v), 4), 0.0]}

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

skmy = bez(N['N8f9'], N['Nntj'], 400)
sd2v = bez(N['Njaw'], N['Nxsq'], 400)
swc5 = seg('Swc5')
LSd2v = length(sd2v); LSkmy = length(skmy)

def design(dA, dB):
    pA, vA = at('Sd2v', dA); pB, vB = at('Skmy', dB)
    A = node(pA, vA); B = node(pB, vB)
    link = bez(A, B, 200)
    return A, B, link

if __name__ == '__main__':
    best = []
    for dA in range(15, int(LSd2v) - 30, 5):
        for dB in range(60, 180, 5):
            A, B, link = design(dA, dB)
            r = radius(link)
            # The link must stay between the tracks: over its middle half it mustn't come
            # within 4 m of either (track centres), and it must keep clear of the end of Swc5.
            mid = link[len(link)//4: 3*len(link)//4]
            g1 = min(gap(mid, skmy)); g2 = min(gap(mid, sd2v)); g3 = min(gap(link, swc5))
            best.append((r, dA, dB, round(g1, 1), round(g2, 1), round(g3, 1), round(length(link), 1)))
    best.sort(reverse=True)
    for b in best[:15]: print('R %.0f  dA %d  dB %d  gaps Skmy %s Sd2v %s Swc5 %s  len %s' % b)
