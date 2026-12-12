# Hertzon_Projects

RF and electromagnetic simulation projects using Hertzon and the EMerge FEM solver.

| Folder | Contents |
| --- | --- |
| `Projects/` | One subfolder per simulation, with its `.hzn` file and any inputs needed to reproduce it |
| `References/` | Reference notes, links, and shareable supporting material |
| `Utilities/` | Scripts reused across simulations |
| `Hertzon_Source/` | Upstream Hertzon source, pinned to v0.4.19 as a Git submodule |

After cloning, initialize the source checkout with:

```bash
git submodule update --init --recursive
```

The extracted Linux installer is kept locally in `Hertzon-0.4.19-linux/`. The installed application is in `~/.local/share/hertzon`. To launch it in WSL with the software rendering settings used on this machine:

```bash
LIBGL_ALWAYS_SOFTWARE=1 QT_QPA_PLATFORM=xcb ~/.local/bin/hertzon
```
