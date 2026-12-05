# Fiction writing and technical editing

Use `writing-novel` for creative work on a novel, light novel, serialized fiction, or an established story project. The `novel-writing` workflow selects the stages the request calls for. Use `writing-technical-editing` to revise the presentation of technical prose or an answer. Simple definitions and book recommendations use the default instructions.

```json
{
  "writing-novel": {
    "match": [
      "라이트\\s*노벨|웹\\s*소설|(?:장편|단편)\\s*소설|(?<![가-힣])소설(?!가)|연재\\s*(?:물|작품)|스토리\\s*바이블",
      "작중|세계관|복선|캐릭터.{0,12}(?:관계|성장|감정선|서사)|(?:장면|회차|다음\\s*화|후속권).{0,12}(?:초고|이어\\s*(?:쓰|써)|집필)",
      "\\b(?:light[- ]novels?|web[- ]?novels?|novellas?|short stor(?:y|ies)|fiction(?:al)?|fanfic(?:tion)?|story bible|world[- ]?building|foreshadowing|novel[- ]writing|novel (?:chapters?|draft|manuscript|outline|prose|series))\\b",
      "\\b(?:a|my|the|this|our) (?:first )?novel\\b(?=\\s*(?:$|[,.!?]|['’]s\\b|about\\b|that\\b|in\\b|for\\b|with\\b))|\\bchapter\\b.{0,45}\\bof (?:my|this|the|our) story\\b",
      "\\b(?:write|draft|outline|continue) (?:a|my|this|the|our) story\\b"
    ],
    "require": [[
      "쓰기|써\\s*(?:줘|주|보)|쓰고\\s*싶|집필|연재해|초고|작성|기획|설계|구상|브레인스토밍|이어\\s*(?:쓰|써)|재작성|다듬|윤문|교정|교열|퇴고|탈고|고쳐|검토|검수|점검|평가|수정|만들|(?:짜|봐)\\s*(?:줘|주)|배치|회수|정리해",
      "\\b(?:write|writing|draft|plan|outline|brainstorm|design|continue|edit|rewrite|polish|review|revise|check|develop|build|create|start)\\b"
    ]],
    "exclude": [
      "(?:라우팅|routing-skills|agent skills?|skill\\.md).{0,24}(?:추가|구현|설치|등록|저장|검증|검토|install|register|validate)|스킬.{0,14}(?:현재\\s*)?동작.{0,8}(?:검증|검토|점검)",
      "(?:소설|라이트\\s*노벨).{0,12}(?:추천\\s*(?:목록|리스트)|읽을\\s*만한\\s*작품)|(?:추천할|읽을)\\s*만한.{0,14}(?:소설|라이트\\s*노벨)|인기.{0,12}(?:소설|라이트\\s*노벨).{0,8}(?:목록|리스트)|\\b(?:recommend|suggest) (?:some |a few )?(?:light novels|web novels|novels|books)\\b",
      "(?:소설|라이트\\s*노벨)[^.!?\\n]{0,24}에\\s*(?:관한|대한)\\s*(?:학술\\s*)?(?:논문|보고서)|\\b(?:essays?|reports?|articles?|papers?) (?:on|about) (?:[\\w-]+ ){0,4}(?:fiction|novels?|light[- ]novels?)\\b"
    ]
  },
  "writing-technical-editing": {
    "match": ["문체", "문장", "글", "설명문", "답변", "기술 문서", "humanizer", "stop slop", "prose", "technical (?:note|text|writing)"],
    "require": [["교정", "다듬", "윤문", "군더더기.{0,8}(?:줄|제거|빼)", "간결하게", "자연스럽게", "rewrite", "tighten", "polish", "edit this"]],
    "exclude": ["(?s)^(?!.*(?:기술 문서|설명문|답변|\\btechnical\\b)).*(?:(?<![가-힣])소설|웹\\s*소설|라이트\\s*노벨|작중|\\b(?:fiction(?:al)?|light[- ]novels?|web[- ]?novels?|novel (?:prose|manuscript|draft)|short story)\\b)"]
  }
}
```
