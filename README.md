<p align="center">
  <img src="./icon.png" width="112" height="112" alt="SwiftDark crescent and code brackets" />
</p>

<h1 align="center">SwiftDark</h1>

<p align="center">
  Five Xcode-inspired palettes, adaptive file icons and outline and filled product icons for VS Code and Antigravity IDE.
</p>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./previews/light.png">
  <img src="./previews/obsidian.png" alt="SwiftDark in Antigravity IDE with the Explorer and TypeScript editor" width="100%">
</picture>

[Obsidian preview](./previews/obsidian.png) · [Light preview](./previews/light.png)

## Choose a palette

| Theme | Editor | Sidebar | Terminal |
| --- | --- | --- | --- |
| SwiftDark | `#1F1F24` | `#29292F` | `#1B1B20` |
| SwiftDark Dusk | `#26222B` | `#312C38` | `#231F28` |
| SwiftDark Midnight | `#14161C` | `#1E212A` | `#111319` |
| SwiftDark Obsidian | `#0D0D0E` | `#19191B` | `#101011` |
| SwiftDark Light | `#FFFFFF` | `#F6F6F8` | `#FAFAFA` |

The palettes use pink keywords, coral strings, teal declarations and violet built-ins. Comments stay italic. TypeScript, JSX, Rust and C++ have additional language-specific rules. Each palette also covers terminal colors, version control, diagnostics and suggestions.

## Set up the editor

Install a VSIX from [Releases](https://github.com/karthik558/SwiftDark/releases) using **Extensions → … → Install from VSIX…**, or build a local package with `./scripts/build-and-install.sh --no-bump --no-install`.

Open the Command Palette with **⌘⇧P** on macOS or **Ctrl+Shift+P** on Windows and Linux. The three choices work independently.

1. **Preferences: Color Theme** → pick a SwiftDark palette.
2. **Preferences: File Icon Theme** → **SwiftDark Icons**. The file and folder artwork switches with the active palette.
3. **Preferences: Product Icon Theme** → **SwiftDark Product Icons — Outline** or **SwiftDark Product Icons — Filled**.

### Product icon styles

![Outline and Filled product icons in Obsidian and Light](./previews/product-icons.png)

Both styles inherit the active UI colors. They cover navigation, editing, source control, debugging, terminals, AI assistants, notifications and the status bar. Shared actions use the same glyph across views. State markers such as empty and filled stars keep their meaning in both styles. Native macOS controls, webviews and extensions that draw their own images are outside the product icon API.

| Style | `workbench.productIconTheme` |
| --- | --- |
| Outline | `swiftdark-product-icons` |
| Filled | `swiftdark-product-icons-filled` |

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

## Publish a release

Set the version in `package.json` and add a matching `## 1.2.1` heading with release notes in [CHANGELOG.md](./CHANGELOG.md), replacing the example version as needed. Commit those changes before tagging the release.

Pushing the matching tag (for example, `v1.2.1`) triggers [Release VSIX](./.github/workflows/release.yml). It verifies the version and notes, packages the extension, checks the license and publishes the VSIX to GitHub Releases. Ordinary branch pushes do not publish a release.

## Artwork

The extension icon source is [scripts/icon.svg](./scripts/icon.svg). The product fonts combine original SwiftDark drawings with [Phosphor Icons](https://phosphoricons.com/) under the [MIT license](./PHOSPHOR-LICENSE.txt). Both WOFFs and manifests are checked in. Packaging requires no icon dependencies.

To change the artwork, edit [the icon map](./scripts/product-icons.json) and [font generator](./scripts/build-product-icons.py). Each key names a drawing, with optional `/variant` and `+badge` modifiers. Each list contains the editor IDs using that drawing. Rebuild both styles in a Python 3.13 virtual environment.

```bash
python3 -m pip install fonttools==4.69.1 skia-pathops==0.9.2
npm install --no-save --package-lock=false --ignore-scripts @phosphor-icons/core@2.1.1
python3 scripts/build-product-icons.py node_modules/@phosphor-icons/core
```

[MIT](./LICENSE) © [Karthik Lal](https://github.com/karthik558)
