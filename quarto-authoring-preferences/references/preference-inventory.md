# Preference inventory

The six supplied support files dated 2026-07-15 are preserved byte-for-byte under `assets/project-support/`. Their checksums are recorded in `source-manifest.json`.

## Universal

- Preserve document metadata and content; default new work to Dan Swart, CPA (ret), today's long-form date, source editor mode, visible code, hidden messages/warnings, and seed 123.
- Use `options(scipen = 999)` and robust current-input filename discovery.
- Keep 13-by-8 figures for wide longitudinal and analytical graphics.

## Deliberate adaptations

- Use standard `author` metadata in generated templates while retaining the original `authors` preset here as historical input.
- Load CSS once through YAML rather than both YAML and `header.html`.
- Execute the preserved backlink script with a managed loader rather than the commented original script tag.
- Use `toc-location: right` to express the original floating TOC intent.
- Run cache refresh operationally when requested rather than storing the questionable `quarto: render: cache-refresh` nesting.
- Keep Typst figure generation at 13 by 8 and constrain it at layout time.

## Preserved concerns

- `options(device = "RStudioGD")` is RStudio-specific and unsafe headlessly. Use only under an explicit interactive RStudio guard.
- `swart.css` includes recoverable CSS defects and broad/duplicate selectors. Preserve it verbatim; do not silently repair it.
- Tachyons and R color utilities overlap other selectors. Preserve stylesheet ordering.
- External fonts require network access for HTML, while Typst needs Cabin installed locally.
- The RevealJS logo `img/red-cross-640-435.png` and `R/download_button_helpers.R` were referenced but not supplied.
- The original backlink JavaScript may miss multi-key citations and should not be rewritten without explicit approval.

## Original setup details retained as recipes

- DT DOM option: `pBlfrti`.
- Shiny maximum upload: 50 MB.
- tigris cache enabled.
- Flextable defaults and `ds_style_flextable()` appearance are implemented in `quarto_styling.R`.
- The ggplot2/ggtext theme is implemented in `quarto_styling.R` with the supplied typography, colors, dimensions, margins, and hidden legend.
- Filename disclosure remains optional for workbooks and review copies rather than automatic in polished output.
