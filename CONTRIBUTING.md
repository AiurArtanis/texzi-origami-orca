# 贡献与反馈指南 · Issues Only

感谢你关注并使用 **Texzi Origami Glass for Orca**！

## 开源协作规则

本仓库采用 **「接受 Issue，不接受 Pull Request」** 的开源维护模式：

- **欢迎提交 Issue**：
  - Orca 新版本升级导致的配色异常、界面槽位变化或面板显示问题
  - 编辑器语法高亮、Diff 对比、终端 ANSI 16 色的对比度与可读性反馈
  - 新增常见扩展名的 Texzi 文件徽章图标需求
  - 与其他配色或字体组合下的清晰度建议
- **不接受外部 Pull Request**：
  - 本插件的全部 10 套应用主题、10 套终端主题、文件徽章与外观面板资源均由上游 **[Texzi](https://github.com/AiurArtanis/texzi)** 折纸玻璃（Origami Glass）设计系统单一真源（`design/v050-themes-tokens.json` → `tools/build.py`）统一生成，并同步执行 WCAG 2.1 ≥ 4.5:1 与 Orca 渲染对比度守卫审计。
  - 为保持跨端设计语言的一致性与审计闭环，仓库仅由维护者统一合入修改，**外部提交的 PR 将由自动化工作流礼貌说明并自动关闭**。
  - 如果你希望基于本项目进行魔改或定制自己的配色方案，完全欢迎在 [MIT 许可证](./LICENSE) 范围内 **Fork 本仓库** 独立发布与维护！

## 如何提交高质量的 Issue

提交问题时，建议附带以下信息以帮助快速定位：

1. **Orca 版本号**（如 `1.4.292`）与操作系统（Windows / macOS / Linux）
2. **当前使用的配色与明暗模式**（例如「靛蓝夜海 · 深色」或 `texzi-indigo-sea-dark`）
3. **问题场景与截图**（如编辑器 Diff 视图、终端命令行、侧栏面板、对话气泡等）
4. **预期效果或可读性说明**

---

## English Summary

**Issues are welcome; Pull Requests are not accepted.**

All theme tokens, terminal palettes, icon assets, and panel data in this repository are generated from the upstream [Texzi](https://github.com/AiurArtanis/texzi) Origami Glass design system (`design/v050-themes-tokens.json`) and verified against WCAG 2.1 and Orca's paint-contrast guard.

- Please open an **Issue** for bug reports, contrast/readability feedback, Orca compatibility issues, or file-chip icon requests.
- External **Pull Requests** are automatically closed with a polite note. You are welcome to **fork** this repository under the [MIT License](./LICENSE) for your own customization.
