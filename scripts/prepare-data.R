# Rebuild or verify first-plausible-value teaching columns from local inputs.
# All other columns are frozen course-prepared covariates.
source("scripts/helpers.R")
book_check_root()
args <- commandArgs(trailingOnly = TRUE)
check_only <- "--check" %in% args
original <- read.csv("data/pisa/pisa-2015-selected.csv", check.names = FALSE)
stopifnot(!anyDuplicated(original$cntstuid))
paths <- file.path("data/pisa", c("pisa-visualization.csv", "pisa-testing.csv",
                                 "pisa-models.csv", "pisa-model-plots.csv"))
for (path in paths) {
  x <- read.csv(path, check.names = FALSE)
  pos <- match(x$cntstuid, original$cntstuid)
  stopifnot(!anyNA(pos))
  math <- original$pv1math[pos]
  science <- original$pv1scie[pos]
  if (check_only) {
    stopifnot(isTRUE(all.equal(x$math_example, math)),
              isTRUE(all.equal(x$science_example, science)))
  } else {
    x$math_example <- math
    x$science_example <- science
    write.csv(x, path, row.names = FALSE, na = "NA")
  }
  cat(if (check_only) "Verified" else "Prepared", path, "\n")
}
if (!check_only) {
  cat("CSV serialization may change checksums; manifest hashes must match the saved files.\n")
}
