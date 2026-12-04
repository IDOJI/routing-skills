---
name: paper-metadata-qc
description: Verify Zotero bibliographic identity and PDF attachment provenance before cataloging.
---

1. Check for an existing matching parent and attachment. Compare the first two PDF pages, the citation manager record and the issuing authority’s exact record (including arXiv for arXiv identifiers). Check title, authors, date, type, DOI and version.
2. Preserve parent/attachment keys, file digest, link mode, actual file path, collections and citation key. Keep conflicts in review. For a DOI-less item require strong title and author evidence. Handle source-only records under the library’s verified provenance policy.
3. Use the supported API or UI for approved changes. Never write directly to the live database. Re-read the final parent, attachment and metadata to verify identity and report unresolved duplicates or conflicts.
