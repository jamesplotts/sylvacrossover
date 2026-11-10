# Writes Data/Map.json: switch nodes on Sd2v and Skmy, the halves of each, and the crossover.
from design import *
DA, DB = 15, 155
P = 'jamesplotts/sylvacrossover/'
A, B, link = design(DA, DB)
mod = {'graph': {
    'nodes': {P + 'switch-west': A, P + 'switch-east': B},
    'segments': {
        # Sd2v keeps its id on the longer, south half; Skmy on its north half.
        P + 'sd2v-north': {'a': 'Njaw', 'b': P + 'switch-west', 'groupId': 'sylva-paperboard'},
        'Sd2v': {'a': P + 'switch-west', 'b': 'Nxsq', 'groupId': 'sylva-paperboard'},
        'Skmy': {'a': 'N8f9', 'b': P + 'switch-east', 'groupId': 'sylva-paperboard'},
        P + 'skmy-south': {'a': P + 'switch-east', 'b': 'Nntj', 'groupId': 'sylva-paperboard'},
        P + 'crossover': {'a': P + 'switch-west', 'b': P + 'switch-east', 'groupId': 'sylva-paperboard'},
    }}}
json.dump(mod, open('../Data/Map.json', 'w'), indent=2)
# How far the split halves stray from the original track.
for N2, old, halves in [('Sd2v', sd2v, [('Njaw', P+'switch-west'), (P+'switch-west', 'Nxsq')]),
                        ('Skmy', skmy, [('N8f9', P+'switch-east'), (P+'switch-east', 'Nntj')])]:
    nn = dict(N); nn.update(mod['graph']['nodes'])
    pts = [p for a, b in halves for p in bez(nn[a], nn[b], 200)]
    print(N2, 'max shift %.3f m' % max(min(math.dist(p, q) for q in old) for p in pts))
print('A', A); print('B', B); print('R %.0f m, length %.1f m' % (radius(link), length(link)))
