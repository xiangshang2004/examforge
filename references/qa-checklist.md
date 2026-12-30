# Final QA & Verification Checklist

Run these bounded checks after building deliverables and before removing temporary artifacts.

## 1. Review PPTX (`scripts/verify_pptx_overlay.py`)

- [ ] Slide count matches anchor-locked `T1..TN` plus `exam_rules` slide.
- [ ] All slides are full-bleed at target aspect ratio (zero unintended side margins).
- [ ] Slide 1 is the untouched original cover; Slide 2 has global rules only.
- [ ] Vector star badges match emphasized slide list; speaker notes count = 0.
- [ ] Line-level non-occlusion scan passes against source PDF bounding boxes.
- [ ] LibreOffice conversion renders cleanly without errors.

## 2. Plain Summary DOCX

- [ ] Zero raw `$`, `_{`, `^{`, `\frac`, or `**`.
- [ ] Zero AI-template wording (`模块`, `热力表`, `T0`, `T1`, `速背`, `手绘卡`, `四步`, `自查`, `□`).
- [ ] Excluded topics appear ONLY in the explicit `不考内容` statement.
- [ ] Rendered PDF pages inspected visually (no clipped tables, no garbled glyphs, no orphaned headings).

## 3. Split Mock Exam & Answer PDFs

- [ ] Pure exam PDF contains NO name/ID blanks, score grids, rule-reminder sentences, dashed boxes, or `【补充】` labels.
- [ ] 100% of user-provided past-exam recall points appear directly in the main paper (including ALL diagram/flowchart items).
- [ ] Terminology questions mix English & Chinese with zero cross-question spoilers.
- [ ] Every calculation answer is independently recomputed and matches the answer PDF.
- [ ] Zero raw LaTeX, zero raw underscore labels inside figures, zero excluded topics, visually inspected page-by-page.

## 4. Offline Interactive HTML (`scripts/audit_html.py` + `scripts/playwright_check.py`)

- [ ] `audit_html.py` reports: 0 raw LaTeX hits, 0 visible underscore tokens, 0 banned metaphor hits, 0 unintended excluded-topic leaks, and `node --check` PASS on every inline `<script>`.
- [ ] `playwright_check.py` reports: 0 console errors, 0 page errors, desktop `1280×900` overflow `False`, mobile `390×844` overflow `False`, all interactive buttons clicked without failure.
- [ ] Light and dark mode screenshots inspected visually (no SVG text overlap, clean subscript alignment, readable contrast).

## 5. Directory Hygiene

- [ ] Original user course directories and reference files remain unmodified.
- [ ] Temporary build folders (`.ppt_build_tmp/`, preview renders outside scratch) and superseded draft files are deleted.
- [ ] Course `README.md` indexes all final deliverables with working relative links.
