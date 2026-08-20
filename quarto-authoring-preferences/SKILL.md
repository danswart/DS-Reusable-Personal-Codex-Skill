---
name: quarto-authoring-preferences
description: Create, substantially revise, standardize, synchronize, render, or validate Dan Swart's QMD documents and Quarto projects using his established authoring preferences and exact support assets. Use for standalone QMD files, HTML reports, code-along workbooks, tutorials, analytical reports, RevealJS presentations, Typst or print documents, multi-document Quarto projects, and projects using DT, Shiny, ggplot2, ggtext, flextable, tigris, mapping, mapview, survey, srvyr, citations, or download buttons.
---

# Quarto Authoring Preferences

Preserve the user's document-specific content and apply the smallest relevant preference profile.

## Workflow

1. Classify the deliverable as `standalone-html`, `html-report`, `code-along`, `analytical-report`, `revealjs`, `typst`, `multi-html`, or `shiny`.
2. Read [references/preference-inventory.md](references/preference-inventory.md) before changing YAML, setup, styling, or support assets.
3. Read [references/format-preferences.md](references/format-preferences.md) for HTML, RevealJS, Typst, print, or legacy xaringan work.
4. Read [references/feature-preferences.md](references/feature-preferences.md) when feature-specific packages or code are present.
5. For a new deliverable, run `python3 scripts/create_quarto_project.py --target PATH --variant VARIANT --title TITLE`. Never overwrite a nonempty target.
6. For an existing managed project, run `python3 scripts/sync_quarto_project.py --target PATH`. Never replace a locally modified managed file; inspect conflict candidates and preserve project changes.
7. Run `python3 scripts/validate_quarto_project.py --target PATH`, adding `--render` when local dependencies permit.
8. Report the selected variant, applied universal/format/feature preferences, missing dependencies, render result, and all conflicts.

## Guardrails

- Treat `assets/project-support/html/` and `assets/project-support/xaringan/` as authoritative byte-preserved source assets.
- Use project-relative paths only. Preserve document metadata, content, analytical requirements, and project-specific YAML.
- Never embed credentials. Document environment-variable names without reading or recording their values.
- Keep 13-by-8 figures as the longitudinal/analytical default. For Typst, constrain display width to the printable text area instead of reducing source dimensions.
- Apply HTML CSS and JavaScript only to HTML-family output. Do not attach xaringan CSS to RevealJS.
- Apply DT, Shiny, tigris, ggplot2/ggtext, and flextable setup only when requested or detected.
- Do not enable `RStudioGD` in headless execution. Retain it only as a guarded interactive recipe.
- Do not invent a missing logo or download helper. Report it and continue only when output remains valid.

## Managed files

Use `.codex-quarto-preferences.json` as the ownership manifest. Compare each project file checksum with its recorded installed checksum before synchronization. Update unchanged files; write new upstream content to `FILE.codex-new` when the project copy is locally modified or untracked. Never silently adopt or overwrite files.
