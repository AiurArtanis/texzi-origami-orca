---
category: Design DNA Handoff Card
tags: [Origami Glass]
---

# Feature Name · DNA Handoff Card

> When a new feature has no full mockup yet, use these 6 lines to bind it to Texzi DESIGN.md (Feature-to-DNA Short Handoff Binding Protocol).

1. **Material Layer & Alignment Rail**: Which layer (P0 / P1 / P2 / P3)? Anchor trigger, shared inset rail (e.g., 12 DIP right edge), expansion direction, and overflow shrink order.
2. **Reused Primitives & Semantic Tokens**: `local_glass_surface` / `CONTROL_STATES` / `INPUT_FOCUS_WITHIN`; `paper`, `surface-recessed`, `muted-readable`, `glass-description`, `iris`, `ring`.
3. **Narrow & Short Window (335 DIP)**: Which fields stay visible, which compact into chips (preserving full accessible names), and minimum clearance from title bar / window controls.
4. **Key States**: Default, hover, selected (distinct from keyboard focus), empty state (>= 4.5:1), disabled (with reason), inline error (zero data loss), reduced transparency (1.5 DIP), high contrast.
5. **Focus, Keyboard & IME**: Initial focus, Arrow / Enter / Esc priority (IME composition first, then innermost popover), and exact focus return target on close.
6. **Native Verification Steps**: Fixed build SHA, DPI, light/dark + wide/335 DIP screenshots, accessibility tree check, unchanged-file byte check, plus unverified environments and open design decisions.
