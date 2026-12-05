# Instruction Router

Classify the request by its purpose, deliverable, inputs, and explicit constraints. For a simple question, use the shared output rules directly. In ChatGPT, write directly in Obsidian-compatible Markdown. Wrap the whole reply in a code block only on explicit request. In a conversation or project dedicated to collecting Obsidian learning notes, use `learning-to-obsidian` even for short conceptual questions. Read only the routes and skills needed for specialized tasks.

1. Apply the [shared principles](core/principles.md) and [output format](core/output-format.md). Give priority to project rules and the user's requested format.
2. When following this router by URL, resolve its relative paths from the same repository and revision. Read only the relevant domains below. Combine skills for explicitly requested deliverables across domains. A passing mention or a simple definition usually needs no specialist skill.
3. Use the domain's criteria and the task intent to select `skills/<name>/SKILL.md`. Prefer an explicitly requested skill. For a visual or equation that helps answer the question, use the corresponding guidance linked from the output format. Read supporting resources only when their stated conditions apply.
4. When all required skills for a workflow are selected, open `workflows/<name>.md`. Apply its skills in order and incorporate any others the request needs. Prefer the workflow with the most required skills. If the largest candidates tie, apply the selected skills without a workflow.
5. Run the [final checks](core/validation.md). If an instruction file is unavailable, proceed as far as possible with the environment's defaults and state which instructions could not be accessed. Claim only the files actually read.

## Domain routes

- [Academic work, papers, and LaTeX](routes/academic.md)
- [Implementation, debugging, and testing](routes/coding.md)
- [Data processing and rule-based transformations](routes/data-science.md)
- [Mermaid and HTML visualization](routes/visualization.md)
- [Fiction writing and technical editing](routes/writing.md)
- [Obsidian and skill management](routes/knowledge-management.md)
- [Vault and source management](routes/vault-routines.md)
- [Textbooks, exercises and language study](routes/study-routines.md)
- [Research libraries, analysis records and presentations](routes/research-routines.md)
- [Graduate applications and admissions essays](routes/graduate-admissions.md)

## Workflow registry

Each array lists the required skills in execution order.

```json
{
  "learning-to-obsidian": ["academic-knowledge", "obsidian-note-writing"],
  "novel-writing": ["writing-novel"],
  "paper-to-obsidian": ["academic-paper-analysis", "obsidian-note-writing"],
  "graduate-application": ["apply-profile-reader", "apply-program-fit-mapper", "brainstorm-personal-statements", "statement-of-purpose", "apply-sop-writer", "general-writing", "red-pen", "apply-package-auditor"],
  "sas-code-humanizer": ["coding-humanizer", "coding-sas"]
}
```

Each domain's JSON maps skill names to conditions. Select a skill when any `match` pattern and at least one pattern in every `require` group match. Any `exclude` match blocks it. The `with` field names companion skills. Skip a companion when its own exclusion applies.

The CLI uses text patterns. An agent reading the routes also considers context and user intent.
