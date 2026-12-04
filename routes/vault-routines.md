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
  }
}
```
