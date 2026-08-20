ds_quarto_setup <- function(features = character(), seed = 123L) {
  options(scipen = 999)
  set.seed(seed)
  if ("dt" %in% features) options(DT.options = list(dom = "pBlfrti"))
  if ("shiny" %in% features) options(shiny.maxRequestSize = 50 * 1024^2)
  if ("tigris" %in% features) options(tigris_use_cache = TRUE)
  input <- knitr::current_input()
  file_name <- if (!is.null(input) && nzchar(input)) basename(input) else "interactive_session.qmd"
  file_stem <- tools::file_path_sans_ext(file_name)
  invisible(list(file_name = file_name, file_stem = file_stem))
}
