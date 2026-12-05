# Academic work, papers, and LaTeX

Use these routes to review or summarize papers, draft manuscripts, or work through equations. Select both paper skills for requests combining analysis and writing. Use `academic-knowledge` for study notes. In general conversation, a simple definition or a request for a source link can use the default instructions.

```json
{
  "academic-paper-analysis": {
    "match": ["논문", "\\b(?:papers?|articles?|preprints?|arxiv)\\b"],
    "require": [["분석", "요약", "리뷰", "검토", "평가", "읽고", "정리", "비교", "analy[sz]", "summari[sz]", "review", "critique", "evaluate", "compare"]]
  },
  "academic-paper-writing": {
    "match": ["논문", "초록", "저널", "abstract", "research paper", "\\b(?:research|academic|scientific|journal) manuscript\\b", "(?s)^(?!.*(?:(?<![가-힣])소설|웹\\s*소설|라이트\\s*노벨|작중|\\b(?:fiction(?:al)?|light[- ]novels?|web[- ]?novels?|novel (?:manuscript|draft)|short story)\\b)).*(?:원고|\\bmanuscript\\b)"],
    "require": [["작성", "초안", "교정", "다듬", "고쳐", "편집", "윤문", "write", "draft", "revise", "edit", "polish"]]
  },
  "mathematics-latex": {
    "match": ["latex", "mathjax", "라텍스", "수식", "수학적", "증명", "미분", "방정식", "theorem", "equation", "derivation"],
    "require": [["유도", "도출", "증명\\s*(?:해|하|을 (?:작성|보여))", "정리해", "작성", "표기", "변환", "계산", "풀이", "풀어", "(?:latex|mathjax|라텍스)(?:으)?로\\s*써", "derive", "prove", "convert", "format", "solve", "typeset"]],
    "exclude": ["^(?:latex|mathjax)(?:란|가|이)?\\s*(?:뭐|무엇|란 무엇)", "^what is (?:latex|mathjax)\\??$"]
  },
  "academic-knowledge": {
    "match": ["(?:학습|공부|지식|개념)\\s*노트", "학습용", "learning note", "knowledge note", "study note", "학술.{0,5}(?:직관|개념 설명)", "(?:obsidian|옵시디언).{0,12}(?:학습|개념)", "(?:개념|직관).{0,12}(?:옵시디언|obsidian)", "(?:무엇|뭐야|뭔지|what is).{0,70}(?:옵시디언|obsidian)", "(?:옵시디언|obsidian).{0,70}(?:무엇|뭐야|뭔지|what is)"],
    "require": [["정리", "설명", "알려", "작성", "저장", "만들", "노트로", "write", "create", "turn", "explain", "summari[sz]e"]],
    "exclude": ["논문.{0,12}(?:분석|요약|리뷰)", "(?:review|summari[sz]e) (?:this|the) (?:paper|preprint)"]
  }
}
```
