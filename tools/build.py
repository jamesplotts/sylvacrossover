# Writes Data/Map.json: switch nodes on the paperboard lead (Sn9c) and the siding (Sgru), the
# halves of each, and the crossover between them. The crossover has a middle node whose height
# and grade are solved so each switch's frog is level: the game only draws a switch (points, frog
# and stand) if the inner rails of its two legs meet within 2 cm.
from design import *
from scipy.optimize import least_squares
DA, DB = -66, 66
P = 'jamesplotts/sylvacrossover/'
A, B, link = design(DA, DB)
pM, vM = at(link, length(link) / 2)
M = node(pM, vM)
nodes = dict(N); nodes.update({P + 'switch-lead': A, P + 'switch-siding': B, P + 'middle': M})

def residual(x):
    M['position'][1] = x[0]; M['rotation'][0] = x[1]
    d1 = frog_diff(P + 'switch-lead', 'Nll7', P + 'middle', nodes)
    d2 = frog_diff(P + 'switch-siding', 'Np66', P + 'middle', nodes)
    return [d1 * 10, d2 * 10]
fit = least_squares(residual, [pM[1], M['rotation'][0]], diff_step=1e-3)
M['position'][1] = round(float(fit.x[0]), 3); M['rotation'][0] = round(float(fit.x[1]), 4)

sgru = S['Sgru']
mod = {'graph': {
    'nodes': {P + 'switch-lead': A, P + 'middle': M, P + 'switch-siding': B},
    'segments': {
        # Each track keeps its id on its longer half. The siding keeps its low routing priority.
        'Sn9c': {'a': P + 'switch-lead', 'b': 'Nwxm', 'groupId': 'sylva-paperboard'},
        P + 'sn9c-south': {'a': 'Nll7', 'b': P + 'switch-lead', 'groupId': 'sylva-paperboard'},
        'Sgru': {'a': P + 'switch-siding', 'b': 'Np66', 'groupId': sgru['groupId'], 'priority': sgru['priority']},
        P + 'sgru-south': {'a': 'N7w9', 'b': P + 'switch-siding', 'groupId': sgru['groupId'], 'priority': sgru['priority']},
        P + 'crossover-1': {'a': P + 'switch-lead', 'b': P + 'middle', 'groupId': 'sylva-paperboard'},
        P + 'crossover-2': {'a': P + 'middle', 'b': P + 'switch-siding', 'groupId': 'sylva-paperboard'},
    }}}
json.dump(mod, open('../Data/Map.json', 'w'), indent=2)
nodes.update(mod['graph']['nodes'])
for old, halves in [(('Nll7', 'Nwxm'), [('Nll7', P+'switch-lead'), (P+'switch-lead', 'Nwxm')]),
                    (('N7w9', 'Np66'), [('N7w9', P+'switch-siding'), (P+'switch-siding', 'Np66')])]:
    o = bez(N[old[0]], N[old[1]], 3000)
    pts = [p for a, b in halves for p in bez(nodes[a], nodes[b], 100)]
    print(old, 'max shift %.3f m' % max(min(math.dist(p, q) for q in o) for p in pts))
cross = bez(nodes[P+'switch-lead'], M, 150) + bez(M, nodes[P+'switch-siding'], 150)[1:]
print('crossover: R %.0f m, length %.1f m, middle %s' % (radius(cross), length(cross), M))
flat = lambda q, p: math.dist([q[0], q[2]], [p[0], p[2]])
print('clear of main %.1f m, of Ncxm %.1f m, of Np66 %.1f m' % (min(gap(cross, main)), min(flat(q, N['Ncxm']['position']) for q in cross), min(flat(q, N['Np66']['position']) for q in cross)))
for sw, through in [(P+'switch-lead', 'Nll7'), (P+'switch-siding', 'Np66')]:
    print(sw, 'frog height diff %.1f cm' % (100 * frog_diff(sw, through, P+'middle', nodes)))
