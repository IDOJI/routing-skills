---
name: ebook-library-organize
description: Normalize ebook filenames and file a supplied library by series or subject.
---

1. Inventory books separately from directories. Match titles, authors, publication years and named series using embedded metadata and the supplied listing. Flag ambiguous metadata before moving a book.
2. Build a rename map using Title (Author, Year), omitting unknown components and retaining the extension. Use the designated series shelf where applicable and the appropriate subject shelf otherwise.
3. Preflight name collisions on the target filesystem. Check size and content hashes before calling files duplicates. Preserve distinct editions and apply only the requested moves or duplicate removals. Reconcile the inventory against the resulting paths.
