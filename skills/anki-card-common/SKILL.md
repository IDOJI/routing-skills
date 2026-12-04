---
name: anki-card-common
description: Prepare or update traceable Anki cards from source notes using verified deck and field mappings.
---

1. Read the source note and applicable subject rules. Use one recall target per card, a concise answer and the original source anchor. Draft cards or a review table in the source note. Preserve the stable problem ID across edits.
2. Inspect actual deck, model, field mapping, existing note IDs, media and templates. Prepare import-ready data by default. Import only on an explicit current request for import and a verified mapping. Use the supported UI or AnkiConnect. Leave the collection database, AnkiWeb sync and unrelated templates alone.
3. Match updates by stable ID or verified note ID before creating anything. After import query Anki again for the actual note/card IDs, deck, fields and media. Write verified results into the source sync block and retain unresolved rows for review.
