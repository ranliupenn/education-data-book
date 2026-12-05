# Shared helpers are explicit rather than automatically attaching packages.
# Chapter examples load the packages that readers need to see.
book_check_root <- function() {
  if (!file.exists("_quarto.yml")) stop("Open the book project and run from its root.")
  invisible(TRUE)
}
