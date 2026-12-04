---
name: sas-project-layout
description: Arrange a SAS portfolio project in numbered execution order and reconcile scripts with the new layout.
---

1. Inventory raw and derived data, programs, outputs, logs and interpretations. Check the existing project convention before mapping directories. The source convention orders data (including derived data), programs, results, logs and interpretation.
2. Order programs by their dependencies. Preflight name collisions and update the relevant librefs, includes, path variables and output paths to use the mapped names. Preserve raw inputs and their manifest.
3. Update the project's run instructions and its portfolio index. Resolve every documented path and ensure program inputs refer to an existing input or an earlier program's output.
