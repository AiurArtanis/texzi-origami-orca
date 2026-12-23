<div align="center">

<img src="assets/icon.png" alt="Texzi Origami Glass Icon" width="88" height="88" />

<h1>Texzi Origami Glass for Orca</h1>

<p>
  🌐 <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
</p>

<p>
  <strong>Bringing <a href="https://github.com/AiurArtanis/texzi">Texzi</a>'s "Origami Glass" design system natively to <a href="https://orca.dev">Orca</a></strong><br/>
  5 Signature Palettes × Light / Dark (10 App &amp; Terminal Themes) · 50+ File Micro-Chip Icons · Bilingual Origami Glass Panel (English / 简体中文)
</p>

<p>
  <a href="https://orca.dev/plugins/aiurartanis/texzi-origami-orca">
    <img src="https://img.shields.io/badge/Orca-%3E%3D1.4.274-5B50E6?style=flat-square&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxNiAxNiI+PGNpcmNsZSBjeD0iOCIgY3k9IjgiIHI9IjYiIGZpbGw9IiNmZmYiLz48L3N2Zz4=" alt="Orca >= 1.4.274" />
  </a>
  <img src="https://img.shields.io/badge/Themes-10%20App%20%2B%2010%20Terminal-2552B8?style=flat-square" alt="10 App + 10 Terminal Themes" />
  <img src="https://img.shields.io/badge/WCAG%202.1-%E2%89%A5%204.5%3A1%20(0%20fails)-0D7D6A?style=flat-square" alt="WCAG >= 4.5:1" />
  <a href="https://github.com/AiurArtanis/texzi-origami-orca/issues">
    <img src="https://img.shields.io/badge/Issues-Welcome-1F6D56?style=flat-square" alt="Issues Welcome" />
  </a>
  <a href="./CONTRIBUTING.md">
    <img src="https://img.shields.io/badge/PRs-Not%20Accepted-9B4E10?style=flat-square" alt="PRs Not Accepted" />
  </a>
  <a href="./LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-495A72?style=flat-square" alt="MIT License" />
  </a>
</p>

<p>
  <a href="#-quick-install">Quick Install</a> ·
  <a href="#-5-palettes--light--dark-gallery">Palettes</a> ·
  <a href="#-origami-glass-panel--commands">Origami Glass Panel</a> ·
  <a href="#-file-type-chips--material-hierarchy">File Chips &amp; DNA</a> ·
  <a href="#-roadmap-full-origami-glass-vision">Roadmap</a> ·
  <a href="#-recommended-settings">Recommended Settings</a> ·
  <a href="#-open-source-policy-issues-only">Open Source Policy</a>
</p>

<br/>

<img src="assets/en/cover.png" alt="Texzi Origami Glass Themes Showcase" width="100%" />

</div>

---

## ✨ Design Highlights

| Pillar | Details |
| :--- | :--- |
| **Origami Glass P0–P3 Material Hierarchy** | Samples Texzi's **132° diagonal wash** across the left sidebar, top tab bar, and right sidebar (`P0`), while keeping editors, agent chats, and terminals on 100% opaque, noise-free paper (`P1`). |
| **10 App + 10 Terminal Full-Stack Themes** | 5 independent palettes × Light / Dark modes; every switch synchronizes the app shell, Monaco syntax highlighting, inline/gutter diffs, Git status badges, and full ANSI 16-color terminals together. |
| **Zero-Italic CJK Syntax & Contrast Guard** | Disables italic font styles across all syntax tokens to keep CJK text crisp; audited automatically against **WCAG 2.1 ≥ 4.5:1** and **Orca's renderer contrast guard** with 0 drops and 0 failures. |
| **Minimal Permissions · Zero Idle Polling** | Requests only `appearance:write` and `storage:own`; strictly event-driven (zero background timers), zero network requests, no workspace file access, and no telemetry. |

---

## 🚀 Quick Install

### Option 1: Orca CLI (Recommended)

```bash
orca plugin install AiurArtanis/texzi-origami-orca
```

> On first install of a `trusted-worker` plugin, the CLI displays its permission summary and prints a confirmation command with an `--approve` fingerprint. Re-run it after reviewing to finish installation.

### Option 2: Inside the Orca Desktop App

- **Community Plugin Marketplace**: Visit the [Orca Plugin Page](https://orca.dev/plugins/aiurartanis/texzi-origami-orca), or open **Settings → Plugins** inside Orca and search for **`Texzi Origami Glass`**.
- **Install from Git URL**: Open **Settings → Plugins → Add plugin → From a Git URL…** and paste:
  ```text
  https://github.com/AiurArtanis/texzi-origami-orca#v1.3.0
  ```

> 💡 Once installed, open the **Origami Glass** sidebar panel (identified by its folded-glass pane icon), or click the bottom status bar pill (`Soft Ribbon · Light / Dark`) to toggle between Light and Dark modes instantly. Need Simplified Chinese? Click **`中文`** at the top-right of the panel, switch in **Settings › Language**, or run **`Texzi: Switch Language (English / 简体中文)`**.

<details>
<summary>🔒 <strong>Permissions &amp; Execution Model (Full Transparency)</strong></summary>

| Item | Value | Purpose |
| :--- | :--- | :--- |
| **Execution Mode** | `trusted-worker` | Orca Plugin Manifest v2 compliant; no native binaries, no external scripts, no background polling |
| **`appearance:write`** | Theme switching | Publishes the selected Texzi app + terminal theme only when triggered via the panel, status bar, or commands |
| **`storage:own`** | Preference storage | Persists your dual-key palette/mode choice, UI language (`en` / `zh-CN`), status bar visibility toggle, and panel collapse state in private plugin storage |
| **Network / Filesystem** | **None** | Zero outbound network calls; never reads or uploads workspace code or conversations |

</details>

---

## 🎨 5 Palettes × Light / Dark Gallery

Every palette is derived directly from [Texzi](https://github.com/AiurArtanis/texzi)'s native token catalog, shipping with its own **Origami Z Emblem**, **Iris Accent**, **Opaque Paper**, and **Active-Tab `z-ribbon`**:

| Emblem | Palette | ID | Character | Light Paper / Accent | Dark Paper / Accent |
| :---: | :--- | :--- | :--- | :--- | :--- |
| <img src="panel/icons/soft-ribbon.png" width="24" height="24" alt="Soft Ribbon" /> | **Soft Ribbon** · 柔光缎带 | `soft-ribbon` | Soft blush &amp; lavender, bright and airy (default) | `#FCFCFE` · `#5B50E6` | `#16161C` · `#8B7AFF` |
| <img src="panel/icons/indigo-sea.png" width="24" height="24" alt="Indigo Sea" /> | **Indigo Sea** · 靛蓝夜海 | `indigo-sea` | Deep indigo &amp; glacial cyan, calm and focused | `#F9FBFE` · `#2552B8` | `#0E1524` · `#5893FF` |
| <img src="panel/icons/autumn-glow.png" width="24" height="24" alt="Autumn Glow" /> | **Autumn Glow** · 秋日暖照 | `autumn-glow` | Warm cream paper &amp; moss green, gentle on eyes | `#FCFBF7` · `#356B52` | `#181611` · `#72B495` |
| <img src="panel/icons/burgundy-amber.png" width="24" height="24" alt="Burgundy Amber" /> | **Burgundy Amber** · 酒红琥珀 | `burgundy-amber` | Rich burgundy &amp; warm honey gold | `#FDFBFA` · `#8F1D48` | `#1B1316` · `#E85A84` |
| <img src="panel/icons/mist-white.png" width="24" height="24" alt="Mist White" /> | **Mist White** · 素白微岚 | `mist-white` | Pure pearl white &amp; slate blue-grey, ultra-minimal | `#FFFFFF` · `#394B61` | `#13161B` · `#8DA2BC` |

### ☀️ Light Collection

> All previews below are rendered directly from the generated `themes/*.json` and `terminal/*.json` artifacts, including syntax highlighting, soft diff tints, Git decorations, and ANSI 16-color terminals.

<img src="assets/screenshots/en/palettes-light.png" alt="Texzi Origami Glass 5 Light Themes Overview" width="100%" />

### 🌙 Dark Collection

<img src="assets/screenshots/en/palettes-dark.png" alt="Texzi Origami Glass 5 Dark Themes Overview" width="100%" />

---

## 🧭 Origami Glass Panel & Commands

The built-in **Origami Glass** sidebar panel — featuring the **Origami Folded Glass Pane** sidebar icon — defaults to **English** and includes a complete **Simplified Chinese (`折纸玻璃`)** mode persisted across restarts. Controls are organized into three collapsible, state-persisted cards (**Palettes**, **Settings**, and **Design DNA**) using Texzi's **dual-key (`mode × palette`)** model: switch Light/Dark independently from your palette, synchronize app + editor + terminal in one click, and rely on built-in rapid-click serialization.

<img src="assets/screenshots/en/panel-appearance.png" alt="Origami Glass Sidebar Panel" width="100%" />

### Commands & Status Bar Entry

| Command / Entry | Action |
| :--- | :--- |
| **`Texzi: Toggle Light / Dark`** (`texzi.toggleMode`) | Keeps the active palette and toggles between Light and Dark mode |
| **`Texzi: Show / Hide Status Bar Item`** (`texzi.statusBar.toggle`) | Shows or hides the bottom status bar palette pill (also available in **Origami Glass › Settings**, persisted across restarts) |
| **`Texzi: Switch Language (English / 简体中文)`** (`texzi.language.toggle`) | Toggles the panel UI (`Origami Glass` / `折纸玻璃`), status bar pill, hover tooltip, and command messages between **English** and **简体中文** |
| **`Texzi Palette: Soft Ribbon`** (`texzi.palette.soft-ribbon`) | Switches to **Soft Ribbon** in the current Light/Dark mode and syncs terminal colors |
| **`Texzi Palette: Indigo Sea`** (`texzi.palette.indigo-sea`) | Switches to **Indigo Sea** in the current Light/Dark mode and syncs terminal colors |
| **`Texzi Palette: Autumn Glow`** (`texzi.palette.autumn-glow`) | Switches to **Autumn Glow** in the current Light/Dark mode and syncs terminal colors |
| **`Texzi Palette: Burgundy Amber`** (`texzi.palette.burgundy-amber`) | Switches to **Burgundy Amber** in the current Light/Dark mode and syncs terminal colors |
| **`Texzi Palette: Mist White`** (`texzi.palette.mist-white`) | Switches to **Mist White** in the current Light/Dark mode and syncs terminal colors |
| **Status Bar `Palette · Light / Dark`** | Quick bottom-bar toggle (enabled by default, optional to hide); clicking flips cleanly between Light and Dark in your selected language |

> ℹ️ **Orca Host Localization Note**: Orca's `manifestVersion: 2` schema currently accepts single static strings only for manifest metadata (marketplace `description`, sidebar tab `title`, theme/icon/new-file picker titles, and command palette titles) and has no `l10n` manifest fields. In `v1.3.0`, static manifest entries default to English (with `简体中文` included in the language command title for discoverability), while all runtime plugin surfaces — the **Origami Glass / 折纸玻璃** panel UI, status bar pill, hover tooltip, and command messages — localize live between English and Simplified Chinese.

---

## 🧩 File Type Chips & Material Hierarchy

- **2 Micro-Chip File Icon Themes** (`Texzi File Chips · Light` &amp; `Texzi File Chips · Dark`): Covers 50+ common programming, config, and document extensions. Primary writing files (`.md`, `.markdown`, `.txt`, `README.md`) carry Texzi's signature **120° `z-ribbon`**, while code and engineering files follow **Flat-By-Default** low-noise styling.
- **2 Built-In Markdown Templates**: Available directly from Orca's New File menu — **`Texzi Note (with frontmatter)`** (`templates/texzi-note.md`) and **`Texzi DNA Handoff Card (6-Line)`** (`templates/dna-handoff.md`).

<img src="assets/screenshots/en/file-chips-and-dna.png" alt="Texzi File Chips and P0-P3 Origami Glass Material Hierarchy" width="100%" />

### How Origami Glass Adapts to Orca

Because Orca's current theme schema accepts flat color tokens, this plugin translates Texzi's glass hierarchy cleanly into native equivalents:

1. **P0 Outer Frame Wash (132° Cross-Chrome Sampling)**: Samples distinct points along the 132° diagonal wash for the left sidebar, top tab bar, and right sidebar so outer chrome carries subtle directional warmth rather than flat grey.
2. **P1 Opaque Paper Hero**: Keeps the code editor, terminal, and chat canvas on solid opaque paper for comfortable long-form reading.
3. **P2 Raised Active Tab &amp; `z-ribbon`**: Lifts the active tab cleanly into the paper surface with a palette-matched focus accent.
4. **P3 Popovers &amp; Contrast Verification**: All 10 themes automatically pass WCAG 2.1 ≥ 4.5:1 and Orca's renderer contrast guard. Full audit metrics live in [`design/contrast-report.md`](./design/contrast-report.md).

---

## 🗺️ Roadmap: Full Origami Glass Vision

> **Future Concepts · Pending Upstream Orca Host APIs**: The concepts below illustrate the full experience planned for **Origami Glass** once the required Orca host capabilities are exposed to plugins. To keep the experience honest and predictable, `v1.3.0` intentionally ships **no placeholder/fake docking switches** and **no panel-local substitute transition animations** — each capability will ship end-to-end as soon as its upstream issue lands.

### 1. Left App Rail Entry & Bidirectional Panel Docking

In newer Orca builds with the left **App Rail**, plugins currently cannot declare or switch their panel placement at runtime. Once host support lands, **Origami Glass** will surface its folded-glass pane icon directly in the left App Rail via a toggle inside **Settings** (move to left App Rail when ON, return to the right sidebar when OFF), remembering placement across restarts and falling back gracefully to the right sidebar on older Orca versions:

<img src="assets/screenshots/en/roadmap-left-rail-docking.png" alt="Future Concept: Origami Glass panel docked in Orca left App Rail with toggle switch back to right sidebar" width="100%" />

- **Status**: Future concept (depends on Orca Host API; **no fake switch in `v1.3.0`**)
- **Upstream Tracking Issue**: **[stablyai/orca#72820 — Expose App Rail placement and active dock side for plugin panels](https://github.com/stablyai/orca/issues/72820)**
- **Planned Upgrades Once Supported**:
  - [ ] Add a **Left App Rail docking toggle** under **Origami Glass › Settings** so the panel can dock on the left App Rail (coexisting alongside right-side tools) or return cleanly to the right sidebar.
  - [ ] Persist the chosen dock side in `storage:own` and detect host support automatically so older Orca versions continue docking on the right without errors.

### 2. Full-Window Directional Theme Transition

Plugin panels run inside an isolated host frame and cannot render overlays across the full Orca window. Once `appearance.apply` supports host-rendered directional transitions, switching any palette or Light/Dark mode will sweep an **Origami Glass crease** across the entire window starting from whichever side **Origami Glass** is currently docked on (**Left → Right** from the left App Rail, or **Right → Left** from the right sidebar):

<img src="assets/screenshots/en/roadmap-directional-transition.png" alt="Future Concept: Dual-direction mid-sweep storyboard showing Left-to-Right and Right-to-Left full-window Origami Glass theme transitions" width="100%" />

- **Status**: Future concept (depends on Orca Host API; **no panel-local substitute animation in `v1.3.0`**)
- **Upstream Tracking Issue**: **[stablyai/orca#72821 — Allow host-rendered directional window transitions in `appearance.apply`](https://github.com/stablyai/orca/issues/72821)**
- **Planned Upgrades Once Supported**:
  - [ ] **Dock-Aware Full-Window Sweep**: Trigger a single compositor-driven diagonal glass sweep covering sidebars, tab strip, editor, terminal, and status bar (`Left → Right` when docked left; `Right → Left` when docked right).
  - [ ] **Rapid-Click Latest-Wins & Reduced Motion**: Cancel/coalesce overlapping rapid switches cleanly to the latest target, and honor `prefers-reduced-motion: reduce` with an instant cut.

### 3. Continuous 132° Translucent Outer Chrome & Frosted Surfaces

Orca's app theme specification currently accepts **opaque solid-color tokens only** (no CSS gradients or alpha channels on outer chrome surfaces). As a result, current releases approximate Texzi's 132° wash by sampling flat colors per region rather than rendering one continuous translucent glass frame.

Below is the **intended full material vision of Texzi Origami Glass for Orca** once the host framework supports chrome gradients and translucency:

<img src="assets/screenshots/en/roadmap-origami-vision.png" alt="Future Concept: Continuous 132-deg translucent P0 chrome and 100% opaque P1 paper" width="100%" />

- **Status**: Future concept (depends on Orca App Theme schema support)
- **Upstream Tracking Issue**: **[stablyai/orca#63199 — Support linear gradients and alpha channels for outer chrome tokens in app themes](https://github.com/stablyai/orca/issues/63199)**
- **Planned Upgrades Once Supported**:
  - [ ] **P0 Continuous 132° Translucent Chrome**: Replace per-region flat color blocks with a single seamless 132° Origami Glass gradient + alpha channel letting Windows Mica/Acrylic and macOS Vibrancy bleed gently through the shell (while keeping P1 editor, chat, and terminal paper 100% opaque).
  - [ ] **P2 3px Gradient `z-ribbon` Active Tab Indicator**: Upgrade the solid active-tab indicator to each palette's 3-stop 120° `z-ribbon`.
  - [ ] **P3 Frosted Glass Popovers**: Bring translucent glass styling to command palettes, menus, and hover overlays with deterministic solid fallbacks when system transparency is off or High Contrast is enabled, preserving WCAG ≥ 4.5:1 across all stops.

> As soon as Orca exposes each of these host capabilities, **Origami Glass** and all 5 palettes × Light / Dark (10 themes) will be upgraded promptly.

---

## ⚙️ Recommended Settings

For the closest match to the native Texzi desktop experience, pair the theme with these settings under **Settings → Appearance**:

| Setting | Recommended Value | Notes |
| :--- | :--- | :--- |
| **UI Font (Windows 11)** | `Segoe UI Variable Text, Microsoft YaHei UI, sans-serif` | Matches Texzi's crisp native Windows typography |
| **Code / Terminal Font** | `Cascadia Mono, Consolas, monospace` | Pairs cleanly with zero-italic CJK syntax highlighting |
| **Icon Theme** | `Texzi File Chips · Light / Dark` | Pick the matching Light/Dark icon theme in Settings → Appearance |
| **Window Background Opacity** | `1` (opaque paper) | Preserves optimal P1 paper contrast; lower only if you prefer translucent chat/terminal |

---

## 🛠️ Architecture & Local Build

<details>
<summary>Expand repository layout and build / validation commands</summary>

```text
texzi-origami-orca/
├── orca-plugin.json             # Orca plugin manifest (manifestVersion: 2, English default)
├── worker.mjs                   # Plugin worker (commands, status bar, bilingual bridge, storage)
├── assets/
│   ├── en/                      # English marketplace cover (default)
│   ├── screenshots/             # Preserved Chinese README showcase & Roadmap visuals
│   └── screenshots/en/          # Recreated English marketplace & README visuals
├── panel/
│   ├── index.html               # Bilingual "Origami Glass / 折纸玻璃" sidebar panel
│   ├── palettes.json            # Generated bilingual palette catalog consumed by the panel
│   └── icons/                   # Five Origami Z palette emblems
├── design/
│   ├── v050-themes-tokens.json  # Single source of truth: 5 palettes × Light/Dark design DNA
│   └── contrast-report.md       # Auto-generated WCAG 2.1 & Orca contrast guard report
├── themes/                      # Generated 10 Orca app & editor themes
├── terminal/                    # Generated 10 Orca ANSI 16-color terminal themes
├── icons/                       # 2 micro-chip file icon themes and SVG assets
├── templates/                   # 2 built-in Markdown document templates
└── tools/build.py               # Zero-dependency generator (Python 3 stdlib only)
```

To regenerate all artifacts from `design/v050-themes-tokens.json` and validate locally:

```bash
# Regenerate all 10 app themes, 10 terminal themes, panel data, and contrast report
python -I -B tools/build.py

# Validate manifest, asset dimensions, and theme contrast with Orca's official CLI
orca plugin validate . --json
```

</details>

---

## 📜 Open Source Policy (Issues Only)

Licensed under the **[MIT License](./LICENSE)** — free to use, study, and fork.

To keep all themes, icons, and contrast audits strictly synchronized with the upstream [Texzi](https://github.com/AiurArtanis/texzi) design system, this repository follows an **Issues-only, no external Pull Requests** maintenance policy (see [`CONTRIBUTING.md`](./CONTRIBUTING.md)):

- ✅ **[Issues](https://github.com/AiurArtanis/texzi-origami-orca/issues/new/choose) are warmly welcome**: report Orca compatibility issues, contrast or syntax tweaks, or feature ideas anytime.
- 🚫 **External Pull Requests are not accepted**: changes are merged solely by the maintainer; external PRs are politely explained and auto-closed by workflow.
- 🍴 **Fork freely**: feel free to fork under the MIT License to create your own customized palettes or variants.

---

<div align="center">
  <sub>Made with Origami Glass DNA from <a href="https://github.com/AiurArtanis/texzi">Texzi</a> · Built for <a href="https://orca.dev">Orca</a></sub>
</div>
