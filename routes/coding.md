# 구현 · 디버깅 · 테스트

기능 추가나 코드 구현은 `coding-implementation`, 오류 조사나 수정은 `coding-debugging`을 사용한다. 실패한 동작을 수정할 때는 재검증을 위해 `coding-testing`을 함께 선택한다. 일반 개념 설명은 기본 지침으로 처리한다.

```json
{
  "coding-implementation": {
    "match": ["코드", "함수", "스크립트", "프로그램", "기능", "알고리즘", "파이썬", "\\b(?:python|typescript|javascript|sql|api|code|functions?|scripts?|algorithms?)\\b"],
    "require": [["구현", "작성", "만들", "추가", "개발", "implement", "build", "write", "create", "add"]],
    "exclude": ["코드\\s*(?:없이|빼고|제외)", "without (?:any )?code", "no code"]
  },
  "coding-debugging": {
    "with": ["coding-testing"],
    "match": ["디버깅", "traceback", "stack trace", "segfault", "오류", "에러", "버그", "exception", "bug", "error", "crash", "동작하지", "작동하지"],
    "require": [["디버깅", "수정", "고쳐", "해결", "원인", "재현", "디버그", "안 돼", "안되", "debug", "fix", "diagnos", "investigat", "troubleshoot", "resolve"]]
  },
  "coding-testing": {
    "match": ["테스트", "시험", "pytest", "unittest", "unit test", "regression test", "test suite", "coverage"],
    "require": [["실행", "작성", "추가", "검증", "수정", "실패", "run", "write", "add", "fix", "fail", "verify", "check"]],
    "exclude": ["(?:테스트|시험)(?:는|를)?\\s*(?:없이|빼고|생략|제외)", "\\b(?:without|skip|no)\\s+(?:any\\s+)?tests?\\b"]
  }
}
```
