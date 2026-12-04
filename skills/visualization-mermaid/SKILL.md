---
name: visualization-mermaid
description: Express flow, sequence, structure, and relationships as Mermaid source. Use for flowcharts, sequence diagrams, and system diagrams.
---

1. Choose the relation first. For process and dependency diagrams use `flowchart TB` or `flowchart LR`. Use `sequenceDiagram` for ordered interactions. Represent parallel paths, decisions, feedback loops and module boundaries only when the source supports them. Split a dense graph into smaller diagrams.
2. A paper diagram normally follows the research problem, gap, method, experimental validation, results, contribution and limitations. Include only stages the paper supports. For methods and algorithms, identify actual inputs, outputs, intermediate results and module interfaces. Explain module roles in text or a table. Distinguish reported findings from interpretation.
3. Use stable alphanumeric ASCII node IDs beginning with a letter, double-quoted display labels, and short academic wording. Favor rounded rectangles and clear directional arrows. Use established `subgraph`, `classDef`, `class`, and `style` syntax where helpful. Keep contrast legible in dark mode.
4. Apply colors consistently by role. Use gray for inputs and general processes, blue for analysis and classification, green for feature extraction, learning and optimization, purple for inference, prediction and outputs, orange for evaluation, validation and conclusions, and red for errors and exclusions. Include labels so color alone never carries the meaning.
5. Supply complete source in a standard triple-backtick `mermaid` block, with just the language tag and no fence ID or attributes. Check node references, arrows, branches, quoted labels, brackets and syntax. A private render can verify the result. Place the Mermaid block directly in the answer and follow the [output format](../../core/output-format.md) for a requested whole-answer block or preview.
