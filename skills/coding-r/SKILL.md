---
name: coding-r
description: Write, debug, review, or test R scripts, packages, and analyses. Use for R code and R tools such as dplyr, data.table, ggplot2, and testthat.
---

1. Check the project's R version, dependencies, and conventions in files such as `DESCRIPTION` or `renv.lock`. Reuse its base R, tidyverse, or data.table idioms. Use meaningful names and English comments for assumptions that the code alone cannot convey.
2. Make scripts runnable in a fresh session. Load required packages explicitly or qualify calls with `pkg::fun()`. Pass inputs into functions and return results explicitly. Keep file paths configurable, use `file.path()`, and avoid relying on an interactive working directory, global objects, or a saved workspace.
   - For file inputs, set the path explicitly in the settings near the top of the script and pass it to the reader. Use the user's path when supplied. Otherwise show an editable example relative to the project root, such as `input_file <- file.path("data", "raw.csv")`. Replace `file.choose()` and other interactive file pickers with explicit paths when revising R code.
   - For file outputs, set `out_path` independently in the same settings. Use the user's output directory when supplied or show an editable path such as `out_path <- "output"`. Replace defaults derived from the input, including `dirname(input_file)`. Build each output filename with `file.path(out_path, filename)`.
3. Check input classes and lengths. Preserve leading zeros in identifiers and levels in factors. Convert a factor via its labels when the numeric values of those labels are intended. Use `is.na()` to detect missing values. Define how missing values affect denominators and distinguish an all-missing group from a true zero when the analysis requires it.
4. For joins, check key uniqueness, expected cardinality, unmatched keys, and row counts. For grouped summaries, specify the grouping unit and check which groups remain afterward. With data.table, use `copy()` before by-reference changes when the input must be preserved. For random procedures, set and report the seed when reproducibility is required.
5. Verify the normal entry point in the project environment. For a standalone script, try `Rscript --vanilla path/to/script.R` with its inputs and any required project bootstrap. For a package, use its existing testthat or package checks. Check the resulting values, classes, dimensions, and any exported files. Report the command and outcome.

## Numbered section comments in R scripts

Use one leading `#` per numeric component of a section number. Put the matching [section marker](../../core/output-format.md#section-markers) between the number and the title. For example, write `# 17. 🟥1️⃣ Inspect results`, `## 17.1. 🟩2️⃣ Original rules`, and `### 17.1.1. 🟨3️⃣ Application counts`. A sibling such as `17.2.` uses `##` and 🟩2️⃣ again. End top-level headings with `====` and nested headings with `----` (extend either divider as needed). Ordinary explanatory comments use a single `#` and no divider.

Group substantial scripts by task. Number the sections actually used and write titles and comments in English unless the user requests another language.

## Scoped review in a fresh session

For a review of one stage, start from the supplied vector or table and include its necessary constants, approved rules, helpers, and package calls. Use objects from a previous session only for an explicitly requested incremental change, and identify those dependencies. Read source files or run earlier stages only when the supplied input lacks a required field. A vector of distinct values supports distinct-value counts. Source-row frequencies and participant counts require separate evidence. A review request alone calls for console output and does not trigger a file export.

## Console-first inspection

- For data-loading and analysis scripts, print the structure of the data to the console. Do not call `View()` or `utils::View()`. After loading, use `print(dim(data))` and `str(data)` to show dimensions, column names, and types. Show a small preview with `print(utils::head(data))` when useful. If filtering or transformation changes the analysis input, inspect that input before fitting the model or computing summaries. Make the output visible when the script is sourced or run with `Rscript`.
- Collect review results in a final `Inspect results` section. Use `cat()` for labels and `print()`, `table()`, `summary()`, or `str()` for the results.
- Print all relevant rows and columns of small tables, accounting for the object's print method. For large inputs, print group totals, failures, and a diagnostic subset. Show enough digits to distinguish meaningful differences. Quote text when `""`, `"NA"`, and `NA_character_` have different meanings. Use `dput()` for an exact, reusable vector or small object.
- Include the raw values, outcomes, rule identifiers, and counts that the review requires. Print failing keys, actual and expected values, and other diagnostics before stopping on an error. Print each result once.
