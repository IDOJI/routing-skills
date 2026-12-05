# routing-skills

A personal instruction repository shared by Codex, ChatGPT, and Obsidian. Keep task-specific rules in the relevant project and reusable procedures here.

## Run in the cloud

Run the CLI from the checkout with Python 3.10 or later. File selection, context assembly, and routing checks use the standard library and require no API key.

```bash
cd /workspace/routing-skills
python3 scripts/route.py route 'Review this paper and turn it into an Obsidian note.'
python3 scripts/route.py route 'Fix this error in my Python code.' --context
python3 scripts/route.py check
```

The first routing command selects the `paper-to-obsidian` workflow and its paper analysis and note writing skills. The second prints the shared policies and the Python, debugging, and testing instructions. To select skills explicitly, repeat `--skill NAME` or specify `--workflow NAME`.

The CLI matches Korean and English patterns stored in the domain routes. Different phrasings can produce different selections. The `--context` flag prints instructions for the agent that will generate the response or save the file.

For R, Python, and SAS code, the router selects language-specific guidance alongside any applicable implementation, debugging, testing, or data transformation skills. A port can use both the source and target language skills. [R coding rules](skills/coding-r/SKILL.md) · [Python coding rules](skills/coding-python/SKILL.md) · [SAS coding rules](skills/coding-sas/SKILL.md)

For behavior-preserving cleanup, ask to simplify existing code. For example, `python3 scripts/route.py route 'Simplify this one-use SAS macro.' --context` loads the shared cleanup and SAS instructions. [Code humanizer](skills/coding-humanizer/SKILL.md) · [SAS cleanup workflow](workflows/sas-code-humanizer.md)

## Prepare a graduate application

Ask for the task you need in Korean or English. A general SOP draft, a committee-style research SOP review, and questions to help you write your own personal statement select different skills. The [admissions routes](routes/graduate-admissions.md) also cover program fit, CVs, faculty outreach, recommendations, interviews, and package audits.

For example, `python3 scripts/route.py route 'Review my PhD SOP for research fit.' --context` loads the research SOP instructions. Use `python3 scripts/route.py route --workflow graduate-application --context` to work through the full application.

## Use with an agent

| Environment | Adapter | Setup |
| --- | --- | --- |
| Codex | [AGENTS.md](adapters/codex/AGENTS.md) | Add the connection instructions to the project's existing `AGENTS.md`. |
| ChatGPT | [Custom instructions](adapters/chatgpt/custom-instructions.md) | Paste the adapter into ChatGPT custom or project instructions for Obsidian-compatible Markdown by default, including when GitHub is unavailable. To wrap a particular reply, ask “Put the entire answer in a code block.” |
| Obsidian | [AGENTS.md](adapters/obsidian/AGENTS.md) | Add the adapter to the vault's existing `AGENTS.md` and use a checkout path the agent can read. |

For one conversation, you can say “Follow the router at https://raw.githubusercontent.com/IDOJI/routing-skills/refs/heads/main/ROUTER.md and apply its Obsidian output format starting with this reply.” The compact adapter also carries the essential format locally.

ChatGPT can read GitHub files when its tools and permissions allow it. The Codex and Obsidian adapters read files by path. For native skill discovery, register the skills in the platform's supported skill location.

To clone the repository on a Mac, run the following command and adjust the adapter path if needed.

```bash
git clone https://github.com/IDOJI/routing-skills.git ~/Developer/routing-skills
```

## Collect learning notes in Obsidian

The [vault routines](routes/vault-routines.md), [study routines](routes/study-routines.md) and [research routines](routes/research-routines.md) contain portable procedures migrated from the System vault. Route a request in Korean or English, or pass a registered skill name directly. The checkout contains the procedure used by `--context`. When working inside a managed vault, also read its applicable instructions for destinations, schemas, permissions and tool settings.

```bash
python3 scripts/route.py route '이 LLM 개념 설명을 적절한 곳에 저장해 줘.' --context
python3 scripts/route.py route personal-wiki-extract --context
```

With the learning instructions active in ChatGPT, a question such as “What is Fisher information?” yields a titled, self-contained note. To select the same instructions from the CLI without conversational context, run:

```bash
python3 scripts/route.py route 'What is Fisher information?' --workflow learning-to-obsidian --context
```

Use the vault organization skill to review duplicates or build a map of content from existing notes. [Learning workflow](workflows/learning-to-obsidian.md) · [Vault organization](skills/obsidian-vault-organization/SKILL.md) · [Recommended skills](skills/academic-knowledge/references/recommended-skills.md)

## Write fiction

The novel-writing workflow supports premise and worldbuilding, chapter drafting, serial continuity, and language-specific revision. Ask for the phase you need or select the workflow explicitly.

```bash
python3 scripts/route.py route '소설 쓰기' --context
python3 scripts/route.py route 'Line edit this chapter.' --workflow novel-writing --context
```

[Novel-writing workflow](workflows/novel-writing.md) · [Fiction craft guide](skills/writing-novel/references/craft.md) · [Upstream skills by writing stage](skills/writing-novel/references/sources.md)

## Add a skill

1. Use the [skill template](templates/skill-template.md) to create `skills/<domain>-<task>/SKILL.md`. Match the directory name to the front matter's `name`.
2. Register the skill in a [domain route](ROUTER.md#domain-routes). For a new domain, add a route file and link it from `ROUTER.md`. A rule needs one match in `match` and one in each `require` group. Any `exclude` match blocks selection. List companion skills in `with`.
3. To compose skills in order, add a workflow and register its required skills in execution order in `ROUTER.md`.
4. Add a positive example and a near miss to the [regression cases](evals/routing/cases.json). Run `python3 scripts/route.py check`.

[Skill authoring procedure](skills/meta-skill-creation/SKILL.md) · [Changelog](CHANGELOG.md)
