---
name: textbook-sentence-filing
description: File English and Korean sentence pairs into the correct textbook chapter notes.
---

1. Identify the input files and the actual target textbook. Match chapter numbers from paths, filenames or source labels to existing chapter directories. Hold ambiguous matches.
2. Keep source sentences and their translations paired in order. Reuse the chapter’s existing sentence note and preserve user annotations. Under the source convention the resulting filename is `문장들.md`.
3. Reconcile chapter and sentence counts, missing translations and duplicate pairs. Only perform requested source cleanup after verifying the filed content.
