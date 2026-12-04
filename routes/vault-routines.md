# Vault and source management

Capture source material, integrate knowledge, maintain references during moves, or archive work. For a chapter-specific answer use the study routines instead. A follow-up inherits the previously selected topic and task.

```json
{
  "llm-knowledge-save": {
    "match": ["(?:LLM|AI).{0,35}(?:지식|개념|설명|답변)|개념\\s*설명|단권화|LLM (?:answer|explanation|knowledge)|LLM\\s*지식"],
    "require": [["저장|단권화해|합쳐|consolidat|save|capture|반영"]],
    "exclude": ["(?:교재|챕터|CH\\s*\\d+|chapter|textbook).{0,45}(?:LLM|개념 설명|이 설명)","(?:LLM|개념 설명).{0,30}(?:챕터|CH\\s*\\d+|chapter).{0,12}(?:저장|save)"]
  },
  "personal-wiki-extract": {
    "match": ["wiki-extract|개인\\s*(?:위키|wiki)|개념\\s*위키|personal wiki|concept wiki|나만의\\s*(?:wiki|위키)"],
    "require": [["wiki-extract|추출|만들|구축|반영|extract|build|integrate|저장|save"]]
  },
  "vault-folder-move": {
    "match": ["(?:볼트|옵시디언|vault|obsidian).{0,30}(?:폴더|파일|folder|file)|(?:move|rename).{0,30}(?:vault|obsidian)|(?:파일|폴더).{0,15}(?:이동|옮|이름 변경).{0,20}(?:볼트|옵시디언)"],
    "require": [["이동|옮|이름\\s*변경|rename|move"]]
  },
  "folder-emoji-audit": {
    "match": ["폴더.{0,14}이모지|folder.{0,16}emoji|emoji.{0,16}folder"],
    "require": [["적용|점검|정리|감사|검사|audit|apply|normalize"]],
    "with": ["vault-folder-move"]
  },
  "history-vault-storage": {
    "match": ["(?:대화|작업|스레드|실행).{0,20}(?:히스토리|History)|(?:히스토리|History).{0,20}(?:대화|작업 기록)|(?:thread|run history|conversation).{0,20}archive|(?:conversation|thread|run).{0,30}history vault|history vault.{0,30}(?:conversation|thread|run)"],
    "require": [["저장|기록해|남겨|보관|archive|save"]]
  },
  "chat-source-capture": {
    "match": ["ChatGPT.{0,18}(?:채팅|대화|공유 링크|conversation)|채팅\\s*원문"],
    "require": [["저장|보관|capture|archive|save"]]
  },
  "youtube-download": {
    "match": ["유튜브|YouTube|영상.{0,8}음성"],
    "require": [["다운로드|MP3.{0,8}(?:저장|추출)|download|save.{0,10}(?:video|audio)"]]
  },
  "vault-note-restore": {
    "match": ["(?:옵시디언|볼트|vault|Obsidian).{0,45}(?:노트|블록|블럭|문단|구간|note|block|paragraph)|(?:note|block|paragraph).{0,45}(?:vault|Obsidian)|(?:노트|블록|블럭).{0,12}(?:백업|이력)"],
    "require": [["복구|복원|되돌려|restor|recover"]]
  },
  "vault-settings-sync": {
    "match": ["(?:옵시디언|볼트|Obsidian|vaults?).{0,45}(?:설정|settings)|(?:settings|설정).{0,40}(?:vaults|볼트)"],
    "require": [["동기화|맞춰|맞추|동시 변경.{0,8}확인|sync|reconcile"]]
  },
  "vault-folder-classification": {
    "match": ["세컨드\\s*브레인|second[ -]brain"],
    "require": [["분류|역할.{0,10}(?:나눠|정리)|classify|sort|assign"]]
  },
  "wiki-subject-map": {
    "match": ["위키\\s*(?:지식\\s*지도|주제\\s*트리)|wiki (?:knowledge map|subject (?:map|tree))"],
    "require": [["구축|갱신|만들|분류|update|build|classify"]]
  },
  "media-subtitles": {
    "match": ["(?:영상|동영상|음원|오디오|MP3|video|audio).{0,45}(?:자막|subtitle|SRT)|(?:자막|subtitle|SRT).{0,45}(?:영상|동영상|음원|video|audio)"],
    "require": [["생성|만들|전사|generate|transcribe|create"]]
  },
  "ebook-library-organize": {
    "match": ["전자책|EPUBs?|e-?books?"],
    "require": [["파일명.{0,28}(?:정리|변경|표준화)|이름.{0,8}(?:바꿔|정리)|서가.{0,8}분류|rename|normalize.{0,18}(?:name|title)|file by (?:subject|series)"]]
  },
  "network-resume": {
    "match": ["(?:와이파이|Wi-?Fi|핫스팟|hotspot|연결 대기|connection).{0,45}(?:전송|업로드|다운로드|동기화|transfer|download|upload|sync)|(?:전송|업로드|다운로드|transfer|download|upload).{0,45}(?:와이파이|Wi-?Fi|hotspot|핫스팟|connection)"],
    "require": [["재개|이어\\s*(?:받|서)|resume|retry"]]
  }
}
```
