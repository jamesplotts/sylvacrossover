# Sylva Yard Crossover

A small track mod for Railroader 0.6. At the north end of the Sylva yard, the paperboard lead and the main line's siding run side by side, about 6 to 11 m apart. This mod adds a crossover between them, with a switch on each:
- On the paperboard lead, about 46 m before the switch where the lead splits (Ncxm).
- On the siding, about 62 m past the switch where the siding leaves the main (Np66).

Trains can then move between the siding and the paperboard tracks without going out onto the main.

- The crossover is 131 m long, an S-curve no tighter than about 425 m radius. Where it passes the main/siding switch it stays at least 4.2 m from the main.
- Both switches pass the game's frog check, so the game draws them with points, frogs and switch stands. The crossover has a middle point whose height and grade are set so the rails of each switch's two legs meet level.
- The crossover is in the paperboard tracks' group (`sylva-paperboard`), so it opens with them.
- Neither track is moved. Each is split at its new switch, and the halves stay within 15 cm of the original curves (1 cm on the lead). Sgoj and Sgru keep their ids on their longer halves, and both halves of the siding keep its low routing priority.

## Install

Copy this folder (`Info.json`, `Data/`, `Scripts/`) to `Documents\Railroader\Mods\SylvaCrossover\`, then enable it under **Mods** on the main menu. It's a data mod, so it doesn't need "Allow Unsafe DLL Mods".

Before loading an existing save with it for the first time, move any cars off the paperboard lead and the siding near the new switches. Those pieces of track are replaced, so cars sitting on them can't be placed.

## How it works

`Scripts/Data.rl` merges `Data/Map.json` into the base map when it loads. The new nodes and segments use `jamesplotts/sylvacrossover/...` ids so they can't clash with other mods. `tools/` has the Python used to build it from the base map:
- `design.py` rebuilds the game's Bézier track curves and searches for switch positions.
- `build.py` writes `Data/Map.json` and solves the middle point's height so both frogs are level.
- `frogcheck.py` checks the switches.
