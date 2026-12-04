---
name: data-analysis-note-writing
description: Document one reproducible processing or QC step with its inputs, decisions and verified outputs.
---

1. Use one note per processing step. Lead with the input, decision and output. Keep exact file names, variables, join keys, units and exclusions. For Korean notes, use short action or result phrases with noun endings.
2. Place raw data in the originating step’s attachments and preserve the original step prefix when a later step reuses an output. Link the actual rerunnable script and distinguish source, intermediate, final and audit artifacts.
3. Describe the procedure and criteria under the work heading. Put counts, match failures, exclusions and final artifacts under results. A flowchart shows decisions or branching; a text tree shows file or data hierarchy. Include only displays that explain the step.
4. Reconcile reported counts against the artifacts. Keep implementation diagnostics in a separate appendix and check every attachment and Markdown table for broken links or columns.

For a Korean processing note use `작업 내용`, `결과 파일` and `검증 결과`. Include `데이터 경로` only when the location needs to be visible. Include `R코드` or `파이썬코드` only for scripts actually run. Use one row per output with its format, purpose and attachment. Put fingerprints, reload checks and mechanical provenance in a folded detail block.
