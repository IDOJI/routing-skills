---
name: textbook-llm-question
description: Save a supplied textbook question and explanation with its images in the matching chapter.
---

1. Resolve the specified book and chapter from its actual folder. When no chapter is supplied, use source labels and chapter headings. Check for an exact distinctive sentence in the chapter’s LLM folder.
2. Preserve the supplied text verbatim under the source-text heading. Add any study explanation below it and flag disagreements with the textbook. Keep chapter-specific material in that chapter’s `🛰️LLM` directory.
3. Place supplied images in the chapter’s sibling `attachments` directory and embed them in the same note. Verify the note and image paths and report the destination.
