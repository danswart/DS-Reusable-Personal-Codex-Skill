ds_apply_flextable_defaults <- function() {
  if (!requireNamespace("flextable", quietly = TRUE)) stop("Package 'flextable' is required.")
  flextable::set_flextable_defaults(
    font.size = 14, font.family = "Cabin", font.color = "black",
    table.layout = "fixed", border.color = "darkgray",
    padding.top = 3, padding.bottom = 3, padding.left = 4, padding.right = 4,
    line_spacing = 1.3, digits = 2, decimal.mark = ".", big.mark = " ",
    na_str = "<na>", theme_fun = base::identity,
    post_process_html = identity, post_process_docx = identity)
}

ds_style_flextable <- function(ft, title = NULL) {
  if (!requireNamespace("flextable", quietly = TRUE)) stop("Package 'flextable' is required.")
  if (!is.null(title)) {
    ft <- flextable::add_header_lines(ft, values = title)
    ft <- flextable::color(ft, i = 1, part = "header", color = "blue")
    ft <- flextable::italic(ft, i = 1, part = "header")
    ft <- flextable::align(ft, i = 1, part = "header", align = "left")
    ft <- flextable::fontsize(ft, i = 1, part = "header", size = 12)
    ft <- flextable::bg(ft, i = 1, part = "header", bg = "white")
    ft <- flextable::bg(ft, i = 2, part = "header", bg = "palegreen")
  } else ft <- flextable::bg(ft, i = 1, part = "header", bg = "palegreen")
  flextable::autofit(ft)
}

ds_apply_ggplot_theme <- function() {
  if (!requireNamespace("ggplot2", quietly = TRUE) || !requireNamespace("ggtext", quietly = TRUE)) stop("Packages 'ggplot2' and 'ggtext' are required.")
  ggplot2::theme_set(ggplot2::theme_minimal(base_size = 20) + ggplot2::theme(
    plot.title.position = "plot",
    plot.title = ggtext::element_textbox_simple(family = "Cabin", face = "bold", color = "darkgreen", size = 28, fill = "yellow", lineheight = .9, padding = ggplot2::margin(5.5, 5.5, 0, 5.5), margin = ggplot2::margin(0, 0, 5.5, 0)),
    plot.subtitle = ggtext::element_textbox_simple(family = "Cabin", face = "bold", color = "darkgreen", size = 22, fill = "yellow", lineheight = .9, padding = ggplot2::margin(5.5, 5.5, 5.5, 5.5), margin = ggplot2::margin(0, 0, 5.5, 0)),
    plot.caption = ggtext::element_markdown(family = "Cabin", size = 18, hjust = 1, color = "darkblue", face = "italic", fill = "yellow", lineheight = 1),
    axis.text.x = ggtext::element_markdown(family = "Cabin", face = "bold", color = "blue", size = 18, angle = 45, hjust = 1),
    axis.title.x = ggtext::element_markdown(family = "Cabin", face = "bold", color = "blue", size = 18),
    axis.text.y = ggtext::element_markdown(family = "Cabin", face = "bold", color = "blue", size = 18, angle = 45, hjust = 1),
    axis.title.y = ggtext::element_markdown(family = "Cabin", face = "bold", color = "blue", size = 12),
    strip.text = ggtext::element_markdown(family = "Cabin", color = "black", size = 18, face = "italic", margin = ggplot2::margin(2, 0, .5, 0, "lines")),
    axis.text = ggtext::element_markdown(family = "Cabin", color = "black"),
    panel.background = ggplot2::element_rect(fill = "white", color = NA), plot.background = ggplot2::element_rect(fill = "white", color = NA),
    legend.position = "none", panel.spacing.x = grid::unit(1.5, "cm"), panel.spacing.y = grid::unit(1.5, "cm"), plot.margin = ggplot2::margin(20, 20, 20, 20, "pt")))
}
