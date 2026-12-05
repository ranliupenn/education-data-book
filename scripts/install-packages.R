# Run once from the project root. The book never calls this during rendering.
packages <- c("knitr", "rmarkdown", "dplyr", "tidyr", "readr", "tidyverse",
  "haven", "labelled", "kableExtra", "moments", "psych", "ggpubr", "ggridges",
  "broom", "Hmisc", "corrplot", "GGally", "gtsummary", "gt", "stargazer",
  "jtools", "huxtable", "sjPlot", "fixest", "AER", "MASS", "brant", "nnet",
  "broom.mixed")
missing <- setdiff(packages, rownames(installed.packages()))
if (length(missing)) install.packages(missing, repos = "https://cloud.r-project.org")
cat("Required packages are available. Optional API packages: rscorecard, tidycensus, WDI.\n")
