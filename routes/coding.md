# Implementation, debugging, and testing

Use `coding-implementation` for code or feature requests and `coding-debugging` to investigate or fix errors. Include `coding-testing` when verifying a fix.

Load the language skill for the requested code, its file type, or its library. Select the source and target languages for a port, or the languages of each requested implementation. For a project whose language is implicit, inspect its files or environment. Use the general code humanizer for behavior-preserving cleanup. SAS cleanup combines it with the SAS language skill in the workflow registry. General definitions and requests for prose alone can use the default instructions.

```json
{
  "coding-implementation": {
    "match": ["코드", "함수", "스크립트", "프로그램", "기능", "알고리즘", "파이썬", "\\b(?:python|typescript|javascript|sql|api|code|functions?|scripts?|algorithms?)\\b"],
    "require": [["구현", "작성", "만들", "추가", "개발", "implement", "build", "write", "create", "add"]],
    "exclude": ["코드(?:는|를)?\\s*(?:없이|빼고|제외|말고)", "(?a:\\b(?:without (?:any )?code|no code)\\b)"]
  },
  "coding-debugging": {
    "with": ["coding-testing"],
    "match": ["디버깅", "traceback", "stack trace", "segfault", "오류", "에러", "버그", "exception", "bug", "error", "crash", "동작하지", "작동하지"],
    "require": [["디버깅", "수정", "고쳐", "해결", "원인", "재현", "디버그", "안 돼", "안되", "debug", "fix", "diagnos", "investigat", "troubleshoot", "resolve"]]
  },
  "coding-testing": {
    "match": ["테스트", "시험", "pytest", "unittest", "testthat", "(?a:\\b(?:r|python) tests?\\b)", "unit test", "regression test", "test suite", "coverage"],
    "require": [["실행", "작성", "추가", "검증", "수정", "실패", "run", "write", "add", "fix", "fail", "verify", "check"]],
    "exclude": ["(?:테스트|시험)(?:는|를)?\\s*(?:없이|빼고|생략|제외)", "\\b(?:without|skip|no)\\s+(?:any\\s+)?tests?\\b"]
  },
  "coding-r": {
    "match": [
      "(?a:\\br)(?:\\s*(?:언어|코드|스크립트|함수|패키지|로|으로|에서|과|와|을\\s*사용)|(?a:\\s+(?:code|scripts?|functions?|packages?|tests?|and python)\\b))",
      "(?a:\\b(?:in|using|with|use|to|from|and)\\s+r\\b)(?!\\s*(?:[&^]|[- ]?squared))",
      "(?a:\\b(?:rscript|rstudio|dplyr|tidyr|ggplot2?|testthat|data\\.table|renv)\\b)",
      "(?a:[\\w-]+\\.(?:r|rmd)\\b)",
      "(?a:\\br)\\s*[,/]\\s*(?:python|파이썬)"
    ],
    "require": [
      [
        "구현|작성|만들|짜\\s*(?:줘|주)|추가|개발|테스트해|수정|고쳐|디버깅|검토|리뷰|리팩터|최적화|해결|실행|검증",
        "분석해|집계|계산해|시각화|그려|변환해|적용(?:해|하)|저장해|병합해|조인해|읽어|불러와|적합해|추정해",
        "(?a:\\b(?:implement|build|make|write|create|add|fix|debug|run|review|refactor|optimi[sz]e|verify|port|convert|apply|compute|aggregate|analy[sz]e|merge|join|export)\\b)",
        "(?a:(?:^|\\b(?:please|you|to)\\s+)(?:test|plot|read|load|fit)\\b)",
        "(?a:\\b(?:code|script|function) for\\b)",
        "간소화|단순화|간결하게|리팩토|(?:중복|불필요한).{0,12}(?:제거|줄여)|(?a:\\b(?:simplify|humanize|deduplicate|clean up|streamline)\\b)",
        "코드(?:를|로)\\s*(?:보여|바꿔)"
      ]
    ],
    "exclude": [
      "코드(?:는|를)?\\s*(?:없이|빼고|제외|말고)",
      "(?a:\\b(?:without (?:any )?code|no code)\\b)",
      "(?a:\\br)\\s*(?:말고|없이|제외)",
      "(?a:\\b(?:without|instead of|rather than)\\s+r\\b)"
    ]
  },
  "coding-python": {
    "match": [
      "(?a:\\b(?:python(?:3(?:\\.\\d+)?)?|pandas|numpy|polars|matplotlib|pytest|unittest)\\b)",
      "파이썬",
      "(?a:[\\w-]+\\.py\\b)"
    ],
    "require": [
      [
        "구현|작성|만들|짜\\s*(?:줘|주)|추가|개발|테스트해|수정|고쳐|디버깅|검토|리뷰|리팩터|최적화|해결|실행|검증",
        "분석해|집계|계산해|시각화|그려|변환해|적용해|저장해|병합해|조인해|읽어|불러와|적합해|추정해",
        "(?a:\\b(?:implement|build|make|write|create|add|fix|debug|run|review|refactor|optimi[sz]e|verify|port|convert|apply|compute|aggregate|analy[sz]e|merge|join|export)\\b)",
        "(?a:(?:^|\\b(?:please|you|to)\\s+)(?:test|plot|read|load|fit)\\b)",
        "(?a:\\b(?:code|script|function) for\\b)",
        "간소화|단순화|간결하게|리팩토|(?:중복|불필요한).{0,12}(?:제거|줄여)|(?a:\\b(?:simplify|humanize|deduplicate|clean up|streamline)\\b)",
        "코드(?:를|로)\\s*(?:보여|바꿔)"
      ]
    ],
    "exclude": [
      "코드(?:는|를)?\\s*(?:없이|빼고|제외|말고)",
      "(?a:\\b(?:without (?:any )?code|no code)\\b)",
      "(?:python|파이썬)\\s*(?:말고|없이|제외)",
      "(?a:\\b(?:without|instead of|rather than)\\s+python\\b)"
    ]
  },
  "coding-humanizer": {
    "match": [
      "(?a:\\b(?:code|scripts?|functions?|classes|wrappers?|macros?|programs?|refactoring|boilerplate|python)\\b|\\w+\\.(?:py|r|sas)\\b)",
      "코드|스크립트|함수|매크로|프로그램|클래스|모듈",
      "(?a:\\b(?:data[ -]step|proc\\s+(?:sql|sort|means|compare|freq|report|glm|mixed|reg|logistic|phreg|sgplot)|ods\\s+(?:output|select|trace))\\b)",
      "(?a:%(?:macro|mend)\\b)"
    ],
    "require": [
      [
        "(?a:\\b(?:refactor|simplify|humanize|deduplicate|clean up|streamline)\\b)",
        "(?a:\\b(?:remove|reduce|eliminate)\\s+(?:\\w+ ){0,3}(?:duplication|wrappers?|dead code|boilerplate|redundancy|comments?)\\b)",
        "(?:휴머나이저|humanizer)(?:를|을)?\\s*(?:적용|사용)|(?a:\\b(?:apply|use) (?:the )?(?:(?:sas|code)[- ]){0,2}humanizer\\b)",
        "리팩[터토]|간소화|단순화|휴머나이[즈징]|간결하게|가독성.{0,8}(?:개선|높여)|(?:매크로|코드|스크립트|함수).{0,6}정리해",
        "(?:중복|불필요한|죽은 코드|과잉 설계).{0,12}(?:제거|없애|줄여|정리)"
      ]
    ],
    "exclude": [
      "코드(?:는|를)?\\s*(?:없이|빼고|제외|말고)",
      "(?a:\\b(?:without (?:any )?code|no code)\\b)"
    ]
  },
  "coding-sas": {
    "match": [
      "(?a:\\bsas\\b)(?!\\s+(?:datasets?|data files?)\\b)|(?a:\\b(?:sasjs|libname)\\b|\\w+\\.sas\\b)",
      "(?a:\\b(?:data[ -]step|proc\\s+(?:sql|sort|means|compare|freq|report|glm|mixed|reg|logistic|phreg|sgplot)|ods\\s+(?:output|select|trace))\\b)",
      "(?a:%(?:macro|mend)\\b)"
    ],
    "require": [
      [
        "작성|생성|구현|짜\\s*(?:줘|주)|만들|수정|고쳐|검토|리뷰|디버깅|실행|검증|점검|검사|분석해|적용해|집계|그려|변환해",
        "(?a:\\b(?:write|create|implement|run|review|debug|fix|check|inspect|validate|compare|analy[sz]e|summari[sz]e|port|convert|plot|format)\\b)",
        "(?a:(?:^|please\\s+|to\\s+)lint\\b)|린트해",
        "(?a:\\b(?:refactor|simplify|humanize|deduplicate|clean up|streamline)\\b)",
        "(?a:\\b(?:remove|reduce|eliminate)\\s+(?:\\w+ ){0,3}(?:duplication|wrappers?|dead code|boilerplate|redundancy|comments?)\\b)",
        "(?:휴머나이저|humanizer)(?:를|을)?\\s*(?:적용|사용)|(?a:\\b(?:apply|use) (?:the )?(?:(?:sas|code)[- ]){0,2}humanizer\\b)",
        "리팩[터토]|간소화|단순화|휴머나이[즈징]|간결하게|가독성.{0,8}(?:개선|높여)|(?:매크로|코드|스크립트|함수).{0,6}정리해",
        "(?:중복|불필요한|죽은 코드|과잉 설계).{0,12}(?:제거|없애|줄여|정리)"
      ]
    ],
    "exclude": [
      "코드(?:는|를)?\\s*(?:없이|빼고|제외|말고)",
      "(?a:\\b(?:without (?:any )?code|no code)\\b)",
      "(?a:\\b(?:shared access signature|sas (?:tokens?|urls?)|sas airlines?)\\b)",
      "(?a:\\bsas)\\s*(?:말고|제외)|(?a:\\b(?:without|instead of|rather than) sas\\b)"
    ]
  }
}
```
