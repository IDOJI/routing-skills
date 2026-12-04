---
name: meta-skill-creation
description: routing-skills에 Agent Skill을 추가하거나 수정한다. 스킬 본문, 분야 라우트, 워크플로와 회귀 사례를 함께 유지할 때 사용한다.
---

1. 실제 요청 예와 의도한 산출물을 적고 유사한 기존 스킬을 확인한다.
2. [스킬 템플릿](../../templates/skill-template.md)을 사용해 `skills/<domain>-<task>/SKILL.md`를 만든다. 폴더명과 `name`을 일치시키고 `description`에 수행 작업과 적용할 상황을 적는다.
3. 재사용 가능한 절차를 본문에 두고, 상세 자료는 해당 스킬의 `references/`, 양식은 `assets/`에 둔다. 각 자료를 언제 읽는지 본문에 명시한다.
4. 해당 `routes/*.md`의 JSON에 등록하고, 필요한 경우 새 분야 링크나 워크플로를 `ROUTER.md`에 추가한다.
5. `evals/routing/cases.json`에 올바른 선택 사례와 유사하지만 선택하면 안 되는 사례를 추가한다. `python3 scripts/route.py check`와 실제 예시 요청으로 확인한다.
