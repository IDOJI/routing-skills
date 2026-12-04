---
name: visualization-mermaid
description: Express flow, sequence, structure, and relationships as Mermaid source. Use for flowcharts, sequence diagrams, and system diagrams.
---

1. Identify the relationship to show. Consider `flowchart` for control flow and `sequenceDiagram` for interactions over time.
2. Use simple ASCII node identifiers and readable labels. Quote flowchart labels containing Korean text or special characters.
3. Label branch conditions and direction. Keep the main flow readable and put supporting detail in the surrounding text.
4. Deliver a `mermaid` code block. Render it in the target environment if possible. Otherwise inspect the declaration, node references, quotes, and brackets.
