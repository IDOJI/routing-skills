---
name: folder-emoji-audit
description: Audit and apply the vault’s folder prefix conventions while preserving paths and references.
---

1. Read the target vault’s current prefix order, depth rules and explicit exceptions. Identify common folders, LLM folders and fixed attachment directories. Preserve the non-prefix portion of each name.
2. Build an old-to-new path map with collision and ambiguous-link checks. Keep the name `attachments` fixed while accounting for its changed parent path. Show the dry-run plan.
3. For approved changes use the [vault move procedure](../vault-folder-move/SKILL.md), including closed-target and idle-sync checks. Rename descendants before parents. Verify rewritten embeds, linked assets and paths in code or HTML. Report residual old-path hits and classify exceptions.
