---
name: anki-language-review
description: Prepare reviewed Japanese or English sentence and vocabulary rows for a staged Anki import.
---

1. Identify the source, chapter/page, language, note model and existing review table. Keep each source sentence with its translation, vocabulary or readings and locator. For Japanese, edit the canonical Markdown review table before deriving a CSV from approved rows.
2. For English use the current English pending schema. Verify field order, encoding, row counts, quoting, duplicate keys, translations and source provenance. Validate any returned review bundle in staging before replacing a pending file.
3. Test the selected deck and field mapping. Perform import only on current explicit instruction using [Anki card preparation](../anki-card-common/SKILL.md). Match existing notes, read back IDs and counts and move to completed storage only after verified import.

For a returned review ZIP, compare the staged file list, part numbering, headers and field order with the pending originals. Use the schema-specific key to check row identity, duplicate or missing rows and source provenance. In the System language profile, each part holds at most 5,000 data rows. Separate sentence and vocabulary rows, and check translations and required reading fields for placeholders. Back up the pending files and replace only validated counterparts. Report held files and unresolved rows before import.
