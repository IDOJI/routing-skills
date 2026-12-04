---
name: llm-textbook-problem
description: Prepare source-grounded math or statistics exercises, or store a generated textbook set with chapter provenance and stable question IDs.
---

1. For a request to generate math or statistics exercises, select the source and level. For a concept ask about definitions, intuition, conditions and counterexamples. For an existing exercise split prerequisites and key transformations into independent questions. For a methods paper use its notation, assumptions, estimators and reported findings. For a textbook use a mixed set of conceptual and applied questions (the source default is 40/60). Respect the requested count or cap. Give a self-contained stem, answer, explanation and source locator for each. A generation request ends with the exercise set.
2. For a storage request identify the book, chapter, problem boundaries, supplied solutions and source. Recover fenced content and explicit separators before interpreting headings. Preserve question wording, options, order, answer and explanatory text.
3. Group mixed source chapters first. In each chapter’s `🛰️LLM_연습문제` folder, use the established subject convention. The set-note routine keeps one stable block per problem in a chapter set. Use separate notes when the target vault or the user requires individual files. Keep problem, solution, source and sync fields paired.
4. Retain an existing stable problem ID and Anki note mapping across file or deck renames. Validate counts, sources, block uniqueness and completeness. Mark new cards as pending and use [Anki preparation](../anki-card-common/SKILL.md) for a requested handoff.
