<p align="center">
  <img src="https://raw.githubusercontent.com/nlebedevinc/moss-rose/main/ports/vscode/icon.png" alt="Moss Rose logo" width="96">
</p>

<h1 align="center">moss-rose.nvim</h1>

<p align="center">
  Muted rose and moss hues on quiet canvases.<br>
  A dark and light colorscheme for Neovim 0.9+.
</p>

![Moss Rose](https://raw.githubusercontent.com/nlebedevinc/moss-rose/main/assets/editor-dark.png)

## Install

With [lazy.nvim](https://github.com/folke/lazy.nvim):

```lua
{
  "nlebedevinc/moss-rose.nvim",
  lazy = false,
  priority = 1000,
  config = function()
    vim.cmd.colorscheme("moss-rose")
  end,
}
```

With any other plugin manager, install `nlebedevinc/moss-rose.nvim` and run
`:colorscheme moss-rose`.

## Variants

- `:colorscheme moss-rose` follows `'background'`: dark on dark, light on light.
- `:colorscheme moss-rose-light` always uses the light variant.

## Options

Call `setup` before loading the colorscheme. These are the defaults:

```lua
require("moss-rose").setup({
  variant = "auto",        -- follows 'background'; or "dark" / "light"
  transparent = false,     -- true: let the terminal background show through
  italic_comments = true,
  overrides = {},          -- e.g. { Comment = { fg = "#888888" } }
})
vim.cmd.colorscheme("moss-rose")
```

## What it covers

Tree-sitter and LSP semantic highlights, diagnostics, diffs, and the terminal's 16 colors.
Plugins: blink.cmp, nvim-cmp, telescope, fzf-lua, gitsigns, which-key, snacks, noice,
mason, lazy, indent-blankline, mini, nvim-tree and neo-tree.

A lualine theme is included:

```lua
require("lualine").setup({ options = { theme = "moss-rose" } })
```

## Other apps

Moss Rose is also available for Ghostty and VS Code. Everything is built from one palette
in [nlebedevinc/moss-rose](https://github.com/nlebedevinc/moss-rose), and this repository
is kept in sync from there, so please open issues and pull requests in that repository.

## License

MIT
