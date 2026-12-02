---
name: zxyz-motion-engineering
description: "Design purposeful animation, microinteractions and optional WebGL for premium technology websites."
license: MIT
metadata:
  author: ZXYZ Labs
  version: "0.1.0"
---
# 高级动效与空间视觉


1. Decide what motion communicates: feedback, continuity, hierarchy or storytelling. If none, keep static.
2. Prefer CSS transforms and opacity for microinteractions, 120-220ms as a starting range. Use Motion/GSAP for coordinated timelines only when warranted; avoid introducing both by default.
3. For WebGL/Three.js use one scene, bounded device pixel ratio, lazy initialization, pause on invisibility and release resources on unmount. Provide a static fallback when GPU or context is unavailable.
4. Respect prefers-reduced-motion, avoid scroll hijacking and flashing, never conceal critical content until animation completes. Mobile may need simpler scenes.
5. Define an animation map (trigger, duration, easing, purpose, fallback), then test on a real browser. Report measured metrics separately from targets.

See `references/checklist.md` for local acceptance criteria.
