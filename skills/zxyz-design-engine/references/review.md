# Review protocol
Score each dimension 0–4: 0 absent/broken; 1 substantial problems; 2 usable but inconsistent; 3 strong; 4 exceptional with evidence. Report individual scores with observations and screenshot references; weighted total is a human/agent judgment, not an automated metric. Mark unobserved dimensions N/A and do not report a total if any are N/A.

| Dimension | Weight | Evidence |
|---|---:|---|
| Visual hierarchy and composition | 25 | screenshots, primary action, focal point |
| Brand identity and craft | 20 | coherent concept, typography, materials |
| Usability and interaction | 20 | actual flow tests and state handling |
| Accessibility | 15 | keyboard, contrast, labels, reduced motion |
| Responsive layout | 10 | three viewport screenshots |
| Performance and motion | 10 | measured timings/observations, fallback |

Weighted total = sum(weight × score / 4). P0 = security, destructive or core task broken; P1 = blocked flow, overflow, inaccessible critical controls; P2 = visual refinement. Never ship P0/P1 knowingly without user approval. No claim of WCAG compliance or universal browser support without appropriate evidence.

## Local browser script
Install `playwright` with Python and `python -m playwright install chromium` if approved. Then run `python scripts/audit.py http://127.0.0.1:4173 --out ./artifacts/audit`. Optional `--browser-executable /path/to/chromium`. The script checks one page at three widths, captures viewport screenshots and reports basic heuristics. It does not exercise business flows or guarantee visual quality. Manually inspect screenshots and test critical paths, including keyboard navigation and reduced motion.
