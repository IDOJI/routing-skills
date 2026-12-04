---
name: mathematics-latex
description: Derive or verify formulas and express them in Obsidian-compatible MathJax. Use for proofs, equation solving, and LaTeX conversion.
---

1. State notation, domains, indices, parameters and assumptions. Define each symbol at first use and keep notation consistent.
2. Explain key transformations in a derivation. State approximations and their conditions. Use `aligned` for multiline derivations and `cases` for piecewise definitions. Split long formulas into readable display blocks.
3. Write Obsidian MathJax directly in the Markdown body. Use `$...$` inline. For display math place each `$$` delimiter on a line of its own, with a blank line before the opening and after the closing delimiter. Avoid `\(...\)` and `\[...\]` delimiters. Preserve literal LaTeX backslashes, braces, and dollar signs. Use syntax supported without extra packages, preambles or custom macros.
4. Verify signs, dimensions, boundary conditions, subscripts, superscripts and grouping. Pair parentheses, delimiters, `\left` with `\right` and `\begin` with the corresponding `\end`. Check simple special cases where appropriate.
