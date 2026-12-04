---
name: paper-citation-counts
description: Refresh paper citation counts while preserving provider, time and previous valid values.
---

1. Resolve the publication by its verified DOI or provider work ID. Query the configured count source and check that the returned work is the same edition.
2. Store the provider, work ID, retrieval time and count in the designated fields. Treat unavailable data or a failed request separately from a reported zero. Preserve the last verified value on retrieval failure. For OpenAlex, use `cited_by_count`. Store retrieval attempts separately from successful updates.
3. Read back the changed entries and summarize successful refreshes, unchanged records and unresolved identities. Keep scheduling under the local operations policy.
