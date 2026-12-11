# Sylva Yard Crossover

**Download:** [railroadermods.com/mod/sylvacrossover](https://railroadermods.com/mod/sylvacrossover) (virus-scanned releases), or install and keep it updated with the [Switchyard mod manager](https://github.com/jamesplotts/switchyard).

Mod Catalog: https://jamesplotts.github.io/railroader-mods/#mod=sylvacrossover

A small track mod for Railroader 0.6. At the north end of the Sylva yard, the paperboard lead and the main line's siding run side by side, about 6 to 11 m apart. This mod adds a crossover between them, with a switch on each:
- On the paperboard lead, about 130 m before the switch where the lead splits (Ncxm).
- On the siding, about 66 m past the switch where the siding leaves the main (Np66), just before the siding straightens out.

Trains can then move between the siding and the paperboard tracks without going out onto the main.

- The crossover is 217 m long, a gentle S-curve (no tighter than about 1200 m radius). The two tracks are only about 11 m apart where it passes between switches Ncxm and Np66, and it stays at least 5.1 m from Ncxm, 4.9 m from Np66 and 4.4 m from the main.
- Both switches pass the game's frog check, so the game draws them with points, frogs and switch stands. The crossover has a middle point whose height and grade are set so the rails of each switch's two legs meet level, and each frog falls on its switch's own legs, short of the next node.
- The crossover is in the paperboard tracks' group (`sylva-paperboard`), so it opens with them.
- Neither track is moved. Each is split at its new switch, and the halves stay within 9 cm of the original curves. Sn9c and Sgru keep their ids on their longer halves, and both halves of the siding keep its low routing priority.

## Changes

- **0.1.2:** the paperboard-lead switch moves 38 m north. Its frog was past the next track node, so the game couldn't lay the switch out ("Switch tracks do not intersect" in the log) and fell back to drawing it the slow way.
- **0.1.0:** first release.

## Install

Copy this folder (`Info.json`, `Data/`, `Scripts/`) to `Documents\Railroader\Mods\SylvaCrossover\`, then enable it under **Mods** on the main menu. It's a data mod, so it doesn't need "Allow Unsafe DLL Mods".

Before loading an existing save with it for the first time, move any cars off the paperboard lead and the siding near the new switches. Those pieces of track are replaced, so cars sitting on them can't be placed.

If you're updating from an earlier version, do the same: the lead switch has moved.

## How it works

`Scripts/Data.rl` merges `Data/Map.json` into the base map when it loads. The new nodes and segments use `jamesplotts/sylvacrossover/...` ids so they can't clash with other mods. `tools/` has the Python used to build it from the base map:
- `design.py` rebuilds the game's Bézier track curves and searches for switch positions.
- `build.py` writes `Data/Map.json` and solves the middle point's height so both frogs are level.
- `frogcheck.py` checks the switches.

Source: https://github.com/jamesplotts/sylvacrossover
