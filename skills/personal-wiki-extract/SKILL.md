---
name: personal-wiki-extract
description: Turn a source into linked concept notes using a coverage table, a dry run and an approved apply step.
---

1. Read the source, its links and existing wiki indexes. Check the identity and consistency of the supplied materials. Skip image-only material when there is no usable text. Preserve the original, including user annotations.
   Check existing processing tags and `wiki_extract_status` for prior coverage. For a paper, record identifier, version, study type, population and the source section for each study-specific result.
2. Make a coverage table with a locator, atomic claim, knowledge type, destination and decision. Include definitions, operations, units of interpretation, comparisons, assumptions, exceptions, examples and common errors. Prefer appending to a matching concept. Hold unresolved items explicitly.
3. For a paper, attach a section, page, table, figure or equation to each claim. Keep a single study’s finding and its authors’ interpretation conditional. Use the consolidation outline as a guide to placement and granularity. Record normally usable claims as working knowledge. Document conflicts and their sources before deciding which evidence fits the claim.
4. Show the proposed notes, coverage and conflicts as a dry run. Apply only the approved plan. Add scoped source backlinks, update the relevant MOC and source tracking metadata, and verify links in both directions. Mark complete only after accounting for all material units. Use `wiki_status: working` for usable claims and `contested` for unresolved conflicts. Keep the original prose intact. Append a result link and update `wiki_extract_status` only for units actually processed.

Use the subject vault's existing wiki. If it has none, show the proposed location in the dry run and obtain a decision before creating it. Use the following fields when the target follows the System wiki convention.

| Record | Fields and decisions |
| --- | --- |
| Coverage | Source locator, claim or operation, knowledge type, existing or proposed note, create/append/hold decision, reason |
| Concept | Start with `wiki_status: working`, `conflict_status: none_observed` and `source_priority_applied: false`. Record evidence before promoting to `verified`. Use `needs-review` for uncertain claims and link a replacement for `deprecated` entries. |
| Source | Preserve existing tags. Add `wiki/source-used` and `wiki/extracted` for material used. Record `wiki_last_extracted`, `wiki_extract_targets` and a status of `complete`, `partial`, `needs-review` or `skipped-image-only`. Resume partial work from uncovered rows. |
