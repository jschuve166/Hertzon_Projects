# Hertzon_Projects

RF and electromagnetic simulation projects using Hertzon and the EMerge FEM solver.

| Folder | Contents |
| --- | --- |
| `Projects/` | Hertzon startup examples and one subfolder per simulation |
| `References/` | Reference notes, links, and shareable supporting material |
| `Utilities/` | Hertzon launcher and scripts reused across simulations |
| `Hertzon_Source/` | Upstream Hertzon source, pinned to v0.4.19 as a Git submodule |

## Saving project files

Save each new simulation as `Projects/<project>/<project>.hzn`. Commit the `.hzn` file, which stores the geometry and simulation setup, along with any separate input files needed to reproduce it. The startup examples in `Projects/Initial_Examples_Startup/` are tracked.

Git ignores the companion `.hznresults/` folders that Hertzon creates and any directory named `results` under `Projects/`. Save manual result exports in a `results/` folder to keep them local. Run `git status --short` from the repository root before staging files to check what Git sees.

For KiCad projects, keep the `.kicad_pro`, `.kicad_pcb`, and `.kicad_sch` files together. Git ignores KiCad's local preferences, lock files, and history, as well as the generated Gerbers and plot report for the patch antenna project.

## Setup and launch

After cloning, initialize the source checkout with:

```bash
git submodule update --init --recursive
```

The extracted Linux installer is kept locally in `Utilities/Hertzon-0.4.19-linux/`. The installed application is in `~/.local/share/hertzon`. To launch it in WSL with the software rendering settings used on this machine:

```bash
./Utilities/launch-hertzon
```
