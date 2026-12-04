---
name: vault-folder-move
description: Move or rename vault content with a verified link plan, journal and rollback.
---

1. Inventory source, destination, inbound links, transclusions, aliases, headings, blocks and attachments. For a contents-only move verify the existing destination is empty. Detect collisions, unresolved references and ambiguous basenames.
2. Dry-run the move and review the per-file link rewrite plan. Flag shared attachments and unsupported references in front matter, Canvas, Dataview, drawing files and plugin data. Block apply where an unresolved item affects the move.
3. Before apply verify the target vault is closed and sync is idle. Use a recoverable backup for bulk moves, a maintenance lock, journal, reversible moves and atomic Markdown edits. Another open vault alone does not block this operation.
4. Recheck affected targets and old paths after applying. Compare the link report against baseline, report outstanding references and use the journal for rollback or resumption if interrupted.
