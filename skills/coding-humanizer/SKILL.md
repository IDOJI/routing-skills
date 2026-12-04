---
name: coding-humanizer
description: Simplify or review existing code for readability and maintainability while preserving behavior. Use for code humanization, duplication, dead code, noisy comments, or unnecessary abstractions.
---

1. Identify the entry points, callers, and observable behavior before editing. For an analysis, include input populations, filters, denominators, missing-value rules, result columns, precision, and ordering where it matters. For a review-only request, return findings and proposed edits.
2. Read a representative neighboring file or a user-supplied example. Follow established naming, formatting, structure, and error handling. Keep public names, interfaces, side effects, and domain terminology stable. Use English comments for non-obvious intent, constraints, or exceptions.
3. Look for duplicated logic, unused branches, wrappers with a single trivial use, speculative configuration, comments that restate code, and errors that are silently swallowed. Verify call sites and dynamic uses before removing anything. Combine steps only when intermediate results and execution order have no other consumers.
4. Make the smallest change that clarifies the code. Preserve meaningful checks, cleanup, and error propagation. If the review uncovers a bug whose fix would change behavior, describe it separately from the refactor.
5. Use the same inputs to compare the old and new entry points. Use existing tests or a focused characterization check for a structural change. Compare outputs and material side effects, including expected failures. When execution is unavailable, identify the proposed edits and the comparison still needed. Report what changed and what was verified.

For background on structural cleanup and idiomatic style, see [LeonardNJU/code-humanizer](https://github.com/LeonardNJU/code-humanizer) and [MohabYasser2/code-humanizer](https://github.com/MohabYasser2/code-humanizer).
