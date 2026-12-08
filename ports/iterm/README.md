# Moss Rose for iTerm2

Download and import both presets, no clone needed:

```sh
cd "$(mktemp -d)" && curl -fsSLO https://github.com/nlebedevinc/moss-rose/releases/latest/download/moss-rose-iterm2.zip && unzip -q moss-rose-iterm2.zip && open *.itermcolors
```

Or download `moss-rose-iterm2.zip` from the
[latest release](https://github.com/nlebedevinc/moss-rose/releases/latest) and double-click
each `.itermcolors` file. From a clone of this repository:

```sh
open ports/iterm/*.itermcolors
```

Then pick a preset under **Settings > Profiles > Colors > Color Presets…**.

To follow the system appearance, tick **Use different colors for light mode and dark
mode** on the same tab. Choose **Moss Rose** with the *Dark Mode* side selected and
**Moss Rose Light** with the *Light Mode* side selected.

The `.itermcolors` files are generated from `palette.toml`; edit that, not these.
