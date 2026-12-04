# Visualization

Use Mermaid for structural dependencies, HTML with inline CSS for card-based flows, visual pipelines, timelines and quantitative charts, and Markdown tables for simple value comparisons. Follow any explicitly requested format.

```json
{
  "visualization-mermaid": {
    "match": ["mermaid", "흐름도", "순서도", "시퀀스 다이어그램", "관계도", "flowchart", "sequence diagram", "architecture diagram"],
    "require": [["시각화", "그려", "작성", "만들", "표현", "변환", "정리", "고쳐", "수정", "보여", "draw", "render", "generate", "create", "convert", "fix", "write", "바꿔"]],
    "exclude": ["mermaid\\s*(?:없이|빼고|제외|말고)", "without mermaid", "no mermaid", "(?s)^(?!.*(?:mermaid|머메이드)).*(?:카드형\\s*(?:흐름도|순서도|플로우?\\s*차트|파이프라인)|card[- ]based (?:flow[ -]?charts?|pipelines?))"]
  },
  "visualization-html": {
    "match": ["대시보드", "(?<!플로우)(?<!플로)(?<!플로우 )(?<!플로 )차트", "인포그래픽", "그래프", "히트맵", "kpi", "dashboard", "(?<!flow )(?<!flow-)\\bcharts?\\b", "infographic", "heatmap", "html", "카드형\\s*(?:흐름도|순서도|플로우?\\s*차트|파이프라인)|card[- ]based (?:flow[ -]?charts?|pipelines?)", "타임라인|\\btimelines?\\b", "(?:파이프라인|pipeline).{0,28}(?:시각화|도식|그려|diagram|visualization)|(?:draw|visuali[sz]e|illustrate)\\b.{0,40}\\bpipeline"],
    "require": [["시각화", "그려", "작성", "만들", "표현", "변환", "보여", "plot", "draw", "render", "generate", "create", "build", "visuali[sz]e", "write", "개발", "바꿔"]],
    "exclude": ["html\\s*(?:없이|빼고|제외|말고)", "without html", "no html", "mermaid로", "as (?:a )?mermaid", "python(?:으)?로", "matplotlib", "ggplot", "(?a:\\br)(?:로|에서)", "(?a:\\b(?:in|using|with) (?:r|python|sas)\\b)(?!\\s*[&^])", "파이썬(?:으로|에서)", "(?a:\\bsas)(?:로|에서)", "(?a:\\bproc sgplot\\b)", "(?s)^(?!.*html).*(?:\\b(?:in|as|using|with) (?:an? )?mermaid\\b|(?:mermaid|머메이드)로)"]
  }
}
```
