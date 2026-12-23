# Contributing & Feedback · Issues Only

Thank you for using **Texzi Origami Glass for Orca**!

## Maintenance Policy

This repository follows an **Issues-only, no external Pull Requests** policy:

- **Issues are warmly welcome**:
  - Visual regressions, layout changes, or compatibility issues after Orca updates
  - Contrast or readability feedback for syntax highlighting, diffs, or ANSI 16 terminal colors
  - Requests for additional file-extension micro-chip icons
  - Localization or bilingual UX feedback (English / 简体中文)
- **External Pull Requests are not accepted**:
  - All 10 app themes, 10 terminal themes, file-chip icon themes, and panel palette tokens are generated from the upstream **[Texzi](https://github.com/AiurArtanis/texzi)** Origami Glass design system single source of truth (`design/v050-themes-tokens.json` → `tools/build.py`) and audited automatically against WCAG 2.1 ≥ 4.5:1 and Orca's paint-contrast guard.
  - To keep cross-platform design tokens and contrast audits consistent, changes are merged exclusively by the maintainer; **external PRs are automatically closed with a polite note**.
  - You are welcome to **fork** this repository under the [MIT License](./LICENSE) to build and publish your own variants.

## Filing a Helpful Issue

Please include:

1. **Orca version & OS** (e.g., `Orca 1.4.313` · Windows 11 / macOS / Linux)
2. **Active palette & mode** (e.g., `Indigo Sea · Dark` / `texzi-indigo-sea-dark`)
3. **Where it occurs + screenshots** (editor, diff, terminal, chat, sidebar, or Origami Glass panel)
4. **Expected behavior or readability notes**

---

## 中文说明（接受 Issue，不接受 PR）

感谢关注并使用 **Texzi Origami Glass for Orca**！本仓库采用 **「接受 Issue，不接受外部 Pull Request」** 的维护模式：

- 欢迎提交 **Issue** 反馈 Orca 兼容问题、对比度 / 语法高亮建议、双语体验或新增文件徽章需求。
- 全部主题与图标资源均由上游 **[Texzi](https://github.com/AiurArtanis/texzi)** 设计系统单一真源（`design/v050-themes-tokens.json` → `tools/build.py`）统一生成并通过 WCAG 2.1 ≥ 4.5:1 及 Orca 对比度守卫校验；外部 PR 将由自动化工作流礼貌说明并关闭。
- 欢迎在 [MIT 许可证](./LICENSE) 下自由 **Fork** 本仓库定制专属配色。
