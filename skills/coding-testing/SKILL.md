---
name: coding-testing
description: Run or write tests to verify behavior and catch regressions after implementation changes or bug fixes.
---

1. Identify the project’s test commands and the expected behavior.
2. Exercise affected call paths and boundary values first. Expand to related tests where possible.
3. For a new test, use the smallest input that reproduces the user-visible failure and assert a clear expected result.
4. Record commands and outcomes. Identify checks blocked by environment or dependency issues.
