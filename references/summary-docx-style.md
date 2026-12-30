# Plain Academic Summary (`.docx`) Specification

Goal: produce a printable, textbook-style lecture handout that reads like a careful graduate TA's notes rather than an AI cheat sheet.

## 1. Patterns to Avoid

- Marketing taglines or meta-headers (`考前一份读完，一份背完`, `依据：……权重`).
- Game-tier or product-doc labels (`模块 1–6`, `热力表`, `T0 必拿 / T1 最高`, `速背卡`, `手绘卡`, `答题四步`, `考前自查清单 □`).
- Large `1×1` colored callout/warning boxes everywhere.
- Excessive `——` em-dashes, bullet confetti, or cross-reference breadcrumbs (`见 2.5`) inside standalone definitions.
- Raw Markdown markers (`**`), raw `$` delimiters, `_{`, `^{`, or `\frac`.

## 2. Recommended Structure

Use plain, natural Chinese academic numbering:

1. `一、考试说明与重点章节` — Short plain-text paragraphs for grading, duration, format, question-type rules, and one concise `不考内容` paragraph; followed by a plain three-line table (`章节 | 重要程度（重点/次重点/了解） | 主要考点`).
2. `二、重点名词解释` — Clean three-line table (`名词 | 中文/全称 | 解释`), keeping full self-contained 1–2 sentence definitions (meaning + characteristics/principle/function, never bare literal translation).
3. `三、简答题整理` — Split into `3.1 重点简答（往年常考）` and `3.2 各章补充要点`, using numbered points `（1）（2）（3）` in direct declarative sentences close to textbook phrasing.
4. `四、计算与公式要点` — Plain indented lines (no colored boxes): formula first, then `其中：……` explaining every physical quantity and unit, then verbatim course worked examples (explicitly noting any typo in the original slide).
5. `五、工艺流程图要点` — Plain three-line tables per flowchart (`步 | 工序 | 剖面画法要点 | 关键材料 | 作用`).

## 3. Typography

- Paper size: A4, balanced margins (e.g., 2.0–2.2 cm), line spacing 1.15–1.25.
- Body: clean Songti / serif (or Noto Serif CJK / SimSun); headings: clean Heiti with a thin underline or muted dark-slate accent.
- Subscripts/superscripts: real Word run `subscript`/`superscript` or Unicode characters (`₁₂₃²³⁴⁻`), verified visually via LibreOffice PDF export + `pdftoppm`.
