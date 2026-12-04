---
name: textbook-pdf-split
description: Split a textbook PDF at verified chapter boundaries and check both sides of each cut.
---

1. Inspect the PDF structure, total pages, source digest and any existing splits. Establish same-level chapter/part boundaries from bookmarks, an unambiguous TOC with page offset, or supplied ranges. Leave ambiguous boundaries pending.
2. Map printed numbers to physical pages and zero-based library indices. End each chapter immediately before the next peer item. Include end matter and front matter explicitly. Preserve genuine unit or appendix labels and verified chapter titles.
3. Write separate outputs and a page-range manifest. Reopen each output and verify its first heading and last pages against the source, rendering both sides of uncertain cuts. Reconcile total coverage and any intentional exclusions before reporting.
