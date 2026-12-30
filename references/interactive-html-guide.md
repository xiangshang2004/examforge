# Literal Engineering Interactive HTML Study Guide Specification

Produce a **single self-contained `.html` file** that works offline via `file://` in any modern browser.

## 1. Prose & Technical-Depth Standards

- **Zero casual metaphors or folksy analogies.** Do NOT replace precise physical mechanisms with colloquial stories, everyday-object comparisons, or slang. Explain mechanisms literally using physical quantities, boundary conditions, material properties, and governing equations.
- **Depth parity with textbook chapters:** Split dense chapters into focused topics (typically 12–18 topics for a full semester course). Each dense topic should include:
  - Exact source citation (`ChXX P.YY`, review slide range, or audio timestamp range).
  - Exact course definitions and key question prompts.
  - Authentic parameter/property/process tables transcribed directly from original slides (plus explicit notes on original-slide typos).
  - Step-by-step worked numerical examples matching the course examples.
  - Clear visual separation of explicitly excluded topics (`不考红线`).

## 2. Interactive & UI Requirements

- **Zero external CDN dependency:** Inline all CSS and JS; include light/dark CSS custom-property palettes that respect host theming when embedded and fall back gracefully to `prefers-color-scheme` + a manual toggle button.
- **Navigation:** Sticky header with chapter pills, scroll-spy active highlighting, collapsible full-TOC dropdown, global cloze toggle, and `localStorage`-persisted topic completion checkboxes + progress bar.
- **Math:** Native MathML (`<math>` / `<msub>` / `<mfrac>` / `<msqrt>`) with proper serif math font fallback — **zero raw `$` or LaTeX source**.
- **Interactive SVGs:**
  - Process flows (step buttons + prev/next + optional autoplay + synchronized highlighted step table).
  - Architecture/hierarchy highlighters.
  - Real-time physical/mathematical calculators (e.g., parameter sliders, network/equivalent-circuit solvers, frequency/step-response curves, phase-boundary readouts).
  - Wrap inline `<sub>`/`<sup>` inside `<label>` elements using a `<span>` when the label uses `display: inline-flex`, so subscripts do not become detached flex items.
  - Inside SVG `<text>`, use `<tspan dy="2.5" font-size="...">` for subscripts — never raw underscores like `x_max` or `f_0`.
- **Self-test cloze board:** Dedicated filterable terminology table (`All` vs `High-frequency`) with one-click mask/reveal-all and individual click-to-reveal spans.
- **Responsive design & side-pane layout:** Ensure `min-width: 0; max-width: 100%` on grid children, `.tbl-wrap` / `.svg-wrap` with `overflow-x: auto`, and zero document-level horizontal overflow on desktop (`1280×900`), narrow IDE side panes, and mobile (`390×844`) viewports so the HTML guide remains readable side-by-side next to a PDF slide deck.
