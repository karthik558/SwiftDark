<p align="center">
  <img src="./icon.png" width="112" height="112" alt="SwiftDark crescent and code brackets" />
</p>

<h1 align="center">SwiftDark</h1>

<p align="center">
  Five Xcode-inspired palettes, adaptive file icons and rounded product icons for VS Code and Antigravity IDE.
</p>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./previews/light.png">
  <img src="./previews/obsidian.png" alt="SwiftDark in Antigravity IDE with the Explorer and TypeScript editor" width="100%">
</picture>

[Obsidian preview](./previews/obsidian.png) · [Light preview](./previews/light.png)

## Choose a palette

| Theme | Editor | Sidebar | Terminal |
| --- | --- | --- | --- |
| SwiftDark | `#1C1D22` | `#26282F` | `#1F2026` |
| SwiftDark Dusk | `#202236` | `#2B2E46` | `#23253A` |
| SwiftDark Midnight | `#131927` | `#1E263A` | `#161C2C` |
| SwiftDark Obsidian | `#0D1119` | `#171E2A` | `#0F141E` |
| SwiftDark Light | `#FFFFFF` | `#F4F6FA` | `#F9FAFD` |

The palettes use pink keywords, coral strings, teal declarations and violet built-ins. Comments stay italic. TypeScript, JSX, Rust and C++ have additional language-specific rules. Each palette also covers terminal colors, version control, diagnostics and suggestions.

## Set up the editor

Install a VSIX from [Releases](https://github.com/karthik558/SwiftDark/releases) using **Extensions → … → Install from VSIX…**, or build a local package with `./scripts/build-and-install.sh --no-bump --no-install`.

Open the Command Palette with **⌘⇧P** on macOS or **Ctrl+Shift+P** on Windows and Linux. The three choices work independently.

1. **Preferences: Color Theme** → pick a SwiftDark palette.
2. **Preferences: File Icon Theme** → **SwiftDark Icons**. The file and folder artwork switches with the active palette.
3. **Preferences: Product Icon Theme** → **SwiftDark Product Icons**. Common actions use rounded outlines that inherit the current UI colors. Other actions keep the editor’s default symbols.

### Follow system appearance

Merge these optional settings into your user `settings.json` to switch between Obsidian and Light with your OS.

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredDarkColorTheme": "SwiftDark Obsidian",
  "workbench.preferredLightColorTheme": "SwiftDark Light",
  "workbench.iconTheme": "swiftdark-icons",
  "workbench.productIconTheme": "swiftdark-product-icons",
  "editor.roundedSelection": true
}
```

The editor controls the shape of tabs, windows and panels. SwiftDark uses native theme colors and ships no runtime code or CSS patches.

## Antigravity App

Copy the contents of `antigravity-plugin/` to `~/.gemini/config/plugins/swiftdark/`. Select SwiftDark under **Settings → Appearance → Preset** and click **Apply**. This plugin supplies the five palettes. File and product icons belong to the IDE extension.

## Artwork

The extension icon source is [scripts/icon.svg](./scripts/icon.svg). The product font and its manifest are checked in. To edit the glyphs, install `fonttools` and `skia-pathops` in a Python environment and run `python3 scripts/build-product-icons.py`. Packaging uses the existing font.

[MIT](./LICENSE) © [Karthik Lal](https://github.com/karthik558)
