# Rscript scripts/render-book.R [--fresh]
source("scripts/helpers.R")
book_check_root()
args <- commandArgs(trailingOnly = TRUE)
if ("--fresh" %in% args && dir.exists("_freeze")) {
  unlink("_freeze", recursive = TRUE)
}
quarto <- Sys.which("quarto")
if (!nzchar(quarto)) stop("Quarto is not available on PATH.")
status <- system2(quarto, "render")
quit(status = status)
