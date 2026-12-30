---
name: examforge
description: End-to-end STEM course final-exam review workflow turning original lecture PDFs, review-session photos, multi-track lecture audio, classmate notes, and past-exam recall into verified deliverables: a restored review PPTX (plus companion read-only PDF for side-pane viewing), a plain academic DOCX summary, a minimal pure mock-exam PDF paired with a separate answer PDF, and a literal, metaphor-free, single-file offline interactive HTML study guide.
license: LicenseRef-MITNC-1.0
metadata:
  author: xiangshang2004
---

# ExamForge

A battle-tested workflow for converting messy university engineering course materials into accurate, exam-calibrated, print-ready and interactive review deliverables.

## When to Use

Use this skill when the user asks to:

- Organize a course directory and reconstruct the instructor's final review slide deck from classroom photos, recordings, and original chapter PDFs.
- Build a concise, plain academic exam-summary Word document (`.docx`) without generic AI styling.
- Generate a printable mock exam split into a clean question-only PDF and a separate answer PDF calibrated to lecture weighting and optional past-exam recall.
- Create a deeply detailed, literal, offline single-file interactive HTML study guide with process cross-sections, formulas, parameter tables, calculators, and self-test cloze boards.

## Non-Negotiable Principles

1. **Source authority hierarchy**:
   - Original course PDFs & verbatim instructor audio (front-row / stereo overrides back-row / mono on negations such as "会考" vs "不会考") > user-provided past-exam recall > classmate-compiled notes.
   - Never claim classmate-compiled drills represent "real exam wording" when public past papers do not exist.
   - Never modify, rename, or delete original user course materials.
2. **Hard exclusion isolation**:
   - Topics explicitly excluded in lecture audio (e.g., skipped formulas or unreviewed details) must NEVER enter mock-exam questions, calculation drills, or key-point lists.
   - Annotate per-topic exclusions on the corresponding topic slide/section footer rather than cluttering global rule pages.
3. **Literal engineering prose (zero casual metaphors)**:
   - Write crisp, textbook-accurate definitions, mechanisms, physical quantities, and parameter tables.
   - Do not inject folksy analogies or colloquial metaphors into study guides unless the user explicitly asks for them.
4. **Anti-AI document aesthetics**:
   - Summary `.docx`: plain serif/Songti body, thin-line or three-line tables, natural section numbering (`一、二、三`), no "Module / Heatmap / T0-T1 / Checklist / colored callout box" boilerplate.
   - Mock exam `.pdf`: minimal black-on-white question paper ONLY — separate answer PDF — no name/ID blanks, score tables, rule banners, dashed answer boxes, or redundant exam instructions unless requested.
5. **Traceability & errata transparency**:
   - Tag every major table, formula, and slide item with its source (`ChXX P.YY` or review slide `#NNN`).
   - Flag verified typos in original course PDFs explicitly (e.g., misprinted units or inverted numerator/denominator text) alongside the corrected expression.
6. **Side-pane preview ergonomics**:
   - Large `.pptx` decks do not render natively inside editor side panes and load slowly. Alongside `.pptx`, export a companion read-only `.pdf` preview (via LibreOffice headless or direct PDF assembly) so users can open both the **PDF slide deck** and the **offline `.html` study guide** side-by-side inside their editor or browser tabs to ask slide-referenced questions effortlessly.

## Six-Stage Workflow

### Stage 1: Archive & Triage Inputs

1. Create clean `NN_中文名/` subfolders for raw materials (slides, presentations, raw review photos/audio/video) without moving or altering original file contents.
2. Record an exam-scope manifest following [templates/exam-scope-manifest.example.json](templates/exam-scope-manifest.example.json): grading split, duration, sheet size, question types, lecture-time chapter weights, explicit exclusions, past-exam recall items, and source authority tiers.
3. Cross-check ambiguous negative phrases in back-row audio against any secondary high-bitrate/stereo track or video clip before locking exclusions.

### Stage 2: Reconstruct the Review Slide Deck (`.pptx`)

Follow [references/source-triage-and-deck.md](references/source-triage-and-deck.md):

1. Lock teacher footer numbers as continuous anchors (`T1..TN`) to detect unphotographed slides and audio-verified insertions.
2. Preserve **Slide 1** as the untouched original cover; insert **Slide 2** as a dedicated global exam-rules slide only.
3. Build full-bleed slides directly from original chapter PDFs (plus faithful custom recreations only for teacher-edited hybrid slides).
4. Place concise vector star badges on audio-emphasized slides and slim editable bottom note bars (`≤55 chars`), with **zero speaker notes**.
5. Run [scripts/verify_pptx_overlay.py](scripts/verify_pptx_overlay.py) to confirm zero source-content occlusion.
6. Export a companion `.pdf` copy (e.g., `soffice --headless --convert-to pdf`) for lightweight side-pane viewing alongside the `.html` guide.

### Stage 3: Build the Plain Academic Summary (`.docx`)

Follow [references/summary-docx-style.md](references/summary-docx-style.md):

- Use natural academic outline headings (`一、考试说明与重点章节`, `二、重点名词解释`, `三、简答题整理`, `四、计算与公式要点`, `五、工艺流程图要点`).
- Include all course worked examples verbatim (noting any original-slide typo inline), exact material/process tables, and explicit physical-quantity definitions.
- Use real Unicode subscripts/superscripts or native OMML — **zero raw `$` or LaTeX source**.
- Render via LibreOffice + `pdftoppm` and visually inspect key pages for clipping or garbled glyphs.

### Stage 4: Build Split Mock Exam & Answer PDFs

Follow [references/split-mock-exam-pdf.md](references/split-mock-exam-pdf.md):

- **Paper PDF**: pure black-on-white questions ONLY. Strip name/student-ID blanks, score grids, decorative sidebars, rule-reminder sentences, and dashed answer spaces.
- **Coverage**: incorporate 100% of user-provided past-exam recall items directly in the main paper (including ALL recalled diagram/flowchart questions — never relegate one to an appendix), plus balanced high-weight supplements if requested.
- **Terminology**: mix English abbreviations and Chinese terms with zero cross-question spoilers.
- **Answer PDF**: standalone clean document matching question numbering 1:1, with stacked native equations, physical-quantity explanations, crisp 300-DPI vector/SVG cross-section or network diagrams (using real mathematical subscripts), and scoring rubrics.

### Stage 5: Build the Offline Interactive HTML Study Guide

Follow [references/interactive-html-guide.md](references/interactive-html-guide.md):

- Single self-contained `.html` file working fully offline via `file://` (zero external CDN dependency) with automatic light/dark token fallback and manual theme switch, designed to sit cleanly beside the companion `.pdf` slide deck in an editor or browser side pane.
- Organize into fine-grained chapter topics with original `ChXX P.YY` citations, complete original tables, worked numerical steps, step-by-step SVG process diagrams, interactive parameter/waveform/network calculators, native MathML formulas, sticky scroll-spy nav + TOC dropdown, local progress checkboxes, and a filterable cloze self-test board.
- Maintain strictly literal, technical engineering prose with zero casual metaphors.

### Stage 6: Automated QA, Visual Spot-Check & Cleanup

Follow [references/qa-checklist.md](references/qa-checklist.md):

1. Run [scripts/audit_html.py](scripts/audit_html.py) (zero raw LaTeX, zero visible underscore subscripts, zero banned metaphors, zero excluded-topic leakage, `node --check` on every inline `<script>`).
2. Run [scripts/playwright_check.py](scripts/playwright_check.py) (click every interactive control, assert zero console/page errors, verify zero horizontal overflow on 1280 px desktop and 390 px mobile, capture screenshots for visual inspection).
3. Run [scripts/verify_pptx_overlay.py](scripts/verify_pptx_overlay.py) if `.pptx` was built/modified.
4. Remove temporary build directories and stale superseded drafts while keeping all original user inputs intact, and update the course `README.md` index with valid relative links.

## Repository Contents

- `SKILL.md` — Trigger and 6-stage workflow specification.
- `references/` — Detailed playbooks for each deliverable and QA gate.
- `scripts/` — Standalone reusable Python QA scripts (HTML audit, Playwright check, PPTX occlusion scan).
- `templates/` — Generic JSON exam-scope manifest example.
