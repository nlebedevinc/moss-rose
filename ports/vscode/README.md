<p align="center">
  <img src="https://raw.githubusercontent.com/nlebedevinc/moss-rose/main/ports/vscode/icon.png" alt="Moss Rose logo" width="96">
</p>

<h1 align="center">Moss Rose</h1>

<p align="center">
  Rosé Pine's syntax colors on a calm black or white canvas.<br>
  Two themes: <b>Moss Rose</b> and <b>Moss Rose Light</b>.
</p>

![Moss Rose in the editor](https://raw.githubusercontent.com/nlebedevinc/moss-rose/main/assets/editor-dark.png)

![Moss Rose Light in the editor](https://raw.githubusercontent.com/nlebedevinc/moss-rose/main/assets/editor-light.png)

## Use it

Open the Command Palette, run **Preferences: Color Theme** and pick **Moss Rose** or
**Moss Rose Light**.

To follow your system's light and dark mode, add this to your settings:

```json
"window.autoDetectColorScheme": true,
"workbench.preferredDarkColorTheme": "Moss Rose",
"workbench.preferredLightColorTheme": "Moss Rose Light"
```

## Also for Ghostty and Neovim

The same palette is available for the Ghostty terminal and Neovim. See
[github.com/nlebedevinc/moss-rose](https://github.com/nlebedevinc/moss-rose).

## Develop locally

From a clone of the repository, link this folder into VS Code's extensions and restart:

```sh
ln -s "$PWD/ports/vscode" ~/.vscode/extensions/nlebedevinc.moss-rose-dev
```

The themes in `themes/` are generated from `palette.toml` by `tools/build.py`; edit those,
not the JSON.

## License

[MIT](https://github.com/nlebedevinc/moss-rose/blob/main/LICENSE)
