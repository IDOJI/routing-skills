---
name: lean-proof-check
description: Turn a mathematical proof into small Lean 4 lemmas and verify the stated theorem with the compiler.
---

1. Fix the mathematical statement, domains, definitions and assumptions. Write the informal argument and identify small reusable lemmas and any additional conditions. Verify the actual mathlib names in the target project.
2. Translate the statement and lemmas, compile against the project’s Lean version and use compiler diagnostics to revise goals and missing assumptions. Preserve the theorem’s original meaning when reformulating.
3. Check for placeholders and additional axioms. Report the exact checked statement and compilation result, any remaining gaps and how the formal argument corresponds to the informal proof.
