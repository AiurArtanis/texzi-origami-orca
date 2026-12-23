<div align="center">

<img src="assets/icon.png" alt="Texzi Origami Glass Icon" width="88" height="88" />

<h1>Texzi Origami Glass · Orca 折纸玻璃主题套件</h1>

<p>
  🌐 <a href="./README.md">English</a> · <strong>简体中文</strong>
</p>

<p>
  <strong>将 <a href="https://github.com/AiurArtanis/texzi">Texzi</a> 的「折纸玻璃 · Origami Glass」视觉系统原生带入 <a href="https://orca.dev">Orca</a></strong><br/>
  5 套主题色系 × 浅 / 深 10 套全量界面与终端配色 · 50+ 文件微芯片徽章 · 双语「折纸玻璃」面板（默认英文，一键切换简体中文）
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
  <a href="#-快速安装">快速安装</a> ·
  <a href="#-5-套配色--浅--深全景">配色图鉴</a> ·
  <a href="#-折纸玻璃面板与命令">折纸玻璃面板</a> ·
  <a href="#-文件类型徽章与材质分层">文件徽章 & DNA</a> ·
  <a href="#-路线图折纸玻璃完整形态">路线图</a> ·
  <a href="#-推荐搭配配置">推荐配置</a> ·
  <a href="#-开源规则接受-issue不接受-pr">开源规则</a>
</p>

<br/>

<img src="assets/cover.png" alt="Texzi Origami Glass 主题展示图" width="100%" />

</div>

---

## ✨ 设计亮点

| 维度 | 说明 |
| :--- | :--- |
| **折纸玻璃 P0–P3 材质体系** | 沿 **132° 对角渐变** 把 `P0` 外框洗色自然落到左栏、顶栏与右栏，同时保持 `P1` 编辑器 / 对话 / 终端为纯净不透明纸面，阅读长文零噪点。 |
| **10 套应用 + 10 套终端全链路** | 5 套独立色系 × 浅 / 深双模式；每次切换自动同步应用界面、Monaco 代码语法、Diff 行内/侧槽、Git 状态徽标与完整 ANSI 16 色终端。 |
| **零斜体 CJK 语法与对比度兜底** | 全部语法 token 禁用中文易发虚的 `italic`；经全量 **WCAG 2.1 ≥ 4.5:1** 与 **Orca 渲染对比度守卫** 自动审计，0 条丢弃、0 条不合格。 |
| **极简权限 · 零后台轮询 · 零网络请求** | 仅声明 `appearance:write` 与 `storage:own` 两项最小权限；纯事件驱动（无后台定时器）、不访问网络、不读写工作区文件、不含任何遥测脚本。 |

---

## 🚀 快速安装

### 方式一：Orca CLI 一行安装（推荐）

```bash
orca plugin install AiurArtanis/texzi-origami-orca
```

> 首次安装带 `trusted-worker` 的插件时，CLI 会展示权限明细并给出带 `--approve` 指纹的确认命令，核对无误后复跑即可完成安装。

### 方式二：在 Orca 客户端中安装

- **社区插件目录**：访问 [Orca 插件页面](https://orca.dev/plugins/aiurartanis/texzi-origami-orca)，或在 Orca 客户端内进入 **Settings → Plugins** 搜索 **`Texzi Origami Glass`**。
- **Git URL 直接安装**：进入 **Settings → Plugins → Add plugin → From a Git URL…**，粘贴以下地址并安装：
  ```text
  https://github.com/AiurArtanis/texzi-origami-orca#v1.3.0
  ```

> 💡 `v1.3.0` 起插件界面**默认英文**（保留完整简体中文体验）：安装后点击侧边栏的**折纸玻璃视窗图标**打开 **Origami Glass** 面板，点右上角 **`中文`**、进入 **Settings › Language** 选择 **简体中文**，或在命令面板运行 **`Texzi: Switch Language (English / 简体中文)`**，即可永久切换回完整的 **「折纸玻璃」** 中文界面、中文状态栏与中文提示（重启保留记忆）。

<details>
<summary>🔒 <strong>查看插件权限与运行模型（完全透明）</strong></summary>

| 项 | 值 | 说明 |
| :--- | :--- | :--- |
| **运行沙箱** | `trusted-worker` | 符合 Orca 插件规范 v2，无原生二进制、无外部脚本、无后台轮询 |
| **`appearance:write`** | 切换主题 | 仅在用户点击面板、状态栏或执行命令时应用选中的 Texzi 主题 |
| **`storage:own`** | 保存偏好 | 仅在插件私有存储内记录你选中的「配色 ID / 浅深模式」、界面语言（`en` / `zh-CN`）、状态栏可见性与面板卡片折叠记忆 |
| **网络 / 文件系统权限** | **无** | 零外联请求，不读取、不上传任何代码或对话内容 |

</details>

---

## 🎨 5 套配色 × 浅 / 深全景

每套配色均源自 [Texzi](https://github.com/AiurArtanis/texzi) 原生设计色盘，独立提供专属 **Z 折纸徽标**、**主强调色（Iris）**、**不透明纸面（Paper）** 与 **顶部/侧栏彩条（z-ribbon）**：

| 徽标 | 配色名称 | ID | 风格气质 | 浅色纸面 / 主色 | 深色纸面 / 主色 |
| :---: | :--- | :--- | :--- | :--- | :--- |
| <img src="panel/icons/soft-ribbon.png" width="24" height="24" alt="柔光缎带" /> | **柔光缎带** | `soft-ribbon` | 柔粉 × 薰衣草紫，明朗通透（默认） | `#FCFCFE` · `#5B50E6` | `#16161C` · `#8B7AFF` |
| <img src="panel/icons/indigo-sea.png" width="24" height="24" alt="靛蓝夜海" /> | **靛蓝夜海** | `indigo-sea` | 深海靛蓝 × 冰青微光，沉静专注 | `#F9FBFE` · `#2552B8` | `#0E1524` · `#5893FF` |
| <img src="panel/icons/autumn-glow.png" width="24" height="24" alt="秋日暖照" /> | **秋日暖照** | `autumn-glow` | 暖杏纸面 × 苍翠苔绿，温润耐看 | `#FCFBF7` · `#356B52` | `#181611` · `#72B495` |
| <img src="panel/icons/burgundy-amber.png" width="24" height="24" alt="酒红琥珀" /> | **酒红琥珀** | `burgundy-amber` | 绛红 × 琥珀暖金，饱满醇厚 | `#FDFBFA` · `#8F1D48` | `#1B1316` · `#E85A84` |
| <img src="panel/icons/mist-white.png" width="24" height="24" alt="素白微岚" /> | **素白微岚** | `mist-white` | 极简纯白 × 石板灰蓝，极致降噪 | `#FFFFFF` · `#394B61` | `#13161B` · `#8DA2BC` |

### ☀️ 浅色系列 · Light Collection

> 所有展示色值均由仓库真实产物 `themes/*.json` 与 `terminal/*.json` 直接渲染，包含代码语法高亮、Diff 柔化着色、Git 修饰符与 ANSI 16 色终端。

<img src="assets/screenshots/palettes-light.png" alt="Texzi Origami Glass 5 套浅色主题全览" width="100%" />

### 🌙 深色系列 · Dark Collection

<img src="assets/screenshots/palettes-dark.png" alt="Texzi Origami Glass 5 套深色主题全览" width="100%" />

---

## 🧭 「折纸玻璃」面板与命令

插件内置专属侧栏面板（使用「折纸玻璃视窗」线框图标），`v1.3.0` 默认以英文（**Origami Glass**）展示，并在面板右上角、**设置 › 界面语言** 与命令面板内置一键切换 **简体中文（「折纸玻璃」）** 的完整入口且持久化记忆。面板分为 **配色**、**设置**、**设计 DNA** 三个可折叠记忆卡片块，采用与 Texzi 一致的 **「明暗模式 × 配色风格」双键独立偏好**：无论你是按昼夜切深浅，还是按心情换色系，两者互不打架，且一键同步界面、编辑器与终端，内置防抖锁避免快速连点乱序。

<img src="assets/screenshots/panel-appearance.png" alt="「折纸玻璃」侧栏面板展示" width="100%" />

### 内置命令与状态栏入口

| 命令 / 入口 | 作用 |
| :--- | :--- |
| **`Texzi: Toggle Light / Dark`** (`texzi.toggleMode`) | 保持当前 5 套配色不变，一键在浅色 / 深色间切换 |
| **`Texzi: Show / Hide Status Bar Item`** (`texzi.statusBar.toggle`) | 显示或隐藏底部状态栏的配色入口（也可在「折纸玻璃 › 设置」中切换，重启后保留记忆） |
| **`Texzi: Switch Language (English / 简体中文)`** (`texzi.language.toggle`) | 在 **English** 与 **简体中文（「折纸玻璃」）** 之间一键切换面板、状态栏、悬停提示与命令反馈 |
| **`Texzi Palette: Soft Ribbon`** (`texzi.palette.soft-ribbon`) | 保持当前明暗模式，直接切到「柔光缎带」并同步终端 |
| **`Texzi Palette: Indigo Sea`** (`texzi.palette.indigo-sea`) | 保持当前明暗模式，直接切到「靛蓝夜海」并同步终端 |
| **`Texzi Palette: Autumn Glow`** (`texzi.palette.autumn-glow`) | 保持当前明暗模式，直接切到「秋日暖照」并同步终端 |
| **`Texzi Palette: Burgundy Amber`** (`texzi.palette.burgundy-amber`) | 保持当前明暗模式，直接切到「酒红琥珀」并同步终端 |
| **`Texzi Palette: Mist White`** (`texzi.palette.mist-white`) | 保持当前明暗模式，直接切到「素白微岚」并同步终端 |
| **状态栏 `配色名 · 浅色 / 深色`** | 底部状态栏快捷入口（默认开启，可按需隐藏）；点击一键切换浅色 / 深色，文本与悬停提示随所选语言实时切换 |

> ℹ️ **关于 Orca 宿主多语言能力的说明**：当前 Orca `manifestVersion: 2` 插件清单仅允许单语言静态字符串（暂不支持多语言 `l10n` 清单字段），因此插件市场简介、侧栏页签静态标题（`Origami Glass`）、主题/图标选择器名称与命令面板静态名称默认使用英文（语言切换命令标题保留了 `简体中文` 关键字方便中文检索）；插件运行时的**「折纸玻璃」面板全部界面、状态栏文本、悬停提示与命令反馈**均支持完整简体中文切换与重启记忆。

---

## 🧩 文件类型徽章与材质分层

- **2 套微芯片文件图标主题**（`Texzi File Chips · Light` & `Texzi File Chips · Dark`，ID 保持 `texzi-chips-light` / `texzi-chips-dark` 不变）：覆盖 50+ 常见编程、配置与文档扩展名。核心文本（`.md` / `.markdown` / `.txt` / `README.md`）自带 Texzi 标志性 **120° `z-ribbon` 彩条**；其余代码与工程文件遵循 **Flat-By-Default 降噪原则**，清晰克制不抢视觉重心。
- **2 份折纸风新建文件模板**：支持在 Orca 新建文件时直接选用 **`Texzi Note (with frontmatter)`**（`templates/texzi-note.md`）与 **`Texzi DNA Handoff Card (6-Line)`**（`templates/dna-handoff.md`）。

<img src="assets/screenshots/file-chips-and-dna.png" alt="Texzi 文件类型徽章与 P0-P3 折纸玻璃材质分层" width="100%" />

### 折纸玻璃材质如何适配 Orca？

Orca 主题体系以单色 Token 为主，本插件没有生硬地堆砌杂色，而是把 Texzi 的玻璃层序精准转译为原生等价结构：

1. **P0 外框洗色（132° 跨面板衔接）**：通过沿 132° 对角渐变分别采样左栏、顶栏、右栏，让跨栏色调自然过渡而非死板纯灰。
2. **P1 不透明纸面主角**：编辑器、终端与对话区保持纯色纸面，高密度代码和长对话阅读更护眼。
3. **P2 抬起标签与 `z-ribbon` 彩条**：激活标签页始终呈现纯白 / 亮纸质感，配以对应色系顶部焦点彩条。
4. **P3 浮层与全量对比度验证**：全量 10 套主题自动通过 WCAG 2.1 ≥ 4.5:1 及 Orca 渲染守卫校验，完整数据见 [`design/contrast-report.md`](./design/contrast-report.md)。

---

## 🗺️ 路线图：折纸玻璃完整形态

> **未来概念说明 · 依赖 Orca 上游宿主能力**：以下路线图展示的是 **「折纸玻璃」** 在 Orca 开放对应宿主 API 后规划实现的完整体验。为保持交互诚实与可预期，`v1.3.0` 版本**不提供无效占位假开关**，也**不以面板局部动画冒充全窗过渡**——相关上游能力落地后将第一时间完整实装。

### 1. 新版左侧 App Rail 入口与左右双向停靠

目前 Orca 尚未向插件开放左侧 **App Rail** 面板放置声明与运行时停靠位查询能力。待宿主支持后，**「折纸玻璃」** 将以全新「折纸玻璃视窗」图标进驻左侧 App Rail，并在 **设置** 卡片提供一键停靠开关（开启停靠左侧 App Rail 与右侧工具并存，关闭平滑切回右侧栏），重启保留记忆并在旧版 Orca 自动回退右侧：

<img src="assets/screenshots/roadmap-left-rail-docking.png" alt="未来概念图：「折纸玻璃」面板通过折纸玻璃视窗图标停靠新版 Orca 左侧 App Rail 并支持通过开关切回右侧栏" width="100%" />

- **当前状态**：未来概念（依赖 Orca 宿主 API；**`v1.3.0` 不提供假开关**）
- **上游追踪 Issue**：**[stablyai/orca#72820 — Expose App Rail placement and active dock side for plugin panels](https://github.com/stablyai/orca/issues/72820)**
- **待宿主支持后的升级计划**：
  - [ ] 在 **「折纸玻璃 › 设置」** 新增左侧停靠开关，支持将面板从右侧栏移至新版左侧 App Rail，关闭即切回右侧。
  - [ ] 通过 `storage:own` 持久化停靠偏好，并按宿主能力检测在旧版 Orca 上自动兼容回退右侧栏。

### 2. 从面板所在侧横扫全窗的方向性主题过渡

插件面板运行在受宿主隔离的视图框架内，无法跨出自身边界渲染全窗口遮罩。待 `appearance.apply` 支持由宿主渲染方向性窗口过渡后，切换配色或浅 / 深模式时将自动识别 **「折纸玻璃」** 当前停靠侧，并沿对应方向触发整窗**折纸玻璃折痕扫屏**（停靠左侧时 **左 → 右** 横扫全窗，停靠右侧时 **右 → 左** 横扫全窗）：

<img src="assets/screenshots/roadmap-directional-transition.png" alt="未来概念图：切换配色或浅深模式时从「折纸玻璃」面板所在侧横扫全窗的双向分镜（左→右 / 右→左）" width="100%" />

- **当前状态**：未来概念（依赖 Orca 宿主 API；**`v1.3.0` 不上局部替代动画**）
- **上游追踪 Issue**：**[stablyai/orca#72821 — Allow host-rendered directional window transitions in `appearance.apply`](https://github.com/stablyai/orca/issues/72821)**
- **待宿主支持后的升级计划**：
  - [ ] **感知面板侧的全窗扫屏**：由宿主合成层统一覆盖侧栏、标签栏、编辑器、终端与状态栏（面板在左则 **左 → 右**，面板在右则 **右 → 左**）。
  - [ ] **快速连点合并与减弱动态兼容**：高频连点按 **Latest-Wins** 取消旧帧并只保留最新目标；检测到 `prefers-reduced-motion: reduce` 时自动切换为无位移即时生效。

### 3. P0 连续 132° 半透明玻璃外框与磨砂浮层

目前 Orca 应用主题规范仅支持**不透明纯色 Token**（不接受 CSS 渐变与外框透明通道），因此当前版本只能通过对 Texzi 132° 洗色渐变做**分段单点纯色采样**来近似还原左栏、顶栏与右栏，无法完整呈现原生 Texzi 的连续玻璃外框。

下图是**设定中 Texzi Origami Glass 迁移到 Orca 后本该呈现的完整材质形态**：

<img src="assets/screenshots/roadmap-origami-vision.png" alt="未来概念图：连续 132° 半透明玻璃外框与 100% 不透明纸面" width="100%" />

- **当前状态**：未来概念（依赖 Orca 应用主题外框 Token 规范扩展）
- **上游追踪 Issue**：**[stablyai/orca#63199 — Support linear gradients and alpha channels for outer chrome tokens in app themes](https://github.com/stablyai/orca/issues/63199)**
- **待框架支持后的升级计划**：
  - [ ] **P0 连续 132° 洗色外框 + 透明通道**：去除左栏 / 顶栏 / 右栏 / 状态栏之间的平色接缝，让整窗外框呈现一条连续 132° 折纸玻璃渐变，并叠加透明通道透出 Windows Mica / Acrylic 与 macOS Vibrancy 系统材质（同时坚守 P1 编辑器、对话区与终端 100% 不透明纸面）。
  - [ ] **P2 活动标签 3px 渐变 `z-ribbon`**：将活动标签页焦点条从单色升级为与各配色徽标对应的三段式 120° 渐变彩带。
  - [ ] **P3 半透明磨砂浮层**：命令面板、菜单与悬停浮层升级为局部磨砂玻璃，并在关闭系统透明或开启高对比度模式时确定性回退纯色、保持全量 WCAG ≥ 4.5:1。

> 待 Orca 宿主逐步开放上述能力后，**「折纸玻璃」** 面板与 5 套配色 × 浅 / 深共 10 套主题将第一时间同步完善至完整形态。

---

## ⚙️ 推荐搭配配置

在 Orca 的 **Settings → Appearance** 中可配合以下设置获得最接近 Texzi 桌面端的体验：

| 设置项 | 推荐值 | 说明 |
| :--- | :--- | :--- |
| **UI 字体（Windows 11）** | `Segoe UI Variable Text, Microsoft YaHei UI, sans-serif` | 与 Texzi 桌面端一致的现代中文无衬线观感 |
| **代码 / 终端字体** | `Cascadia Mono, Consolas, monospace` | 配合本插件零斜体 CJK 语法高亮，中英混排对齐舒适 |
| **文件图标主题** | `Texzi File Chips · Light / Dark` | 在 Settings → Appearance → Icon Theme 中按当前浅/深模式选择 |
| **窗口背景不透明度** | `1`（不透明纸面） | 保留 P1 不透明纸面的最佳对比度；如需磨砂可自行调低 |

---

## 🛠️ 架构与本地构建

<details>
<summary>展开查看仓库结构与构建 / 验证命令</summary>

```text
texzi-origami-orca/
├── orca-plugin.json          # Orca 插件清单 (manifestVersion: 2，默认英文)
├── worker.mjs                # 插件运行入口（命令、状态栏、双语通信、双键持久化）
├── assets/
│   ├── en/                   # 英文商店封面图（默认）
│   ├── screenshots/          # 保留的中文 README 功能展示图与路线图概念图
│   └── screenshots/en/       # 英文版商店与 README 功能展示图及路线图概念图
├── panel/
│   ├── index.html            # 「折纸玻璃 / Origami Glass」双语独立交互面板
│   ├── palettes.json         # 由 build.py 生成的双语面板配色数据
│   └── icons/                # 5 套配色专属折纸 Z 徽标
├── design/
│   ├── v050-themes-tokens.json  # 单一真源：5 套配色 × 浅/深折纸玻璃设计 DNA
│   └── contrast-report.md    # 自动生成的全量 WCAG 2.1 & Orca 守卫审计报告
├── themes/                   # 自动生成的 10 套 Orca 应用与编辑器主题
├── terminal/                 # 自动生成的 10 套 Orca 终端 ANSI 16 色主题
├── icons/                    # 2 套微芯片文件图标主题与矢量徽章 SVG
├── templates/                # 2 份内置 Markdown 文档模板
└── tools/build.py            # 零第三方依赖生成器（Python 3 标准库）
```

如需在本地校验或从 `design/v050-themes-tokens.json` 重新生成全部产物：

```bash
# 重新生成全部 10 套应用主题、10 套终端主题、面板数据与对比度报告
python -I -B tools/build.py

# 使用 Orca 官方 CLI 验证清单、资源尺寸与规则合规性
orca plugin validate . --json
```

</details>

---

## 📜 开源规则（接受 Issue，不接受 PR）

本项目基于 **[MIT 许可证](./LICENSE)** 开源，欢迎自由使用、学习与 Fork。

在协作维护上，本仓库采用 **「接受 Issue，不接受外部 Pull Request」** 的规则（详见 [`CONTRIBUTING.md`](./CONTRIBUTING.md)）：

- ✅ **非常欢迎提交 [Issue](https://github.com/AiurArtanis/texzi-origami-orca/issues/new/choose)**：如果你遇到 Orca 新版本兼容问题、对比度或语法高亮细节建议，或者希望补充某种语言的文件微芯片图标，请随时提 Issue 告诉我。
- 🚫 **不接受外部 Pull Request**：为保证与上游 [Texzi](https://github.com/AiurArtanis/texzi) 设计系统单一真源和对比度审计口径的完全一致，仓库修改仅由维护者统一合入；外部 PR 将由自动化工作流礼貌说明并自动关闭。
- 🍴 **自由 Fork**：如需打造个人专属配色或定制版，完全欢迎在 MIT 协议下 Fork 本仓库独立维护。

---

<div align="center">
  <sub>Made with Origami Glass DNA from <a href="https://github.com/AiurArtanis/texzi">Texzi</a> · Built for <a href="https://orca.dev">Orca</a></sub>
</div>
