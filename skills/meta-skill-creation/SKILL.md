---
name: meta-skill-creation
description: Add or revise an Agent Skill in routing-skills and maintain the corresponding domain route, workflows, and regression cases.
---

1. Record a realistic request and intended output. Check for similar skills.
2. Use the [skill template](../../templates/skill-template.md) to create `skills/<domain>-<task>/SKILL.md`. Match `name` to the directory and state the task and its trigger in `description`.
3. Keep reusable steps in the body, detailed resources in `references/`, and forms in `assets/`. Specify when to read each resource.
4. Register the skill in the relevant `routes/*.md` JSON block. Add new domain links or workflows to `ROUTER.md` as needed.
5. Add positive and near-miss examples to `evals/routing/cases.json`. Run `python3 scripts/route.py check` and try an actual example request.
