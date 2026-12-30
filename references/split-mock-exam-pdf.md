# Split Mock Exam & Standalone Answer PDF Specification

Produce **two separate PDFs** whenever the user wants a printable exam paper without clutter:

1. `<课程名>_模拟题.pdf` — Pure question paper.
2. `<课程名>_模拟题答案.pdf` — Standalone reference answers & diagrams.

## 1. Pure Exam Paper Rules

- **Minimal black-on-white academic typography.** Header contains at most 2 lines:
  - Title: `《<课程名>》期末模拟试卷`
  - Metadata: `考试时长：XXX 分钟 ｜ 满分：XXX 分 ｜ 闭卷`
- **Do NOT include** (unless explicitly requested):
  - `姓名 / 学号 / 班级` blank lines or score grids.
  - Colored rule-reminder callout boxes or verbose exam-instruction sentences (e.g., long formula reminders, grading rules, or drawing-tool prompts).
  - Decorative colored vertical bars beside section headers.
  - Oversized empty tables around short terms.
  - Dashed blank answer/drawing boxes or gray hint text inside blanks.
  - Labels like `【补充】` on added high-weight questions.
- **Terminology questions:** Mix English abbreviations and Chinese terms (e.g., 4 EN + 4 CN alternating) and avoid duplicating a term as the main subject of another question on the same page.
- **Recalled exam coverage:** Place **100%** of user-provided past-exam recall points directly inside the main exam body (including ALL recalled flowchart/diagram questions — never hide one in an appendix). If total points exceed a standard 100-point paper to fit every recalled item plus supplements, raise the nominal total cleanly (e.g., 120 points) rather than dropping items.
- **Closed-book integrity:** Do not spoil flowchart steps or layer names inside the question stem.
- **Difficulty calibration:** Keep numbers hand-calculation-friendly and aligned with course worked examples (e.g., simple integer/clean decimal arithmetic, single core concept per short-answer item, zero excluded topics).

## 2. Standalone Answer PDF Rules

- Title: `《<课程名>》期末模拟试卷参考答案` — clean grayscale/slate academic style, zero hype subtitles (`满分标准参考答案`, `Part B`, `Part C`).
- Match question numbering 1:1 with the exam paper (`一、1..N`, `二、1..N`, `三、1..N`, `四、1..N`).
- Every calculation step shows:
  1. stacked native equation (OMML / LaTeX-compiled PDF),
  2. physical meaning and unit of every symbol,
  3. step-by-step substitution and boxed/bold final value with units.
- Diagrams (300-DPI vector/matplotlib/SVG) MUST use real mathematical subscripts (`x_max` rendered properly as subscript `max`, never raw underscore strings).
- Include concise scoring checkpoints after each question.
- Recompute every single numerical answer independently via script before shipping.
