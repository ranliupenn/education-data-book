# Data for the exercises

The examples use selected PISA 2015 student and school records, SEDA county data, and a World Bank country panel. `manifest.json` lists the expected teaching filenames, SHA-256 checksums, and variable preparation details.

## Getting the required files

The World Bank snapshot is included in the repository. PISA and SEDA teaching extracts are not distributed with the book. To execute those examples, you need authorized copies of the prepared files listed in the data guide. Downloading a full provider dataset alone does not reproduce every selection and recoding used in these teaching extracts.

Place each authorized file at the project-relative path listed in `manifest.json`. Keep the filenames and folder structure unchanged. You can read the online chapters, code, and generated results without downloading any data.

## PISA

Source: Programme for International Student Assessment (PISA), Organisation for Economic Co-operation and Development (OECD), Paris. The examples use selected PISA 2015 records with prepared teaching variables.

- [PISA 2015 data, questionnaires, and codebooks](https://www.oecd.org/en/data/datasets/pisa-2015-database.html)
- [PISA public-use access terms](https://survey.oecd.org/index.php?lang=en&r=survey/index&sid=197663)

Obtain data through OECD and follow the terms attached to your access. PISA extracts are not available as downloads from this book. `math_example` and `science_example` contain first plausible values matched by student ID; they are coding examples, not observed individual test scores or complete PISA population analyses.

The belonging variables are course-prepared categorical outcomes with generic level labels. The teaching file does not identify an original questionnaire item or establish a validated scale. See the book's data guide before interpreting them.

## SEDA

Source: Stanford Education Data Archive (SEDA), Educational Opportunity Project at Stanford University. The examples use county files from versions 3.0 and 4.0.

- [Data access and use agreement](https://edopportunity.org/opportunity/data/)
- [Version-specific files, documentation, and recommended citations](https://edopportunity.org/opportunity/data/downloads/)

Obtain an authorized copy through Stanford. Its agreement requires explicit permission to republish data files, including partial files. To reproduce these examples, use the versions identified in the manifest and save the required inputs under the listed teaching filenames. Newer releases can yield different results.

## World Development Indicators

Source: World Bank, World Development Indicators (WDI).

- [Dataset and license](https://datacatalog.worldbank.org/search/dataset/0037712/world-development-indicators)
- [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)
- [World Bank licensing terms](https://datacatalog.worldbank.org/public-licenses)

The included `wdi/country-panel-2000-2018.csv` is a teaching snapshot with renamed columns for GDP per capita and primary-enrollment gender parity. The World Bank catalog identifies WDI as CC BY 4.0. Retain source credit and identify modifications when sharing it. This snapshot covers 2000 through 2018; its original download date was not recorded, and current provider data can differ.
