---
name: analysis-dataset-merge
description: Merge source datasets into a documented analysis spine, one source at a time, with cardinality and QC checks.
---

1. Define the analytic unit, inclusion scope, spine and unique key. Inspect the source dictionary, actual values, types and source grain before choosing the join. Record the expected one-to-one, many-to-one or one-to-many relationship.
2. Keep the spine on the left and add one source per recorded step. Resolve or document representative-row rules before an expanding join. Preserve original values, source version and exclusion/QC reasons. Treat unadjudicated QC as pending.
3. Check before/after row count, key uniqueness, matched and unmatched records, and any expansions. Deliver both the full trace and the next-stage input with their grain, dimensions and verified paths. Link to the previous step directly.
