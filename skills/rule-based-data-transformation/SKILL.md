---
name: rule-based-data-transformation
description: Apply original and user-defined rules to observed data. Review unresolved raw values independently or validate a complete pipeline and export its traceable mappings and counts to Parquet.
---

# 01. 🟥1️⃣ General principles

- Inspect actual unique values first. Never invent rows, unspecified exceptions, or hypothetical validation cases.
- Follow the user's transformation rules. For a full pipeline, implement every supplied condition, including conditions absent from this input. For a review of one stage, implement all conditions in the requested scope and the original functions they depend on.
- Preserve existing variables, types, subjects, row order, and raw values. Store derived values in new columns.
- Trace every transformed result to its rule. Use R by default and Parquet for final pipeline outputs unless the user specifies otherwise. For code, apply the [R conventions](../coding-r/SKILL.md) or the requested [Python](../coding-python/SKILL.md) or [SAS](../coding-sas/SKILL.md) conventions. Across implementations, preserve rule precedence, validation, and, for exports, the configured directory and schemas.

# 02. 🟥1️⃣ Rule types

| Type | Definition | Handling |
| --- | --- | --- |
| Original general rule | General transformation supplied by the user | Apply as specified |
| Original specific rule | Existing exception for a particular raw value | Takes precedence over general rules |
| Additional user-defined rule | Rule added or revised by the user | Highest priority |
| Additional interpretation | Approved interpretation of a notation difference in units, spacing, or delimiters | Record approval and rationale separately |
| Undefined case | Meaning or transformed value cannot be determined | Flag for review |

Keep original general and specific rules and their constants in `ORIGINAL RULES`. Separate definitions, execution, and inspection. Give each distinct approved mechanism its own numbered `USER-DEFINED RULES` block, with stable block and rule codes. Follow the user's grouping and numbering. Preserve codes across edits unless the user requests reorganization. Unit normalization, notation or inequality interpretation, composite values, missing values, and exact corrections can require different blocks. Create only the blocks the task uses.

A unit-normalization block performs only the approved conversion, then passes the normalized value to the applicable original calculation. Trace both codes under one final mapping. Keep additional corrections or interpretations in their own approved blocks. An exact instruction matches only its specified raw value and context. Evaluate approved exact exceptions before broader normalization. Preserve the original input and constants.

When rules overlap, select the additional user-defined rule first, then the original specific rule, then the original general rule, then an approved interpretation. Record the winning group and source. Ask the user to resolve conflicting outcomes at the same priority.

In Korean reports, retain the labels `미관측` (unobserved) and `검토필요` (needs review).

Check each supplied condition against the input before applying precedence. Report a condition with no matching input separately as unobserved, with zero applications. Do not add synthetic records to the data or mapping to represent it.

## 02.1. 🟩2️⃣ Resolve unmatched cases

1. For an independent review, start from the supplied unresolved vector or mapping table in its original order. Include context columns in the key when they determine the outcome. If context is missing, record what is needed. Source frequencies such as `N_ROWS` are available only from source records or supplied counts.
2. Apply the approved blocks in scope and any original calculations they call. Provide separately labeled results per block. Distinguish a numeric result, an approved category-only result, an approved exclusion, and an unresolved value. Preserve original text and record the reason for each unresolved key in a review table.
3. When a decision is needed, provide a copyable two-column Markdown table headed `RAW_VALUE` and `User-defined rule` (or the user's labels). Leave the second column empty. Quote or escape values for display so empty strings, literal missing-value labels, and actual missing values remain distinguishable. In R, also print `dput()` of the unresolved raw vector.
4. Add new decisions to their approved blocks and rerun on the review input. For final analysis, reapply the updated rules to the original source and validate the complete dataset. A review may end with unresolved keys. Export a clearly labeled intermediate review table, including pending cases if present, only on request.

# 03. 🟥1️⃣ Rule precedence

The full pipeline follows the decision sequence below. A scoped review uses the same precedence on its supplied keys and ends at inspection.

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

# 04. 🟥1️⃣ Transformation rule groups

Document each rule once in a compact table with block ID, rule code, matching condition, calculation or interpretation, matching raw examples, expected outputs or categories, and applied `N_RAW`. For small sets list every assigned raw value. For larger sets show observed examples and retain the full mapping. Show normalized values and intermediate measurements where they explain the final result. Distinguish pre-precedence matches from assigned examples. A rule shadowed by an exception still has observed matches when its applied count is zero. Mark a defined rule with no matching input as unobserved. Keep the documentation consistent with the executable rules.

| Field | Meaning |
| --- | --- |
| `APPLIED_RULE_GROUP` | Unique code for the rule group |
| `APPLIED_RULE` | Description of the rule actually applied |
| `RULE_SOURCE` | Original rule, user addition, or additional interpretation |
| `TRANSFORM_STATUS` | Transformation and analysis status (complete, partially usable, excluded, or needs review) |

Use the same code for identical logic and separate codes for different logic. Keep codes stable across changes in sorting or frequency. For composite transformations, encode the combination of component rules. Give user-defined rules their own codes, such as `USER_01` and `USER_02`. Distinguish original exceptions from original general rules.

# 05. 🟥1️⃣ Raw-value mapping table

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

# 06. 🟥1️⃣ Rule summary table

For a full pipeline, write a separate Parquet table showing which rules were used and how often. In a scoped review, report the supported columns in the console. Omit unavailable row and subject statistics or mark them unknown.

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

# 07. 🟥1️⃣ Compare old and new values

For a full pipeline with a previous derived variable, write a separate comparison table.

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

# 08. 🟥1️⃣ Validate results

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

- Apply the checks relevant to the deliverable. A distinct-vector review can verify per-key outcomes and distinct counts. Source-row joins, participant totals, file checksums, and read-back checks require the corresponding records or files.
- Derive expectations independently of the transformation function. Distinguish internal consistency from an independent check of correctness.
- Test transformed values on observed source data. For an unobserved condition, check its implementation and application count.
- Base expected counts on current data or user-provided evidence. Never transfer row, subject, or distinct-value counts from a previous project.
- On failure, show the raw value, expected value, actual value, applied rule, and frequency.
- Print diagnostic results before stopping. Permit final analysis export only after all required decisions and pre-export checks pass. Report unavailable checks as unverified. Review output may include unresolved values and their reasons.

# 09. 🟥1️⃣ Output files

| Filename | Contents |
| --- | --- |
| `{STEP}.{DATASET}.parquet` | Final transformed data |
| `{STEP}.{VARIABLE}_mapping.parquet` | Mapping for each distinct raw value or key |
| `{STEP}.{VARIABLE}_rule_summary.parquet` | Rule groups and application frequencies |
| `{STEP}.{VARIABLE}_comparison.parquet` | Comparison with the previous derived value, when available |

- Save the final data, mapping, and rule summary together. Link the mapping and summary by `APPLIED_RULE_GROUP` so readers can trace which raw values each rule grouped.
- The comparison file is optional when no earlier variable exists.
- Set `out_path` explicitly in the `Directory settings` block near the top of the R code. Keep it independent of the input file's location. Honor requested filenames and construct each path with `file.path(out_path, filename)`. Create the directory at export time if needed.
- Apply the [data-processing output policy](../../core/output-format.md#data-processing-output-files) to every requested export. Reruns replace the designated Parquet files at the same paths by default.
- Stage the complete data, mapping, and summary set (and the comparison when applicable). Read them back and validate the set before replacing any previous output. Publish the set together or restore the prior set if replacement fails partway.
- Report actual paths, filenames, row counts, and column counts.

# 10. 🟥1️⃣ R code structure

Use the sequence below as a reference for a complete pipeline. For a standalone review, retain only the requested stage and its dependencies, then renumber the sections to match the script. With sufficient supplied input, omit file loading, joins, comparisons, export, and file verification. In either mode use the console-first [R inspection conventions](../coding-r/SKILL.md#console-first-inspection).

| Order | Code block | Purpose |
| ---: | --- | --- |
| 01 | Packages | Load packages and configure the environment |
| 02 | Directory settings | Set input paths and output directory `out_path` |
| 03 | Load datasets | Read the original data |
| 04 | Inspect actual data | Inspect observed distinct values and frequencies |
| 05 | Utility functions | Define shared helpers |
| 06 | ORIGINAL RULES | Define original general and specific rules, including unobserved conditions |
| 07 | USER-DEFINED RULES | Define each approved mechanism in a separately numbered block |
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

The following excerpts illustrate the [R section comment hierarchy](../coding-r/SKILL.md#numbered-section-comments-in-r-scripts) in a full pipeline. The inspection objects come from the preceding rule application and validation stages. Include their definitions when delivering a standalone script.

```r
# 01. 🟥1️⃣ Packages ================================================

# 02. 🟥1️⃣ Directory settings ======================================

input_file <- file.path("data", "raw.parquet")  # Example path relative to the project root
out_path <- "output"

# 03. 🟥1️⃣ Load datasets ===========================================

raw_data <- arrow::read_parquet(input_file)

# 06. 🟥1️⃣ ORIGINAL RULES ==========================================

# Define all supplied original conditions, including unobserved ones.

# 07. 🟥1️⃣ USER-DEFINED RULES ======================================

## 07.1. 🟩2️⃣ USER-DEFINED RULES 1 — Unit normalization ---------------
# Apply the approved unit conversion and call the original calculation.

## 07.2. 🟩2️⃣ USER-DEFINED RULES 2 — Exact corrections ----------------
# Define only the approved raw keys and their outcomes.

# 17. 🟥1️⃣ Inspect results =========================================
## 17.1. 🟩2️⃣ Applied rules -----------------------------------------
cat("\nRule summary\n")
print(as.data.frame(rule_summary), row.names = FALSE)

## 17.2. 🟩2️⃣ Review outcomes ---------------------------------------
### 17.2.1. 🟨3️⃣ Unresolved values -----------------------------------
cat("\nUnresolved values for the next review\n")
dput(unresolved$RAW_VALUE)
```

Write code comments in English and transformation rule descriptions and analysis results in Korean. When the user requests complete code, provide the full path from input to output. Avoid unnecessary synthetic data, hypothetical validation cases, and duplicated code.

# 11. 🟥1️⃣ Final report

Use the applicable items below as a coverage guide. For a review, report the results and decisions supported by its input. For a full pipeline, report required counts, validations, and artifacts once, primarily in Markdown tables. Reuse the rule documentation and mapping where they already answer a question.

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

# 12. 🟥1️⃣ Practices to avoid

- Inventing unsupported rules for hypothetical input or applying unspecified numeric corrections.
- Mixing original and additional user-defined rules in one block.
- Overwriting raw values or arbitrarily transforming or excluding ambiguous values.
- Omitting transformation steps or the rules that produced a result.
- Confusing distinct values with record counts, or estimating results and frequencies without inspecting the input.
- Declaring completion before verification, or saving only the final data without its mapping and rule summary.
