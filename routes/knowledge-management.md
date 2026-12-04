# Obsidian · 스킬 관리

Obsidian 노트를 기록하거나 다듬는 작업과 routing-skills 자체를 확장하는 작업을 다룬다. 논문 분석과 Obsidian 정리를 함께 요청하면 `paper-to-obsidian`을 선택한다.

```json
{
  "obsidian-note-writing": {
    "match": ["obsidian", "옵시디언", "vault", "볼트"],
    "require": [["정리", "작성", "노트로", "메모로", "저장", "만들", "다듬", "요약", "변환", "write", "turn", "convert", "save", "draft", "make"]],
    "exclude": ["obsidian\\s*(?:없이|말고)", "옵시디언\\s*(?:없이|말고)", "without obsidian"]
  },
  "meta-skill-creation": {
    "match": ["스킬", "skill\\.md", "agent skill", "routing-skills", "skills?\\b"],
    "require": [["추가", "작성", "만들", "수정", "갱신", "검증", "add", "write", "create", "update", "validate", "구현"]]
  }
}
```
