# Visualization

Use Mermaid for flows and relationships. Use HTML and inline CSS for HTML charts, KPI cards, and quantitative dashboards. Follow any format the user specifies. Tables and equations can be appropriate for general quantitative results.

```json
{
  "visualization-mermaid": {
    "match": ["mermaid", "흐름도", "순서도", "시퀀스 다이어그램", "관계도", "flowchart", "sequence diagram", "architecture diagram"],
    "require": [["시각화", "그려", "작성", "만들", "표현", "변환", "정리", "고쳐", "수정", "보여", "draw", "render", "generate", "create", "convert", "fix", "write", "바꿔"]],
    "exclude": ["mermaid\\s*(?:없이|빼고|제외|말고)", "without mermaid", "no mermaid"]
  },
  "visualization-html": {
    "match": ["대시보드", "차트", "인포그래픽", "그래프", "히트맵", "kpi", "dashboard", "chart", "infographic", "heatmap", "html"],
    "require": [["시각화", "그려", "작성", "만들", "표현", "변환", "보여", "plot", "draw", "render", "generate", "create", "build", "visuali[sz]e", "write", "개발", "바꿔"]],
    "exclude": ["html\\s*(?:없이|빼고|제외|말고)", "without html", "no html", "mermaid로", "as (?:a )?mermaid", "python(?:으)?로", "matplotlib", "ggplot", "(?a:\\br)(?:로|에서)", "(?a:\\b(?:in|using|with) (?:r|python|sas)\\b)(?!\\s*[&^])", "파이썬(?:으로|에서)", "(?a:\\bsas)(?:로|에서)", "(?a:\\bproc sgplot\\b)"]
  }
}
```
