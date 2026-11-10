# Sylva Yard Crossover

A small track mod for Railroader 0.6. At the north end of the Sylva yard, the paperboard lead (segment Skmy) and the track to switch Nxsq (segment Sd2v) leave the same switch and then spread apart. This mod adds a crossover between them further south, with a switch at each end. The two tracks then form a run-around loop, so an engine can get around its cars without going back out past the first switch.

- The switch on the Nxsq track is 15 m south of where it leaves the lead, well clear of Nxsq itself. The switch on the lead is about 155 m south of the first switch, about 8 m short of the end of the stub beside it (Swc5).
- The crossover is 112 m long, an S-curve no tighter than about 116 m radius. The yard's own curves go down to about 70 m. For about 40 m in the middle it is more than 4 m from both tracks, so a car can stand there without fouling either.
- Both switches pass the game's frog check (the inner rails meet within half a centimetre), so the game draws them with points, frogs and switch stands.
- The new track is in the same group as the rest of the paperboard tracks (`sylva-paperboard`), so it opens with them.
- Neither track is moved. Each is split at its new switch, and the halves stay within 5 cm of the original curves. Sd2v keeps its id on its south half, and Skmy on its north half.

## Install

Copy this folder (`Info.json`, `Data/`, `Scripts/`) to `Documents\Railroader\Mods\SylvaCrossover\`, then enable it under **Mods** on the main menu. It's a data mod, so it doesn't need "Allow Unsafe DLL Mods".

Before loading an existing save with it for the first time, move any cars off the two tracks near the new switches. Those pieces of track are replaced, so cars sitting on them can't be placed.

## How it works

`Scripts/Data.rl` merges `Data/Map.json` into the base map when it loads. The new nodes and segments use `jamesplotts/sylvacrossover/...` ids so they can't clash with other mods. `tools/` has the Python used to build it from the base map:
- `design.py` rebuilds the game's Bézier track curves and searches for switch positions.
- `build.py` writes `Data/Map.json`.
- `frogcheck.py` checks the switches.
