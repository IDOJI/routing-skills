# routing-skills

Codex, ChatGPT, Obsidian에서 공통으로 참조하는 개인용 AI 지침 저장소입니다. 프로젝트에는 업무별 지침을 두고, 여러 곳에서 재사용하는 작업 절차는 이 저장소에서 관리합니다.

## 클라우드에서 실행

체크아웃의 루트에서 Python 3.10 이상으로 실행합니다. 외부 패키지와 API 키 없이 파일 선택, 지침 출력, 라우팅 검증이 가능합니다.

```bash
cd /workspace/routing-skills
python3 scripts/route.py route '이 논문을 분석하고 Obsidian 노트로 정리해 줘.'
python3 scripts/route.py route 'Python 코드의 오류를 수정해 줘.' --context
python3 scripts/route.py check
```

첫 명령은 `paper-to-obsidian` 워크플로와 논문 분석·노트 작성 스킬을 선택합니다. 두 번째 명령은 공통 정책과 디버깅·테스트 스킬의 Markdown 원문을 출력합니다. 예상과 다른 스킬을 선택하면 `--skill 이름`을 반복하거나 `--workflow 이름`으로 명시할 수 있습니다.

CLI는 분야 문서에 저장된 한국어·영어 패턴을 적용합니다. 의미가 비슷한 표현도 다른 결과가 나올 수 있습니다. `--context`는 에이전트에 넣을 지침을 출력하며, 답변 생성과 파일 저장은 그 지침을 적용하는 에이전트가 담당합니다.

## 에이전트에서 사용

| 환경 | 연결 지침 | 적용 방법 |
| --- | --- | --- |
| Codex | [AGENTS.md](adapters/codex/AGENTS.md) | 프로젝트의 기존 `AGENTS.md`에 연결 문단을 추가 |
| ChatGPT | [사용자 지침](adapters/chatgpt/custom-instructions.md) | GitHub에 게시한 후 사용자 지침에 붙여넣기. 클라우드 버전을 먼저 확인하려면 프로젝트의 소스에 Markdown 파일을 업로드하고 로컬 소스 사용 문단을 유지 |
| Obsidian | [AGENTS.md](adapters/obsidian/AGENTS.md) | Vault의 기존 `AGENTS.md`에 추가하고 에이전트가 체크아웃을 읽을 수 있는 경로 사용 |

ChatGPT의 GitHub 조회는 사용할 수 있는 도구와 원격 파일 접근에 의존합니다. Codex와 Obsidian의 연결 지침은 경로를 통해 파일을 읽는 방식입니다. 플랫폼에서 스킬을 네이티브로 탐색하게 하려면 사용하는 플랫폼의 스킬 경로에 별도로 등록합니다.

Mac에서 GitHub 게시본을 사용할 때는 다음과 같이 체크아웃하고, 필요한 경우 어댑터에서 실제 경로를 지정합니다.

```bash
git clone https://github.com/IDOJI/routing-skills.git ~/Developer/routing-skills
```

## 스킬 추가

1. [스킬 템플릿](templates/skill-template.md)으로 `skills/<domain>-<task>/SKILL.md`를 만듭니다. 폴더명과 front matter의 `name`을 일치시킵니다.
2. 기존 [분야 라우트](ROUTER.md#분야-라우트)에 등록합니다. 새 분야라면 라우트 파일을 추가하고 `ROUTER.md`에 연결합니다. `match`는 하나 이상 일치해야 하는 패턴, `require`는 각각 적어도 하나가 일치할 패턴 그룹, `exclude`는 선택을 취소하는 패턴입니다. 함께 적용할 스킬은 `with`에 둡니다.
3. 여러 스킬을 순서대로 써야 하는 경우 워크플로를 추가하고 `ROUTER.md`에 필수 스킬과 적용 순서를 등록합니다.
4. [회귀 사례](evals/routing/cases.json)에 선택해야 할 요청과 비슷하지만 선택하면 안 되는 요청을 추가하고 `python3 scripts/route.py check`를 실행합니다.

[스킬 작성 절차](skills/meta-skill-creation/SKILL.md) · [변경 이력](CHANGELOG.md)
