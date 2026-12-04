---
name: rule-based-data-transformation
description: Apply original and user-defined rules to observed data. Trace raw values to rule groups, count applications, validate independently, and export Parquet files.
---

## 🟩2️⃣ 01. General principles

- Inspect actual unique values first. Never invent rows, unspecified exceptions, or hypothetical validation cases.
- Follow the user's transformation rules. Implement every supplied condition, including conditions absent from this input.
- Preserve existing variables, types, subjects, row order, and raw values. Store derived values in new columns.
- Trace every transformed result to its rule. Use R and Parquet unless the user specifies otherwise. When generating code, apply the [R conventions](../coding-r/SKILL.md) by default and the [Python](../coding-python/SKILL.md) or [SAS](../coding-sas/SKILL.md) conventions when that language is requested. Across implementations, retain the rule blocks, precedence, validation, configurable output directory, and Parquet schemas described below. The R session and section-heading conventions apply to R scripts.

## 🟩2️⃣ 02. Rule types

| Type | Definition | Handling |
| --- | --- | --- |
| Original general rule | General transformation supplied by the user | Apply as specified |
| Original specific rule | Existing exception for a particular raw value | Takes precedence over general rules |
| Additional user-defined rule | Rule added or revised by the user | Highest priority |
| Additional interpretation | Clear notation differences in units, spacing, or delimiters | Record the rationale separately |
| Undefined case | Meaning or transformed value cannot be determined | Flag for review |

Implement all original general and specific rules in `ORIGINAL RULES`. Preserve their conditions and outputs even when the input contains no matching value. Put case-specific additions in a separate lookup table or function in `USER-DEFINED RULES`. Key each addition by the raw value or the full composite key. Keep the original definitions intact.

When rules overlap, select the additional user-defined rule first, then the original specific rule, then the original general rule, then an approved interpretation. Record the winning group and source. Ask the user to resolve conflicting outcomes at the same priority.

In Korean reports, retain the labels `미관측` (unobserved) and `검토필요` (needs review).

Check each supplied condition against the input before applying precedence. Report a condition with no matching input separately as unobserved, with zero applications. Do not add synthetic records to the data or mapping to represent it.

### Resolve unmatched cases

1. Inspect distinct raw values and their frequencies. If the output depends on other columns, include their values in the mapping key.
2. Flag each observed key with no approved match as needing review. Show the user the raw value, conditions, frequency (`N_ROWS`), and reason in a table.
3. Ask how to transform or handle each case. Add the user's instructions to `USER-DEFINED RULES`, rerun from the original input, and validate outputs and counts. An additional instruction for an exact case takes precedence even if an original rule already matched it.

## 🟩2️⃣ 03. Rule precedence

```mermaid
flowchart TB
    A("Load source data") --> B("Inspect actual unique values and frequencies")
    B --> P("Define all supplied conditions, including unobserved ones")
    P --> C{"Additional user-defined rule?"}
    C -->|Yes| G("Apply selected rule and record source")
    C -->|No| D{"Original specific rule?"}
    D -->|Yes| G
    D -->|No| E{"Original general rule?"}
    E -->|Yes| G
    E -->|No| F{"Clear and approved interpretation?"}
    F -->|Yes| G
    F -->|No| X("Report unmatched values and counts and request instructions")
    X -.->|Rerun from source after receiving rules| A
    G --> H("Map raw values to results")
    H --> I("Group by rule and count applications")
    I --> J("Validate transformations independently")
    J --> K{"All checks passed and all values resolved?"}
    K -->|Yes| L("Save Parquet and verify by reading it back")
    K -->|No| Y("Report items to review and stop final export")

    classDef gray fill:#334155,stroke:#94a3b8,color:#f8fafc;
    classDef blue fill:#1e3a5f,stroke:#60a5fa,color:#eff6ff;
    classDef green fill:#14532d,stroke:#4ade80,color:#f0fdf4;
    classDef purple fill:#4c1d95,stroke:#c4b5fd,color:#faf5ff;
    classDef orange fill:#78350f,stroke:#fbbf24,color:#fffbeb;
    classDef red fill:#7f1d1d,stroke:#f87171,color:#fef2f2;

    class A,B,P gray;
    class C,D,E,F blue;
    class G,H green;
    class I,L purple;
    class J,K orange;
    class X,Y red;
```

## 🟩2️⃣ 04. Transformation rule groups

Assign each distinct transformation a meaningful group code.

| Field | Meaning |
| --- | --- |
| `APPLIED_RULE_GROUP` | Unique code for the rule group |
| `APPLIED_RULE` | Description of the rule actually applied |
| `RULE_SOURCE` | Original rule, user addition, or additional interpretation |
| `TRANSFORM_STATUS` | Transformation and analysis status (complete, partially usable, excluded, or needs review) |

Use the same code for identical logic and separate codes for different logic. Keep codes stable across changes in sorting or frequency. For composite transformations, encode the combination of component rules. Give user-defined rules their own codes, such as `USER_01` and `USER_02`. Distinguish original exceptions from original general rules.

## 🟩2️⃣ 05. Raw-value mapping table

Build a mapping table from the distinct observed values.

| Field | Meaning |
| --- | --- |
| `RAW_VALUE` | Original value before transformation |
| `NORMALIZED_VALUE` | Normalized or corrected value |
| `TRANSFORMED_VALUE` | Final transformed value |
| `TRANSFORM_STATUS` | Transformation and analysis-use status |
| `APPLIED_RULE_GROUP` | Group of the selected rule |
| `APPLIED_RULE` | Transformation rule description |
| `RULE_SOURCE` | Origin of the rule |
| `NORMALIZATION_NOTE` | Changes to the raw value and how it was interpreted |
| `REVIEW_NOTE` | Items requiring clarification |
| `N_ROWS` | Number of source rows represented by this entry |

Create one mapping record per distinct raw value, extending the key with condition columns when they affect the result. Retain both raw and transformed values. Distinguish true NA, text denoting missingness, an empty string, and numeric zero. Include every transformed output when multiple variables are derived. Verify that joining the mapping to the input preserves all rows without duplication.

## 🟩2️⃣ 06. Rule summary table

Write a separate Parquet table showing which rules were used and how often.

| Field | Meaning |
| --- | --- |
| `APPLIED_RULE_GROUP` | Rule group code |
| `RULE_SOURCE` | Origin of the rule |
| `APPLIED_RULE` | Rule description |
| `N_RAW` | Distinct raw values assigned to the group |
| `N_ROWS` | Records assigned to the group |
| `PCT_RAW` | Percentage of all distinct raw values |
| `PCT_ROWS` | Percentage of all records |
| `RAW_VALUES` | Full list of raw values assigned to the group |

When each raw value or mapping key has one final rule group, verify both totals.

$$
\sum_{g=1}^{G} N_{\mathrm{RAW},g}=N_{\mathrm{RAW}}
$$

$$
\sum_{g=1}^{G} N_{\mathrm{ROWS},g}=N_{\mathrm{ROWS}}
$$

- Distinguish unique values, rows, and subjects. A subject can occur in multiple groups, so summing group subject counts can double-count subjects.
- Use the final mapping of observed values and include each group's full list. Report original and user-defined rule frequencies separately.
- For composite mappings, calculate `N_RAW` and the denominator for `PCT_RAW` using the same composite key.
- Store `RAW_VALUES` as a Parquet list column that preserves original values. Read it back and check missing values, empty strings, and numeric zero.
- Report zero applications for unobserved rules separately. Compute applied frequencies and raw-value lists from observed data.

## 🟩2️⃣ 07. Compare old and new values

When a previous derived variable exists, write a separate comparison table.

| Category | Meaning |
| --- | --- |
| Same | Old and new values match |
| Changed | Values differ |
| Added | Old value missing, new value present |
| Removed | Old value present, new value missing |
| Both missing | Both values missing |

For numeric variables, also calculate the difference.

$$
\Delta x=x_{\mathrm{new}}-x_{\mathrm{old}}
$$

Judge correctness against the specified transformation rules. An existing derived value may itself be wrong.

## 🟩2️⃣ 08. Validate results

| Check | Method |
| --- | --- |
| Input | Confirm actual row, column, and subject counts |
| Raw values | Inspect distinct values and frequencies |
| Source preservation | Compare original variables, types, values, and row order |
| Transformation accuracy | Compare mapped outcomes with independently derived expectations |
| User-defined rules | Verify expected outcomes for specified keys present in the data |
| Mapping | Check the link between each source key and its result |
| Frequencies | Reconcile totals across the raw-value and rule tables |
| Missing data | Distinguish missing, excluded, and partially usable values |
| Undefined values | Identify observed unmatched keys, their counts, and the reason |
| Unobserved rules | Verify implementation of the condition and record zero applications in this input |
| Previous values | Verify change categories and numeric differences |
| Output | Read back each file and compare it with its pre-export data |
| Input file integrity | Compare input checksums before and after saving |

- Derive expectations independently of the transformation function. Distinguish internal consistency from an independent check of correctness.
- Test transformed values on observed source data. For an unobserved condition, check its implementation and application count.
- Base expected counts on current data or user-provided evidence. Never transfer row, subject, or distinct-value counts from a previous project.
- On failure, show the raw value, expected value, actual value, applied rule, and frequency.
- Stop the final analysis export while any raw value is undefined or any validation fails. Report checks that were not run as unverified.

## 🟩2️⃣ 09. Output files

| Filename | Contents |
| --- | --- |
| `{STEP}.{DATASET}.parquet` | Final transformed data |
| `{STEP}.{VARIABLE}_mapping.parquet` | Mapping for each distinct raw value or key |
| `{STEP}.{VARIABLE}_rule_summary.parquet` | Rule groups and application frequencies |
| `{STEP}.{VARIABLE}_comparison.parquet` | Comparison with the previous derived value, when available |

- Save the final data, mapping, and rule summary together. Link the mapping and summary by `APPLIED_RULE_GROUP` so readers can trace which raw values each rule grouped.
- The comparison file is optional when no earlier variable exists.
- Let the user set `out_path` in the `Directory settings` block near the top of the R code. Honor requested filenames and construct each path with `file.path(out_path, filename)`. Create the directory at export time if needed.
- Preserve the input file. Back up an existing output before replacing it.
- Write temporary files, read them back, and promote them to final paths only after validation passes. Treat partially saved output sets as incomplete.
- Report actual paths, filenames, row counts, and column counts.

## 🟩2️⃣ 10. R code structure

Write standalone code that runs in a fresh R session.

| Order | Code block | Purpose |
| ---: | --- | --- |
| 01 | Packages | Load packages and configure the environment |
| 02 | Directory settings | Set input paths and output directory `out_path` |
| 03 | Load datasets | Read the original data |
| 04 | Inspect actual data | Inspect observed distinct values and frequencies |
| 05 | Utility functions | Define shared helpers |
| 06 | ORIGINAL RULES | Define original general and specific rules, including unobserved conditions |
| 07 | USER-DEFINED RULES | Define additional instructions for exact values or composite keys |
| 08 | Rule priority | Resolve precedence |
| 09 | Transform unique values | Transform each distinct raw key |
| 10 | Detect undefined values | Report unmatched keys and counts, and check unobserved rule counts |
| 11 | Attach results | Join results to the source data |
| 12 | Rule-level summary | Group and count applications |
| 13 | Compare values | Compare previous and new derived values |
| 14 | Validation | Check transformation results |
| 15 | Export | Write Parquet outputs |
| 16 | Final verification | Read back and verify saved files |
| 17 | Inspect results | Inspect final results and mappings |

Use the following heading format for R code blocks.

```r
## 🟩2️⃣ 01. Packages ================================================

## 🟩2️⃣ 02. Directory settings ======================================

out_path <- "output"

## 🟩2️⃣ 03. Load datasets ===========================================

## 🟩2️⃣ 06. ORIGINAL RULES ==========================================

# Define all supplied original conditions, including unobserved ones.

## 🟩2️⃣ 07. USER-DEFINED RULES ======================================

# Add user-approved mappings for specific source keys here.
```

Write code comments in English and transformation rule descriptions and analysis results in Korean. When the user requests complete code, provide the full path from input to output. Avoid unnecessary synthetic data, hypothetical validation cases, and duplicated code.

## 🟩2️⃣ 11. Final report

Report the following concisely, primarily in Markdown tables.

| Item | Contents |
| --- | --- |
| Original rules | Original rules applied to observed data |
| User-defined rules | Additional user instructions actually applied |
| Additional interpretations | Raw, corrected, and transformed values and the rationale |
| Unobserved rules | Supplied conditions with no matching input and zero applications |
| Undefined values | Observed raw values, conditions, counts, reasons, and the transformation or handling decision needed from the user |
| Rule summary | Distinct keys and row counts per group |
| Before and after | Row, column, and subject counts |
| Validation | Pass, fail, or unverified for each check |
| Outputs | Filenames, paths, and dataset structure |

## 🟩2️⃣ 12. Practices to avoid

- Inventing unsupported rules for hypothetical input or applying unspecified numeric corrections.
- Mixing original and additional user-defined rules in one block.
- Overwriting raw values or arbitrarily transforming or excluding ambiguous values.
- Omitting transformation steps or the rules that produced a result.
- Confusing distinct values with record counts, or estimating results and frequencies without inspecting the input.
- Declaring completion before verification, or saving only the final data without its mapping and rule summary.
