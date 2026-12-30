# Source Triage & Review Deck (`.pptx`) Reconstruction

## 1. Source Authority Hierarchy

Rank every input file before summarizing or drafting exam items:

1. **Original chapter PDFs** — authoritative formulas, parameter tables, units, diagrams, and process sequences.
2. **Verbatim instructor audio (highest-clarity track wins)** — authoritative exam scope, chapter time weighting, verbal additions, and explicit exclusions. Always cross-check negation phrases (`会考` vs `不会考`, `不用看`) in back-row mono recordings against any front-row stereo clip or video segment.
3. **User-supplied past-exam recall** — highest-priority calibration for question topics, granularity, and drawing/calculation scope.
4. **Classmate-compiled notes / flashcards / decks** — useful ONLY for coverage cross-checking and spotting missed terms. Never label them "real exam wording" when public past papers do not exist.

Keep all original user directories and files byte-identical. Stage temporary build outputs inside a dot-prefixed scratch directory (e.g., `.ppt_build_tmp/`) and remove it once QA passes.

## 2. Continuous Footer-Anchor Alignment

Never rely solely on photographed slides; students routinely miss slides during fast flips.

1. Read the instructor's printed slide number (footer) from every clear classroom photo as an anchor `T_k`.
2. Verify every gap (`T_{k+1} - T_k > 1`) against:
   - the original chapter PDF sequence, and
   - the exact audio timestamp between the two anchors.
3. Insert unphotographed slides only when corroborated by anchor gap + PDF continuity + audio context. Do NOT blindly merge untaught PDF pages.
4. Recreate teacher-edited hybrid slides (e.g., text copied from one slide + diagram from another) faithfully as custom slides instead of dropping half the content.

## 3. Slide Deck Layout Rules

- **Slide 1 (Cover):** 100% pure original instructor cover. Do NOT paste exam-rule banners onto Slide 1.
- **Slide 2 (Global Exam-Rules Page):** Dedicated divider page summarizing global rules only (grading split, time limit, page count, weighting principle, general question-type rules, general exclusion principle). Keep per-topic exclusions OFF Slide 2.
- **Slide 3+ (Review Slides):**
  - Full-bleed native aspect ratio (e.g., `10.0" × 7.5"` for 4:3, zero white side margins).
  - Do NOT rely on `soffice --infilter="impress_pdf_import" --convert-to pptx` for complex Chinese/formula decks; it breaks fonts, tables, radicals, and explodes shapes. Insert clean high-DPI renders or native shapes from original PDFs directly.
  - Mark audio-emphasized key slides with a crisp native vector 5-point star badge (`MSO_SHAPE.STAR_5_POINT`), not a pixelated emoji.
  - Put concise small-font bottom notes (`≤ 55 chars`) on the slide footer bar. Put per-topic exclusions (e.g., skipped sub-formulas or unreviewed minor details) ONLY on the corresponding topic slide's footer.
  - **Zero speaker notes** unless the user explicitly asks for them.
  - Check overlay rectangles line-by-line against original PDF text/image bounding boxes; never apply a blind fixed-height mask across every slide.
  - **Side-pane companion PDF:** Export a read-only `.pdf` copy of the finished `.pptx` (e.g., `soffice --headless --convert-to pdf`) so users can open it natively in an editor/IDE side pane alongside the interactive `.html` study guide and reference exact slide numbers while studying.
