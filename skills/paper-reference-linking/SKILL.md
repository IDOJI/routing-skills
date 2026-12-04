---
name: paper-reference-linking
description: Link cited works to held library items with verified edition and reference evidence.
---

1. Resolve the citing item and edition. Obtain its referenced works from the approved bibliographic provider. Where available, compare the same edition’s JATS references. Limit any permitted local PDF inspection to the reference section. Use OpenAlex `referenced_works` for the outgoing list. Citation counts and related-work suggestions describe different relationships.
2. Match reference IDs or DOIs to held items. Track citing and cited stable IDs, direction, evidence source and uncertain matches. Keep title-only or conflicting candidates pending.
3. Verify forward and reverse links and deduplicate edges on rerun. Report coverage and unresolved references separately from citation counts.
