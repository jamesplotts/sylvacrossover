# Checks each new switch the way the game's SwitchGeometry does: the inner rails of the through
# and diverging legs must cross (the frog) within 2 cm in 3D, or the game draws plain track with
# no switch stand.
from design import *
mod = json.load(open('../Data/Map.json'))['graph']
N.update(mod['nodes'])
P = 'jamesplotts/sylvacrossover/'
G = 1.435 / 2
def curve(sw, other, n=600):
    p = bez(N[sw], N[other], n)
    return p if math.dist(p[0], N[sw]['position']) < 0.01 else p[::-1]
def rails(C):
    L = []; R = []
    for i in range(len(C)):
        j = min(i+1, len(C)-1); k = max(j-1, 0)
        dx, dz = C[j][0]-C[k][0], C[j][2]-C[k][2]; l = math.hypot(dx, dz)
        rx, rz = dz/l, -dx/l
        L.append((C[i][0]-rx*G, C[i][1], C[i][2]-rz*G)); R.append((C[i][0]+rx*G, C[i][1], C[i][2]+rz*G))
    return L, R
def cross(Pp, Q, C):
    for i in range(3, len(Pp)):
        for j in range(1, len(Q)):
            p0, p1, q0, q1 = Pp[i-1], Pp[i], Q[j-1], Q[j]
            d = (p1[0]-p0[0])*(q1[2]-q0[2])-(p1[2]-p0[2])*(q1[0]-q0[0])
            if abs(d) < 1e-12: continue
            t = ((q0[0]-p0[0])*(q1[2]-q0[2])-(q0[2]-p0[2])*(q1[0]-q0[0]))/d
            u = ((q0[0]-p0[0])*(p1[2]-p0[2])-(q0[2]-p0[2])*(p1[0]-p0[0]))/d
            if 0 < t <= 1 and 0 < u <= 1:
                return length(C[:i+1]), p0[1]+t*(p1[1]-p0[1]), q0[1]+u*(q1[1]-q0[1])
for sw, through in [(P+'switch-west', 'Nxsq'), (P+'switch-east', 'N8f9')]:
    other = P+'switch-east' if sw.endswith('west') else P+'switch-west'
    A = curve(sw, through); B = curve(sw, other)
    AL, AR = rails(A); BL, BR = rails(B)
    for name, (X, Y) in {'L x R': (AL, BR), 'R x L': (AR, BL)}.items():
        r = cross(X, Y, A)
        if r: print(sw, name, 'frog %.1f m from the points, height diff %.1f cm' % (r[0], 100*(r[2]-r[1])))
