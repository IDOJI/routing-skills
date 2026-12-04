# Obsidian and skill management

Use these routes to write and edit Obsidian notes or extend routing-skills. Select `learning-to-obsidian` for saving a learning answer, `obsidian-vault-organization` for reviewing duplicates, titles, or maps of content across accumulated notes, and `paper-to-obsidian` for a paper analysis delivered as a note.

```json
{
  "obsidian-note-writing": {
    "match": ["obsidian", "옵시디언", "vault", "볼트", "(?:학습|공부|지식|개념)\\s*노트", "learning note", "knowledge note", "study note"],
    "require": [["정리", "작성", "노트로", "메모로", "저장", "만들", "다듬", "요약", "변환", "write", "turn", "convert", "save", "draft", "make"]],
    "exclude": ["obsidian\\s*(?:없이|말고)", "옵시디언\\s*(?:없이|말고)", "without obsidian", "(?:vault|볼트|옵시디언|obsidian|쌓인 노트|기존 노트|노트들).{0,32}(?:중복.{0,9}(?:검사|찾|통합|합치|합쳐)|제목 표준화|moc.{0,8}(?:생성|만들|작성)|일괄 정리|중복 후보)", "(?:vault|볼트)\\s*전체.{0,12}정리", "(?:deduplicate|consolidate|organize).{0,22}(?:vault|existing notes)", "(?:vault|existing notes).{0,24}(?:duplicates|moc|in bulk)"]
  },
  "meta-skill-creation": {
    "match": ["스킬", "skill\\.md", "agent skill", "routing-skills", "skills?\\b"],
    "require": [["추가", "작성", "만들", "수정", "갱신", "검증", "add", "write", "create", "update", "validate", "구현"]]
  },
  "obsidian-vault-organization": {
    "match": ["(?:vault|볼트|옵시디언|obsidian|쌓인 노트|기존 노트|노트들).{0,32}(?:중복.{0,9}(?:검사|찾|통합|합치|합쳐)|제목 표준화|moc.{0,8}(?:생성|만들|작성)|일괄 정리|중복 후보)", "(?:vault|볼트)\\s*전체.{0,12}정리", "(?:deduplicate|consolidate|organize).{0,22}(?:vault|existing notes)", "(?:vault|existing notes).{0,24}(?:duplicates|moc|in bulk)"],
    "exclude": ["(?:moc|중복 검사)가?\\s*(?:뭐|무엇)", "what is (?:an? )?moc"]
  }
}
```
