# Textbooks, exercises and language study

Choose by deliverable: file intake, chapter splitting, page extraction, exercise editing, card preparation or study practice. Read the target's local profile before applying subject-specific schemas, folder conventions or import settings.

```json
{
  "textbook-llm-question": {
    "match": ["(?:교재|챕터|CH\\s*\\d+).{0,45}(?:LLM|개념 설명|이 설명)|(?:chapter|textbook).{0,30}LLM|(?:LLM|개념 설명).{0,30}(?:챕터|CH\\s*\\d+|chapter)|(?:교재|챕터|CH\\s*\\d+).{0,20}(?:질문|답변)"],
    "require": [["저장|넣어|기록|save|capture"]],
    "exclude": ["(?:LLM|생성).{0,10}(?:문제|연습문제|exercises?)"]
  },
  "problem-note-edit": {
    "match": ["문제\\s*노트|exercise notes?|problem notes?"],
    "require": [["정답.{0,8}(?:숨|접)|선택지.{0,8}(?:강조|하이라이트)|빈칸.{0,8}백틱|hide.{0,12}answers?|format.{0,12}(?:choices|blanks)"]]
  },
  "llm-textbook-problem": {
    "match": ["(?:교재|textbook).{0,25}(?:LLM|생성|generated).{0,12}(?:문제|exercise|problem)|LLM\\s*출제\\s*문제|generated textbook (?:exercises?|problems?)|(?=.*(?:출제|생성|만들))(?:수학|통계).{0,14}(?:연습)?문제|(?i:generate|design).{0,30}(?:math|statistics) (?:practice )?(?:problems|exercises)"],
    "require": [["저장|넣|정리|save|store|출제|생성|generate|design"]]
  },
  "anki-card-common": {
    "match": ["Anki|안키"],
    "require": [["카드.{0,16}(?:생성|만들|준비|수정)|(?:prepare|create|update).{0,18}(?:cards?|deck)|(?:import|가져오기).{0,12}(?:실행|해\\s*줘)|카드.{0,16}(?:만들어|제작)|(?:만들|생성).{0,8}카드|카드.{0,8}만들"]]
  },
  "textbook-pdf-split": {
    "match": ["(?:교재|textbook|book).{0,18}(?:PDF|챕터|chapter)|(?:split|분할).{0,20}(?:교재|textbook)"],
    "require": [["쪼개|분할|나눠|나누|split"]]
  },
  "textbook-scan-ocr-pdf": {
    "match": ["스캔\\s*(?:이미지|교재|폴더)|교재\\s*스캔|textbook scans?|scanned pages"],
    "require": [["PDF.{0,12}(?:만들|생성|합쳐)|OCR.{0,12}(?:해|추가|처리)|combine|assemble|make.{0,12}PDF|add OCR"]]
  },
  "textbook-pdf-extract": {
    "match": ["(?:교재|textbook).{0,25}(?:PDF|쪽|페이지)|(?:extract|convert).{0,25}textbook"],
    "require": [["노트화|노트로|텍스트.{0,10}추출|본문.{0,10}추출|study notes|extract.{0,18}(?:text|figures)"]]
  },
  "textbook-file-organize": {
    "match": ["(?:교재|textbook).{0,12}(?:파일|백업|archive|files?)"],
    "require": [["정리|백업해|표준화|organize|back up|normalize"]]
  },
  "textbook-exam-router": {
    "match": ["교재.{0,12}(?:루틴|시험자료)|기출.{0,8}(?:시험지|문제지|자료)|past exam (?:papers?|files?)|textbook intake|교재.{0,20}(?:북마크|아웃라인|노트.{0,8}(?:파일명|제목))|textbook.{0,18}(?:bookmarks?|untitled notes)"],
    "require": [["적용|정리|분류|진행|file|organize|process|붙여|제목.{0,6}달|추가|만들|title|add"]]
  },
  "textbook-toc-folders": {
    "match": ["교재.{0,15}목차|교재.{0,15}폴더 구조|textbook.{0,20}(?:contents|TOC)"],
    "require": [["폴더.{0,12}(?:생성|만들|구성)|(?:build|create).{0,30}folder"]]
  },
  "daily-study-rules": {
    "match": ["TOEFL.{0,16}(?:speaking|interview)|토플.{0,12}(?:스피킹|인터뷰)|Take an Interview|매일 공부 규칙"],
    "require": [["연습|시작|진행|practice|coach|start|매일 공부 규칙"]]
  },
  "japanese-reading-note": {
    "match": ["일본어.{0,24}(?:독해|후리가나)|Japanese.{0,20}(?:reading notes?|furigana)"],
    "require": [["정리|붙여|만들|번역|format|annotate|add"]]
  },
  "english-parallel-reading": {
    "match": ["영어.{0,22}(?:한국어|문장별|번갈아)|영한.{0,12}(?:대역|문장별)|English.{0,24}Korean"],
    "require": [["문장별.{0,8}해석|번갈아|교대|대역.{0,8}(?:만들|작성)|interleave|align|sentence.by.sentence"]]
  },
  "anki-language-review": {
    "match": ["(?:일본어|영어|Japanese|English).{0,30}(?:Anki|안키)|(?:Anki|안키).{0,24}(?:일본어|영어|Japanese|English)", "Anki.{0,30}(?:review(?:ed)? (?:ZIP|bundle)|검수.{0,6}ZIP)|(?:검수.{0,6}ZIP|review(?:ed)? (?:ZIP|bundle)).{0,22}Anki"],
    "require": [["검수 표|검수표|pending|CSV|review table|(?:ZIP|bundle).{0,16}(?:검증|검수|점검)|(?:validate|check|verify).{0,30}(?:ZIP|bundle)"]],
    "with": ["anki-card-common"]
  },
  "english-exercise-notes": {
    "match": ["영어.{0,22}(?:객관식|빈칸 문제)|English.{0,16}(?:multiple.choice|gap.fill)"],
    "require": [["저장|나눠|정리|split|save|organize"]]
  },
  "lean-proof-check": {
    "match": ["Lean\\s*4|mathlib"],
    "require": [["증명.{0,15}(?:검증|확인|형식화)|(?:verify|formalize|check).{0,20}(?:proof|theorem)"]]
  },
  "english-reading-capture": {
    "match": ["영어.{0,15}읽을\\s*거리|영어.{0,12}읽기 자료|English reading passage"],
    "require": [["저장|문제.{0,8}만들|save|capture"]]
  },
  "textbook-sentence-filing": {
    "match": ["교재.{0,25}(?:영어 문장|문장들)|textbook.{0,25}sentence pairs|sentence pairs.{0,30}textbook"],
    "require": [["저장|넣어|배치|file|save"]]
  },
  "anki-kanji-headings": {
    "match": ["한자.{0,22}(?:heading|헤딩|H2|훈음)|kanji.{0,20}heading"],
    "require": [["뜻풀이|보강|add.{0,12}gloss|annotate"]]
  },
  "exercise-note-split": {
    "match": ["묶음\\s*(?:연습)?문제|(?:문제|연습문제).{0,12}(?:노트|문제별|개별)|(?:노트|OCR).{0,20}문제|(?:exercise|problem|workbook|question).{0,20}(?:notes?|bundle)|(?:notes?|bundle).{0,25}(?:exercise|problem|questions?)"],
    "require": [["쪼개|분할|나눠|분리|split|separate"]]
  },
  "vault-math-delimiters": {
    "match": ["(?:수학|수식).{0,24}(?:노트|볼트).{0,28}(?:수식|구분자)|(?:수식\\s*구분자|display[ -]math delimiters?)"],
    "require": [["점검|검사|고쳐|정규화|audit|check|normalize|fix"]]
  },
  "kanji-textbook-notes": {
    "match": ["한자암기박사|한자\\s*교재|kanji (?:textbook|workbook)|획순\\s*(?:그림|도식)|stroke.order (?:diagram|crop)"],
    "require": [["OCR.{0,12}(?:분할|정리)|노트화|정리해|크[롭랍]|추가해|crop|split|turn.{0,40}notes|prepare"]],
    "exclude": ["(?:교재|한자암기박사).{0,8}(?:없는|밖)|off.book kanji|kanji outside (?:the |this )?(?:workbook|textbook)"]
  },
  "kanji-mnemonic-note": {
    "match": ["새(?:로운)?\\s*한자|교재에?\\s*없는\\s*한자|(?:new|off.book|outside the workbook) kanji|한자.{0,10}암기법"],
    "require": [["추가|저장|암기법.{0,12}(?:만들|작성)|add|file|save|create"]]
  },
  "lecture-transcript-notes": {
    "match": ["(?:강의|발표).{0,12}(?:녹취|녹음|전사)|(?:lecture|class) (?:recording|transcript)"],
    "require": [["주제별|노트로|요약|정리|summari[sz]|organize|turn.{0,75}notes"]]
  },
  "teps-session-archive": {
    "match": ["(?:Weekly\\s*)?TEPS|텝스"],
    "require": [["(?:문제|회차|session|questions?).{0,20}(?:저장|정리|archive|save)|(?:archive|save|file).{0,30}(?:session|questions?)"]]
  },
  "toefl-reading-practice": {
    "match": ["토플\\s*리딩|TOEFL reading"],
    "require": [["연습|루틴.{0,8}(?:진행|적용|시작)|지문.{0,15}정리|오답.{0,10}정리|practice|coach|organize|work through"]]
  },
  "center-exam-section-split": {
    "match": ["센터영어분할|센터시험\\s*영어|(?:English.{0,12}Center (?:Test|Exam)|Center (?:Test|Exam).{0,12}English)"],
    "require": [["센터영어분할|유형별|대문항별|split|separate"], ["센터영어분할|나눠|분할|쪼개|split|separate"]]
  },
  "subtitle-study-cards": {
    "match": ["(?:영어\\s*자막|영어\\s*대사|English (?:subtitles|captions)|subtitle transcript)|(?:자막|subtitles?).{0,30}(?:Anki|안키)"],
    "require": [["카드.{0,10}(?:만들|생성)|CSV.{0,10}(?:만들|변환)|(?:make|create|convert|turn).{0,55}(?:cards?|CSV)"]]
  },
  "japanese-column-archive": {
    "match": ["일본어\\s*칼럼|천성인어|일본어\\s*칼럼\\s*블로그|Japanese (?:newspaper |blog )?columns?"],
    "require": [["저장|스크랩|아카이브|archive|capture|save"]]
  }
}
```
