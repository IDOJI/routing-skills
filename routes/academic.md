# 학술 · 논문 · LaTeX

논문 내용의 평가나 요약, 논문 원고 작성, 상세 수식 작업에 적용한다. 기존 논문을 평가하면서 원고를 작성하는 복합 요청이면 두 스킬을 함께 선택한다. 간단한 개념 설명이나 출처 링크 요청은 기본 답변으로 처리한다.

```json
{
  "academic-paper-analysis": {
    "match": ["논문", "\\b(?:papers?|articles?|preprints?|arxiv)\\b"],
    "require": [["분석", "요약", "리뷰", "검토", "평가", "읽고", "정리", "비교", "analy[sz]", "summari[sz]", "review", "critique", "evaluate", "compare"]]
  },
  "academic-paper-writing": {
    "match": ["논문", "원고", "초록", "저널", "manuscript", "abstract", "research paper"],
    "require": [["작성", "초안", "교정", "다듬", "고쳐", "편집", "윤문", "write", "draft", "revise", "edit", "polish"]]
  },
  "mathematics-latex": {
    "match": ["latex", "mathjax", "라텍스", "수식", "수학적", "증명", "미분", "방정식", "theorem", "equation", "derivation"],
    "require": [["유도", "도출", "증명\\s*(?:해|하|을 (?:작성|보여))", "정리해", "작성", "표기", "변환", "계산", "풀이", "풀어", "(?:latex|mathjax|라텍스)(?:으)?로\\s*써", "derive", "prove", "convert", "format", "solve", "typeset"]],
    "exclude": ["^(?:latex|mathjax)(?:란|가|이)?\\s*(?:뭐|무엇|란 무엇)", "^what is (?:latex|mathjax)\\??$"]
  }
}
```
