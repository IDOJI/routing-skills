# Technical editing

Use `writing-technical-editing` to revise the presentation of supplied prose or an answer. For a new learning explanation, the academic skill already covers concise writing.

```json
{
  "writing-technical-editing": {
    "match": ["문체", "문장", "글", "설명문", "답변", "기술 문서", "humanizer", "stop slop", "prose", "technical (?:note|text|writing)"],
    "require": [["교정", "다듬", "윤문", "군더더기.{0,8}(?:줄|제거|빼)", "간결하게", "자연스럽게", "rewrite", "tighten", "polish", "edit this"]]
  }
}
```
