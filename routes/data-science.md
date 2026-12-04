# 데이터 처리 · 규칙 기반 변환

제공된 규칙에 따라 원본 데이터를 변환하고 나서 미매칭 값, 원문별 매핑, 규칙별 적용 집계 또는 Parquet 결과가 필요한 작업에 사용한다. 파일 형식만 Parquet으로 바꾸는 요청이나 변환 개념을 묻는 일반 질문은 기본 지침으로 처리한다.

```json
{
  "rule-based-data-transformation": {
    "match": ["rule-based-data-transformation", "변환\\s*규칙", "규칙\\s*기반\\s*(?:데이터\\s*)?변환", "원문별\\s*매핑", "미매칭\\s*(?:사례|원문|값)", "\\b(?:transformation rules?|rule[- ]based (?:data )?transformation)\\b"],
    "require": [["적용", "가공", "구현", "저장", "집계", "보고", "정리", "apply", "implement", "transform", "export", "save", "report", "summari[sz]e"]]
  }
}
```
