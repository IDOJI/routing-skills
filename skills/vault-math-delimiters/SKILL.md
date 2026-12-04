---
name: vault-math-delimiters
description: Audit display-math delimiters in Markdown notes and repair supported delimiter pairs without changing the equations.
---

1. Select the requested notes. For an incremental audit use the configured ledger and baseline existing files on the first run. For a one-time request inspect only the supplied scope.
2. Scan outside inline code and fenced code. Match standalone backslash-bracket display delimiters as paired math boundaries. Preserve double-backslash line spacing such as `\\[6pt]`, escapes and the formula between the delimiters.
3. Preview paired replacements with `$$`. Hold unmatched or ambiguous delimiters for review. Check the diff for changes outside boundaries, rerun the scan, and record corrected, untouched and unresolved files.
