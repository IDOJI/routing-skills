# Data processing and rule-based transformation

Use this route to transform raw data with supplied rules and report unmatched values, raw-value mappings, rule counts, or Parquet results. Select the same skill to review unresolved raw values or a supplied mapping in isolation. Use default instructions for a format-only Parquet conversion or a general question about transformations.

```json
{
  "rule-based-data-transformation": {
    "match": ["rule-based-data-transformation", "변환\\s*규칙", "규칙\\s*기반\\s*(?:데이터\\s*)?변환", "원문별\\s*매핑", "(?:미매칭|미변환|미해결)\\s*(?:사례|원문|값)", "\\b(?:unresolved|unmatched) raw values?\\b", "\\b(?:transformation rules?|rule[- ]based (?:data )?transformation)\\b"],
    "require": [["적용", "가공", "구현", "저장", "집계", "보고", "정리", "검토", "\\breview\\b", "apply", "implement", "\\btransform\\b", "export", "save", "report", "summari[sz]e"]]
  }
}
```
