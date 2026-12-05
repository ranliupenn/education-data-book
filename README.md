# Education Data Analysis with R

A practical guide by Ran Liu to preparing, exploring, modeling, and communicating secondary education data. The examples and exercises grew out of the coding labs for Applied Quantitative Education Research at the University of Wisconsin-Madison.

[Read the online book](https://ranliupenn.github.io/education-data-book/)

## Use the examples

1. Download or clone this repository and open `EducationDataBook.Rproj` in RStudio.
2. Read the [data access instructions](data/README.md). The World Bank panel is included; PISA and SEDA examples require authorized local copies of the prepared teaching files.
3. Install the packages once by running `source("scripts/install-packages.R")` in the R Console.
4. Open a chapter in `chapters/` and run its worked examples in order.

The online book can be read without installing R or downloading data. Exercises are completed in your own R session. The website displays results produced when the book was built.

## Render a local copy

From the project Terminal, run `quarto preview` for a local preview or `quarto render` to create `_book/index.html`. Rendering the complete book requires the data files used by its chapters. The build uses local inputs and does not install packages or query live APIs.

After changing data or dependencies, run `Rscript scripts/render-book.R --fresh` to recompute every chapter. Optional API requests and file exports are shown as commands to run manually.

## Project files

| Location | Contents |
|---|---|
| `index.qmd` | Introduction and routes through the book. |
| `chapters/` | Worked examples, explanations, and exercises. |
| `appendices/` | Dataset definitions and PISA research guidance. |
| `data/` | Access instructions, file checksums, and the World Bank panel. |
| `scripts/` | Package setup, data preparation, rendering, and checks. |
| `assets/` | Shared styles. |
| `docs/software-versions.csv` | Package versions used for the examples. |
| `outputs/` | A place for your exported practice tables and figures. |
| `_book/` | Generated website files. Edit the chapter sources to change the book. |

## Check a local build

With the required local data and rendered pages available, run:

```bash
python3 scripts/check-project.py
Rscript scripts/prepare-data.R --check
```

The first command checks input hashes, chapter links, generated resources, and figure alternatives. The second checks the single-plausible-value teaching columns against the selected student source by ID.

## Interpreting and reusing the examples

PISA achievement examples use a single plausible value to teach programming and model interpretation. For population research, follow the [PISA analysis guide](appendices/pisa-analysis.qmd), including the survey design and combined plausible-value uncertainty. Data files retain their providers' access, attribution, and reuse conditions; see [data access instructions](data/README.md).
