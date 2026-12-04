# 시각화

흐름이나 관계를 보여 주는 산출물은 Mermaid로 만든다. HTML 그래프, KPI 카드, 정량 대시보드는 HTML과 인라인 CSS를 사용한다. 사용자가 형식을 지정하면 그 형식이 우선한다. 일반 정량 분석 결과에는 산출물에 맞춰 표나 수식을 사용할 수 있다.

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
    "exclude": ["html\\s*(?:없이|빼고|제외|말고)", "without html", "no html", "mermaid로", "as (?:a )?mermaid", "python(?:으)?로", "matplotlib", "ggplot"]
  }
}
```
