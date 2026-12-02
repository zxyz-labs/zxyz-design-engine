---
name: zxyz-visual-review
description: "Audit rendered pages, capture screenshots, identify visual and functional defects and verify fixes."
license: MIT
metadata:
  author: ZXYZ Labs
  version: "0.1.0"
---
# 浏览器视觉验收


1. Start the existing local app via its documented script. If no browser is available, state the blocker and perform code review only; never fabricate screenshots.
2. Capture 1440x900, 768x1024, 390x844 at minimum; test keyboard, menus, forms and critical workflows. Capture the same viewport before/after redesign when possible.
3. Separate deterministic checks (overflow, broken images, console errors, accessible names) from visual judgment (hierarchy, contrast, density, originality, motion). Inspect screenshot pixels, not only the DOM.
4. Use the scoring rubric in references; fix P0/P1 first. Record file changes and concrete evidence. Run the same checks again. Do not claim WCAG compliance solely from automated checks.
5. Deliver review-report.md, screenshots and unresolved issues. If no screenshot could be inspected, mark visual score unverified.

See `references/checklist.md` for local acceptance criteria.
