---
name: vault-settings-sync
description: Reconcile shared Obsidian settings across managed vaults using the last synchronized content as the baseline.
---

1. Read the managed-vault list, exclusions and file allowlist. Separate shared settings from workspace state, bookmarks, local plugin data and independently configured vaults. Use the designated distributor for centrally managed templates or plugin files.
2. For each managed file or directory, compare its current content hash in each vault with its last synchronized state. Preview a change seen on one side or identical edits seen on several sides. Keep divergent changes pending with their paths and hashes.
3. Use the configured sync tool and its per-plugin holds or overrides. Verify affected targets by content and advance the baseline only for successful updates. Report conflicts and any pending activation separately.
