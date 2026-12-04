---
name: coding-r
description: Write, debug, review, or test R scripts, packages, and analyses. Use for R code and R tools such as dplyr, data.table, ggplot2, and testthat.
---

1. Check the project's R version, dependencies, and conventions in files such as `DESCRIPTION` or `renv.lock`. Reuse its base R, tidyverse, or data.table idioms. Use meaningful names and English comments for assumptions that the code alone cannot convey.
2. Make scripts runnable in a fresh session. Load required packages explicitly or qualify calls with `pkg::fun()`. Pass inputs into functions and return results explicitly. Keep file paths configurable, use `file.path()`, and avoid relying on an interactive working directory, global objects, or a saved workspace.
3. Check input classes and lengths. Preserve leading zeros in identifiers and levels in factors. Convert a factor via its labels when the numeric values of those labels are intended. Use `is.na()` to detect missing values. Define how missing values affect denominators and distinguish an all-missing group from a true zero when the analysis requires it.
4. For joins, check key uniqueness, expected cardinality, unmatched keys, and row counts. For grouped summaries, specify the grouping unit and check which groups remain afterward. With data.table, use `copy()` before by-reference changes when the input must be preserved. For random procedures, set and report the seed when reproducibility is required.
5. Verify the normal entry point in the project environment. For a standalone script, try `Rscript --vanilla path/to/script.R` with its inputs and any required project bootstrap. For a package, use its existing testthat or package checks. Check the resulting values, classes, dimensions, and any exported files. Report the command and outcome.
