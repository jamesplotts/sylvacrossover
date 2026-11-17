# Checks each new switch the way the game's SwitchGeometry does: the inner rails of the through
# and diverging legs must cross (the frog) within 2 cm in 3D, or the game draws plain track with
# no switch stand.
from design import *
mod = json.load(open('../Data/Map.json'))['graph']
N.update(mod['nodes'])
P = 'jamesplotts/sylvacrossover/'
for sw, through in [(P + 'switch-lead', 'Nll7'), (P + 'switch-siding', 'Np66')]:
    print(sw, 'frog height difference %.1f cm' % (100 * frog_diff(sw, through, P + 'middle', N)))
