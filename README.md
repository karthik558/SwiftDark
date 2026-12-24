<p align="center">
  <img src="./icon.png" width="112" height="112" alt="SwiftDark crescent and code brackets" />
</p>

<h1 align="center">SwiftDark</h1>

<p align="center">
  Five Xcode-inspired color themes, adaptive file icons, and outline &amp; filled product icons for VS Code and Antigravity IDE.
</p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=karthik558.swiftdark">
    <img src="https://img.shields.io/visual-studio-marketplace/v/karthik558.swiftdark?style=flat-square&labelColor=1F1F24&color=0A84FF&label=VS%20Code%20Marketplace" alt="VS Code Marketplace Version" />
  </a>
  <a href="https://marketplace.visualstudio.com/items?itemName=karthik558.swiftdark">
    <img src="https://img.shields.io/visual-studio-marketplace/i/karthik558.swiftdark?style=flat-square&labelColor=1F1F24&color=30D158&label=Installs" alt="Installs" />
  </a>
  <a href="https://github.com/karthik558/SwiftDark/releases">
    <img src="https://img.shields.io/github/v/release/karthik558/SwiftDark?style=flat-square&labelColor=1F1F24&color=F05138&label=Release" alt="GitHub Release" />
  </a>
  <a href="./LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-8E8E9E?style=flat-square&labelColor=1F1F24" alt="MIT License" />
  </a>
</p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=karthik558.swiftdark"><strong>VS Code Marketplace</strong></a> ·
  <a href="https://github.com/karthik558/SwiftDark/releases">Releases</a> ·
  <a href="./CHANGELOG.md">Changelog</a> ·
  <a href="https://github.com/karthik558/SwiftDark/issues">Report an Issue</a>
</p>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./previews/light.png">
  <img src="./previews/obsidian.png" alt="SwiftDark in Antigravity IDE with the Explorer and TypeScript editor" width="100%">
</picture>

<p align="center">
  <a href="./previews/obsidian.png">Obsidian preview</a> · <a href="./previews/light.png">Light preview</a>
</p>

## Install

### VS Code Marketplace *(recommended)*
- **[Install directly in VS Code](vscode:extension/karthik558.swiftdark)** or open the [Marketplace page](https://marketplace.visualstudio.com/items?itemName=karthik558.swiftdark).
- **Quick Open** (`⌘P` / `Ctrl+P`):
  ```text
  ext install karthik558.swiftdark
  ```
- **Terminal:**
  ```bash
  code --install-extension karthik558.swiftdark
  ```

### Antigravity IDE / Manual VSIX
Download the latest `.vsix` from [GitHub Releases](https://github.com/karthik558/SwiftDark/releases) and install it via **Extensions → `…` → Install from VSIX…**, or build and install locally:

```bash
./scripts/build-and-install.sh --no-bump
```

## Palettes

| Theme | Editor | Sidebar | Terminal |
| --- | --- | --- | --- |
| **SwiftDark** | `#1F1F24` | `#29292F` | `#1B1B20` |
| **SwiftDark Dusk** | `#26222B` | `#312C38` | `#231F28` |
| **SwiftDark Midnight** | `#14161C` | `#1E212A` | `#111319` |
| **SwiftDark Obsidian** | `#0D0D0E` | `#19191B` | `#101011` |
| **SwiftDark Light** | `#FFFFFF` | `#F6F6F8` | `#FAFAFA` |

The palettes use pink keywords, coral strings, teal declarations, and violet built-ins with italic comments. TypeScript, JSX, Rust, and C++ include additional language-specific rules. Every palette also covers terminal colors, version control, diagnostics, and suggestions.

## Activate themes & icons

Open the Command Palette (**⌘⇧P** on macOS / **Ctrl+Shift+P** on Windows & Linux). All three choices work independently:

1. **Preferences: Color Theme** → pick any SwiftDark palette.
2. **Preferences: File Icon Theme** → **SwiftDark Icons** *(switches automatically between dark and light artwork)*.
3. **Preferences: Product Icon Theme** → **SwiftDark Product Icons — Outline** or **SwiftDark Product Icons — Filled**.

### Product icon styles

![Outline and Filled product icons in Obsidian and Light](./previews/product-icons.png)

Both styles inherit the active UI colors and cover navigation, editing, source control, debugging, terminals, AI assistants, notifications, and the status bar. Shared actions use the same glyph across views, and state markers such as empty and filled stars stay consistent in both styles. Native macOS controls, webviews, and extensions that draw their own images are outside the product icon API.

| Style | `workbench.productIconTheme` |
| --- | --- |
| Outline | `swiftdark-product-icons` |
| Filled | `swiftdark-product-icons-filled` |

### Follow system appearance

Add these optional settings to your user `settings.json` to switch automatically between Obsidian and Light with your OS:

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

The editor controls the shape of tabs, windows, and panels. SwiftDark uses native theme colors and ships no runtime code or CSS patches.

## Antigravity App

Copy the contents of `antigravity-plugin/` to `~/.gemini/config/plugins/swiftdark/`. Select **SwiftDark** under **Settings → Appearance → Preset** and click **Apply**. This plugin supplies the five palettes; file and product icons belong to the IDE extension.

## Build & publish a release

Update [CHANGELOG.md](./CHANGELOG.md) with a matching `## <version>` heading, then run:

```bash
./scripts/build-and-install.sh
```

The script:
1. Prompts to bump the version in `package.json` (press **Enter** for patch, type `x.y.z`, or `keep`).
2. Validates `PHOSPHOR-LICENSE.txt`, all theme manifests, and icon assets.
3. Packages `swiftdark-<version>.vsix` and installs it into your detected IDE (`antigravity-ide`, `code`, `cursor`, or `codium`).
4. Asks if you want to **publish to Git, GitHub, and the VS Code Marketplace**—answering `y` commits and pushes your changes, pushes the `v<version>` tag (triggering [Release VSIX](./.github/workflows/release.yml)), and publishes the `.vsix` via `vsce`.

> **First-time Marketplace CLI login:** run `npx @vscode/vsce login karthik558` once (or set `VSCE_PAT`).

Useful flags:

```bash
./scripts/build-and-install.sh --bump patch --publish   # Auto-bump, build, install & publish
./scripts/build-and-install.sh --no-bump --no-publish   # Build & install locally only
./scripts/build-and-install.sh --dry-run                # Preview actions without changing anything
```

## Artwork

The extension icon source is [scripts/icon.svg](./scripts/icon.svg). The product fonts combine original SwiftDark drawings with [Phosphor Icons](https://phosphoricons.com/) under the [MIT license](./PHOSPHOR-LICENSE.txt). Both WOFFs and manifests are checked in, so packaging requires no icon dependencies.

To modify the artwork, edit [the icon map](./scripts/product-icons.json) and [font generator](./scripts/build-product-icons.py). Each key names a drawing with optional `/variant` and `+badge` modifiers; each list contains the editor IDs using that drawing. Rebuild both styles in a Python 3.13 virtual environment:

```bash
python3 -m pip install fonttools==4.69.1 skia-pathops==0.9.2
npm install --no-save --package-lock=false --ignore-scripts @phosphor-icons/core@2.1.1
python3 scripts/build-product-icons.py node_modules/@phosphor-icons/core
```

---

<p align="center">
  <a href="./LICENSE">MIT License</a> © <a href="https://github.com/karthik558">Karthik Lal</a>
</p>
