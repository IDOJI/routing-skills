---
name: coding-python
description: Write, debug, review, or test Python scripts, modules, notebooks, and analyses. Use for Python code and tools such as pandas, NumPy, and pytest.
---

1. Check the project's supported Python version, environment, and dependency declarations (for example, `pyproject.toml` or a lockfile). Follow the project's formatter and naming conventions, using PEP 8 as a fallback. Use English comments for non-obvious assumptions.
2. Keep computation in importable functions with explicit inputs and return values. Put script-only execution behind `if __name__ == "__main__":` when the module will also be imported. Use `pathlib.Path` for configurable filesystem paths and context managers for owned resources. Catch specific exceptions where the caller can act on them.
3. For tabular analysis, specify the schema of identifiers, nullable columns, and dates where inference could change meaning. In pandas, use `.loc` for assignments and check index alignment when combining Series. In NumPy, check shapes and broadcasting before comparing or combining arrays.
4. In a merge, choose the intended keys and cardinality (for example, `validate="many_to_one"` in pandas). Check missing keys on both sides, including the possibility of null keys matching, and reconcile row counts. For grouped results, decide whether missing groups belong in the denominator. For reproducible random work, pass a seed or generator such as `numpy.random.default_rng(seed)` to the relevant operations.
5. Run the supported script or module with the project interpreter. For notebooks, restart the kernel and run cells in order. Run the project's existing tests (for example, `python -m pytest` where configured) and check representative inputs, boundary cases, and outputs. Record the command and actual result.
