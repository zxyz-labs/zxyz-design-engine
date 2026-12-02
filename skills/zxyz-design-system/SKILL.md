---
name: zxyz-design-system
description: "Create a practical DESIGN.md and semantic design tokens for responsive accessible web interfaces."
license: MIT
metadata:
  author: ZXYZ Labs
  version: "0.1.0"
---
# 设计系统与令牌


1. Inventory existing tokens, framework and components; reuse stable conventions unless a redesign is requested.
2. Define surface, text, muted text, accent, focus, border and semantic state colors; specify light/dark only if required. Check WCAG AA contrast for actual foreground/background pairs.
3. Specify type scale, CJK fallback, spacing scale, grid, max width, radii, elevation, motion and breakpoints. Use semantic CSS variables instead of hard-coded colors scattered through components.
4. Specify button, input, menu, table, dialog and navigation states (hover, focus-visible, disabled, pending, error). Include responsive and reduced-motion behavior.
5. Deliver DESIGN.md plus tokens.css or project-native token mapping. Do not introduce a second design system into an existing project unnecessarily.

See `references/checklist.md` for local acceptance criteria.
