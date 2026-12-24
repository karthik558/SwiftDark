<p align="center">
  <img src="./icon.png" width="112" height="112" alt="SwiftDark icon" />
</p>

<h1 align="center">SwiftDark</h1>

<p align="center">
  Apple & Xcode-inspired <strong>Light</strong> and multi-shade <strong>Dark</strong> color themes for VS Code, Antigravity IDE, and the Antigravity App — complete with per-language syntax colors, tasteful italics, tuned terminal palettes, and custom SVG file icons.
</p>

<p align="center">
  <a href="https://github.com/karthik558/SwiftDark/releases"><img src="https://img.shields.io/badge/release-v1.0.0-0A84FF?style=flat-square" alt="Release v1.0.0" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-30D158?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/themes-5%20variants-5DD8FF?style=flat-square" alt="5 Variants" />
  <img src="https://img.shields.io/badge/icons-SwiftDark%20Icons-FD8F3F?style=flat-square" alt="SwiftDark Icons" />
</p>

---

## Included Themes

| Variant | Editor | Sidebar | Panel / Terminal | Vibe |
| --- | --- | --- | --- | --- |
| **SwiftDark** | `#1F1F24` | `#25252B` | `#1A1A1F` | Classic Xcode Default Dark |
| **SwiftDark Dusk** | `#1B1D26` | `#21232E` | `#14161E` | Cool blue-charcoal Xcode Dusk |
| **SwiftDark Midnight** | `#16161A` | `#1B1B20` | `#101014` | Deeper slate with punchier contrast |
| **SwiftDark Obsidian** | `#0E0E11` | `#131317` | `#08080A` | OLED-leaning low-glare black |
| **SwiftDark Light** | `#FFFFFF` | `#F5F5F7` | `#F8F8FA` | Crisp macOS / Xcode Default Light |

## Highlights

- **Per-language syntax colors:**
  - **TypeScript / TSX** — violet module keywords (`import`/`export`/`from`), magenta declarations (`const`/`let`/`function`), rose control flow (`return`/`await`/`if`), sky-blue imported identifiers, seafoam readonly constants, cyan types
  - **React / JSX** — React cyan `<Component />` tags, coral intrinsic HTML tags (`<div>`, `<footer>`), italic amber props (`className`, `href`), blue expression braces `{ }`
  - **Rust** — terracotta core keywords (`fn`/`impl`/`trait`), coral-red `mut`/`unsafe`, italic copper lifetimes (`'a`), tangerine macros (`println!`), aqua types, violet enum variants (`Ok`/`Err`/`Some`/`None`)
  - **C / C++** — royal indigo keywords & templates, plum qualifiers (`const`/`constexpr`/`virtual`/`override`), amber preprocessor (`#include`/`#define`), cobalt `std::` namespaces, rose header includes
- **Refined italics** — comments, doc comments, control keywords, storage modifiers, interfaces/protocols, parameters, decorators, attributes, CSS pseudo-classes, and Markdown links/quotes
- **Xcode-style editor chrome** — subtle active line highlight, pill inlay hints, sticky scroll border, bracket pair guides, and matching `symbolIcon.*` / `debugIcon.*` / `testing.icon*` badges
- **Internal terminal palette** — custom 16-color Xcode Console ANSI colors tuned per shade
- **SwiftDark Icons** — 40 lightweight dark & light SVG file icons (`swift`, `ts`, `tsx`, `js`, `jsx`, `json`, `html`, `css`, `py`, `rs`, `go`, `c`, `cpp`, `md`, `yaml`, `sh`, `git`, `config`, folders)

---

## Installation

### VS Code / Antigravity IDE (`.vsix`)

Download `swiftdark-1.0.0.vsix` from the [Releases](https://github.com/karthik558/SwiftDark/releases) page and install it:

```bash
code --install-extension swiftdark-1.0.0.vsix
```

Then activate:
1. **Preferences: Color Theme** (`Cmd+Shift+P`) → choose any **SwiftDark** variant
2. **Preferences: File Icon Theme** (`Cmd+Shift+P`) → choose **SwiftDark Icons**

### Antigravity App UI Theme Plugin

Copy `antigravity-plugin` to your global plugins directory:

```bash
cp -R antigravity-plugin ~/.gemini/config/plugins/swiftdark
```

Open **Settings > Appearance > Preset** (or the **SwiftDark** plugin card) and click **Apply**.

---

## License

[MIT](./LICENSE) © [Karthik Lal](https://github.com/karthik558)
