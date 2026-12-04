---
name: network-resume
description: Resume a previously authorized transfer after its network condition changes, using the local transfer policy.
---

1. Identify the pending operation, approved source and destination, size of the entire job, progress checkpoint and applicable network limits. Read the target's local policy for metered connections and batch limits.
2. Use current connection evidence, including the user's confirmation for this connection. Preserve the existing scope. If the network condition still holds the job, record the outstanding work and resume condition in the configured queue.
3. On resumption compare already transferred items to their expected size or digest, retry only incomplete batches and verify the destination. Record the remaining checkpoint on interruption and close the pending entry only after verification.
