# Feature preferences

Activate only features present in the request or detected in code/package calls.

| Feature | Treatment |
|---|---|
| DT | Pass `dt` to `ds_quarto_setup()` and retain responsive DataTables CSS; HTML only. |
| Shiny | Pass `shiny`; set upload maximum to 50 MB. Prefer non-embedded resources. |
| tigris | Pass `tigris`; enable its cache. Do not assume cached data exists. |
| mapview | Treat as an HTML widget/mapping feature; add no invented defaults. |
| survey/srvyr | Preserve as a detection category; no supplied defaults exist. |
| ggplot2/ggtext | Source `quarto_styling.R` and call `ds_apply_ggplot_theme()` only when both packages are required. |
| flextable | Source `quarto_styling.R`; call `ds_apply_flextable_defaults()` and use `ds_style_flextable()` when relevant. |
| citations | Enable bibliography processing as needed; enable backlink JavaScript only for HTML. |
| download buttons | Do not source a helper until `R/download_button_helpers.R` is supplied. Helpers must no-op outside HTML. |

Credential-bearing features must use named environment variables. Never inspect, copy, print, or store their values.
