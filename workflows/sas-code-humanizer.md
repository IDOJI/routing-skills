# Simplify existing SAS code

1. Use the [code humanizer](../skills/coding-humanizer/SKILL.md) to record the contract, identify callers, and select a focused simplification. Preserve a baseline from the original program and inputs if available.
2. Apply the [SAS coding rules](../skills/coding-sas/SKILL.md). Follow the project's style or a user-supplied sample. Review one-use macros, intermediate datasets, repeated sorts, BY-group behavior, and the model specification before changing them.
3. Run configured lint checks where available. With SAS access, execute both versions on the same input in separate output locations, read their logs, and compare the affected datasets and ODS results. For a worked example, see [the PROC MEANS comparison](../skills/coding-sas/references/one-use-macro.md).
4. Return the revised code or review findings as requested. Identify the simplification, any discrepancy, and the checks actually performed.
