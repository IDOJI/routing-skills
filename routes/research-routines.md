# Research libraries, analysis records and presentations

Select the requested research operation. Bibliographic identity, catalog filing, citation counts and links between held works are distinct tasks. Follow the local library's identity, authorization and storage policies when applying changes.

```json
{
  "data-analysis-note-writing": {
    "match": ["데이터 정리 노트 규칙|(?:데이터|전처리|병합|QC|검증|모델링).{0,35}(?:결과|과정).{0,25}(?:노트|옵시디언)|(?:QC|data processing|analysis step).{0,30}(?:note|vault)|(?:옵시디언|노트).{0,25}(?:전처리|병합|QC|모델링).{0,20}결과|(?:document|write).{0,18}(?:a |the )?(?:processing|QC) (?:step|results)"],
    "require": [["데이터 정리 노트 규칙|작성|정리|기록|저장|write|document|record"]]
  },
  "paper-download": {
    "match": ["논문\\s*(?:검색식|검색 전략)|문헌\\s*검색(?:식| 전략)|(?:PubMed|OpenAlex|Web of Science).{0,20}(?:검색식|query|search strategy)|literature search strateg"],
    "require": [["만들|작성|짜|수립|검색해|설계|build|design|draft|develop|translate"]]
  },
  "paper-metadata-qc": {
    "match": ["Zotero|조테로"],
    "require": [["메타데이터.{0,14}(?:검수|검증|점검)|(?:검수|검증).{0,14}메타데이터|(?:verify|audit|check).{0,20}(?:metadata|attachments?)"]]
  },
  "paper-organize": {
    "match": ["Zotero|조테로|논문\\s*(?:카탈로그|catalog)|paper catalog"],
    "require": [["카탈로그.{0,14}(?:반영|정리|저장)|(?:논문|metadata).{0,20}(?:볼트|옵시디언).{0,12}(?:정리|저장)|materialize|catalog.{0,12}entr(?:y|ies)|논문 정리 루틴"]]
  },
  "paper-journal-classification": {
    "match": ["저널.{0,14}(?:Q등급|분야 분류|사분위)|journal.{0,15}quartile"],
    "require": [["분류|검증|매칭|기록|classif|assign|verify"]]
  },
  "paper-reference-linking": {
    "match": ["(?:보유 논문|논문 간|라이브러리).{0,20}(?:참고문헌|인용 관계)|(?:cited works|references).{0,20}(?:library|held papers)|논문.{0,14}참고문헌"],
    "require": [["연결|매칭|대조|match|link"]]
  },
  "paper-citation-counts": {
    "match": ["(?:논문|paper).{0,18}(?:인용 횟수|인용 수|citation counts?)|citation counts?.{0,30}(?:papers?|publications?)"],
    "require": [["갱신|업데이트|기록|refresh|update"]]
  },
  "paper-publication-watch": {
    "match": ["(?:arXiv|프리프린트|preprints?).{0,24}(?:정식 게재|출판처|journal publication|publication status)|(?:journal publication|publication status).{0,30}preprints?"],
    "require": [["확인|검증|분류|check|verify|update"]]
  },
  "journal-club-prep": {
    "match": ["저널\\s*클럽|journal club"],
    "require": [["준비|발표.{0,8}만들|prepare|plan"]]
  },
  "pdf-evidence-answer": {
    "match": ["PDF.{0,20}(?:근거|만으로|안에서만)|(?:only|solely).{0,15}(?:this|the|supplied) PDF"],
    "require": [["답해|답변해|설명해|찾아|answer|explain"]]
  },
  "analysis-dataset-merge": {
    "match": ["분석.{0,12}(?:데이터셋|데이터 세트)|analysis (?:dataset|spine)|spine dataset"],
    "require": [["병합|조인|merge|join"]]
  },
  "research-talk-outline": {
    "match": ["여러\\s*논문|다논문|multi.paper|multiple papers"],
    "require": [["발표.{0,14}(?:구성|준비|슬라이드)|(?:talk|presentation|slide) outline"]]
  },
  "clinical-manuscript-review": {
    "match": ["(?:임상|empirical|clinical).{0,16}(?:원고|논문|manuscript)|clinical manuscript"],
    "require": [["투고 전|정합성|체크리스트|submission audit|pre.submission|consistency|audit.{0,30}manuscript|before submission"]]
  },
  "sas-ondemand-roundtrip": {
    "match": ["SAS\\s*OnDemand"],
    "require": [["코드 관리|실행 결과.{0,12}회수|round.trip|collect.{0,16}(?:results|logs)"]]
  },
  "paper-source-wiki": {
    "match": ["(?:논문|paper).{0,25}(?:위키|wiki)|(?:위키|wiki).{0,18}(?:논문 출처|paper evidence)"],
    "require": [["저장|추출|반영|extract|add|integrate"]],
    "with": ["personal-wiki-extract"]
  },
  "reviewer-response-matrix": {
    "match": ["리뷰어|심사\\s*의견|reviewer (?:feedback|comments?|responses?)|response matrix"],
    "require": [["대응표|답변서|답변표|응답.{0,10}(?:작성|정리)|답변.{0,10}(?:작성|정리)|response matrix|draft.{0,26}(?:response|repl)|point.by.point"], ["만들|작성|정리|구성|build|prepar|draft|turn|create|respond"]]
  },
  "research-results-storyboard": {
    "match": ["(?:표|그림).{0,24}(?:스토리보드|storyboard)|(?:figure|table).{0,30}storyboard|storyboard.{0,30}(?:figure|table)"],
    "require": [["만들|구성|설계|짜|build|plan|draft|design"]]
  },
  "statistical-methods-paper": {
    "match": ["통계(?:적|학)?\\s*방법론\\s*논문|statistical method(?:s|ology|ological)? (?:paper|article)|statistical methodology paper"],
    "require": [["정밀|요약|분석|정리|summari[sz]|analy[sz]|critique"]]
  },
  "bayesian-prior-extraction": {
    "match": ["사전\\s*분포|(?:model |Bayesian )?priors?\\b"],
    "require": [["모수별|추출|초매개변수.{0,10}(?:정리|기록)|extract|tabulate"]]
  },
  "research-pandoc-slides": {
    "match": ["Pandoc"],
    "require": [["슬라이드|발표자료|발표 자료|PPTX|slides?"], ["생성|만들|작성|변환|슬라이드로|convert|build|draft|create|export"]]
  },
  "clinical-text-anonymization": {
    "match": ["(?:임상|의료|환자).{0,24}(?:텍스트|기록|문서|원문|서술)|(?:clinical|medical|patient) (?:text|narrative|record|document)"],
    "require": [["익명화|비식별|anonymi[sz]e|de.identif"]]
  },
  "paper-watch-fulltext-qc": {
    "match": ["Paper\\s*Watch|(?:논문\\s*PDF|paper PDF).{0,20}(?:원문|본문|full[ -]?text)|full[ -]?text.{0,45}paper PDF"],
    "require": [["(?:원문|본문|full[ -]?text).{0,24}(?:검수|검증|대조|QC|audit|verif)|(?:audit|verify|check).{0,24}full[ -]?text"]]
  },
  "sas-project-layout": {
    "match": ["SAS.{0,35}(?:프로젝트|포트폴리오|project|portfolio)"],
    "require": [["(?:폴더|디렉터리).{0,15}(?:번호|prefix|접두)|number.{0,18}(?:folder|director)|(?:numbered|ordered) (?:layout|folders?)"]]
  }
}
```
