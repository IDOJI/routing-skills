---
name: vault-note-restore
description: Recover a specified vault note, heading or block from a verified backup revision.
---

1. Identify the vault, relative note path, requested revision and scope. Follow its backup profile to locate the note in history, accounting for renames. For a block, locate its ID or heading and the adjacent text in both versions.
2. Restore the selected revision into a fresh directory outside the live vault using the configured restore tool. Verify the extracted content against the backup manifest or stored object. Preserve the current note before editing it.
3. Apply the requested range only. If two blocks match, show their locators for a choice. Compare the resulting diff against the requested boundaries and record the revision, affected note, and any recovery copy.
