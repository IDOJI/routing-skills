# Graduate applications and admissions essays

Select the skill for the requested deliverable. Use the school's current prompt, length limit and authorship instructions for each document. Treat applicant-supplied experiences as the evidence for personal claims.

| Request | Route |
| --- | --- |
| Start preparing an application | Read the applicant's profile, then identify the next missing input. |
| Choose programs or faculty | Extract criteria from program materials, trace the advisor's recent work, or match the applicant to targets as requested. |
| Develop an essay | Brainstorm experiences for a personal history statement, use the statement-of-purpose skill for a draft, or use the research SOP skill for a committee-style review. |
| Edit a draft | Choose academic English, argument structure, individual voice, or strict line edits according to the requested pass. |
| Coach the author | Use prompt-me when the applicant asks to write the prose personally. Ask questions and give feedback. |
| Review the application | Score the applicant's evidence with the dossier evaluator, or audit consistency across the actual submission documents with the package auditor. |

Use the [graduate application workflow](../workflows/graduate-application.md) for an explicitly requested end-to-end review. Each skill links to a verified upstream revision. The Haadhi76 and jurgendn entries include their instructions and supporting documents locally. The prompt-me entry includes its author-led coaching procedure. The other five entries adapt their respective writing methods to admissions and link to the full upstream skill.

```json
{
  "statement-of-purpose": {
    "match": ["(?<![A-Za-z0-9])S\\.?O\\.?P(?![A-Za-z0-9])|statement of purpose|personal (?:history |background )?statement|학업\\s*계획서|(?:대학원|박사|석사|입학|지원|유학).{0,12}(?:에세이|자기소개서|동기서)|(?:graduate|grad school|admissions?|application) essay|(?:대학원|장학금|MBA|석사|박사).{0,10}지원\\s*동기", "(?:motivation letter|letter of intent|장학금 에세이|지원 동기서)", "(?:graduate(?: school)?|grad school|PhD|master.s) application essay"],
    "require": [["초안|작성|써\\s*줘|써줘|개요|구성|다듬|첨삭|검토|수정|고쳐|draft|write|outline|revise|review|edit|polish", "준비해|계획해|\\bplan\\b|help me prepare"]],
    "exclude": ["표준\\s*작업|표준\\s*운영|작업\\s*표준|운영\\s*절차|standard operating|(?:제조|공정|멸균|품질관리|배포|실험실 안전|서버|장비|식당|매장|임상시험|청소).{0,14}SOP|SOP.{0,16}(?:운영\\s*절차|매뉴얼|프로토콜)|(?:manufacturing|deployment|lab safety|cleaning|factory|production|business process|incident response).{0,18}SOP|SOP.{0,20}(?:deployment|manufacturing|protocol|cleaning)", "질문(?:과 피드백)?만|코칭만|내가 직접 (?:쓰|쓸|작성)|대신\\s*(?:써|쓰|작성).{0,5}(?:말|않)|질문.{0,10}코칭|coach me|questions only|only ask|without (?:re)?writing|(?:I'll|I will|I want to) write (?:it|the prose|every word) myself|don't (?:draft|write|rewrite)|do not (?:draft|write|rewrite)", "소재|개인\\s*서사|중심\\s*이야기|경험.{0,12}(?:고르|골라|선별)|brainstorm|narrative (?:spine|themes?)|story ideas|choose.{0,12}(?:stories|experiences)", "심사위원|입학위원|연구\\s*(?:적합성|핏|역량|기여|방향|준비도)|학교별.{0,8}(?:맞춤|평가)|연구\\s*중심|faculty fit|research (?:fit|contribution|readiness|trajectory|focus(?:ed)?)|admissions (?:committee|reader)|score|평가|채점", "문장별|빨간\\s*펜|red[ -]pen|line.by.line|line edit|문장\\s*리듬|내 (?:문체|목소리)|my (?:voice|cadence)|학술\\s*영어|academic English|논증\\s*구조|argument structure", "(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)", "(?=[\\s\\S]*(?:박사|Ph\\.?D\\.?|doctoral|research master))(?=[\\s\\S]*(?:검토|리뷰|critique|review))", "(?:SOP|standard operating procedure).{0,35}(?:onboarding|operating procedure|quality assurance|server|safety procedure)|(?:onboarding|운영 표준|표준 운영 절차|매뉴얼|안전 절차).{0,15}SOP", "(?:가독성|논증|질문.{0,14}도와|코칭해)|(?:claim.{0,14}evidence|readability|scholarly prose|strict copy.edit|writing coach)", "line by line|academic register", "\\bSOP\\b.{0,35}(?:lab(?:oratory)? safety|safety training|standard procedure|quality control)|(?:표준작업지침서|표준운영절차)"]
  },
  "apply-sop-writer": {
    "match": ["(?<![A-Za-z0-9])S\\.?O\\.?P(?![A-Za-z0-9])|statement of purpose|personal (?:history |background )?statement|학업\\s*계획서|(?:대학원|박사|석사|입학|지원|유학).{0,12}(?:에세이|자기소개서|동기서)|(?:graduate|grad school|admissions?|application) essay|(?:대학원|장학금|MBA|석사|박사).{0,10}지원\\s*동기", "(?:graduate(?: school)?|grad school|PhD|master.s) application essay"],
    "require": [["심사위원|입학위원|연구\\s*(?:적합성|핏|역량|기여|방향|준비도)|학교별.{0,8}(?:맞춤|평가)|연구\\s*중심|faculty fit|research (?:fit|contribution|readiness|trajectory|focus(?:ed)?)|admissions (?:committee|reader)|score|평가|채점", "(?=[\\s\\S]*(?:박사|Ph\\.?D\\.?|doctoral|research master))(?=[\\s\\S]*(?:검토|리뷰|critique|review))"], ["평가|채점|검토|리뷰|초안|작성|첨삭|수정|설계|짜\\s*줘|써\\s*줘|다듬|보완|score|review|critique|assess|plan|draft|tailor|revise|evaluate|write"]],
    "exclude": ["표준\\s*작업|표준\\s*운영|작업\\s*표준|운영\\s*절차|standard operating|(?:제조|공정|멸균|품질관리|배포|실험실 안전|서버|장비|식당|매장|임상시험|청소).{0,14}SOP|SOP.{0,16}(?:운영\\s*절차|매뉴얼|프로토콜)|(?:manufacturing|deployment|lab safety|cleaning|factory|production|business process|incident response).{0,18}SOP|SOP.{0,20}(?:deployment|manufacturing|protocol|cleaning)", "질문(?:과 피드백)?만|코칭만|내가 직접 (?:쓰|쓸|작성)|대신\\s*(?:써|쓰|작성).{0,5}(?:말|않)|질문.{0,10}코칭|coach me|questions only|only ask|without (?:re)?writing|(?:I'll|I will|I want to) write (?:it|the prose|every word) myself|don't (?:draft|write|rewrite)|do not (?:draft|write|rewrite)", "(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)", "문장별|빨간\\s*펜|red[ -]pen|line.by.line|line edit|문장\\s*리듬|내 (?:문체|목소리)|my (?:voice|cadence)|학술\\s*영어|academic English|논증\\s*구조|argument structure", "(?:SOP|standard operating procedure).{0,35}(?:onboarding|operating procedure|quality assurance|server|safety procedure)|(?:onboarding|운영 표준|표준 운영 절차|매뉴얼|안전 절차).{0,15}SOP", "(?:질문.{0,14}도와|코칭해|writing coach)", "line by line|academic register", "\\bSOP\\b.{0,35}(?:lab(?:oratory)? safety|safety training|standard procedure|quality control)|(?:표준작업지침서|표준운영절차)"]
  },
  "apply-profile-reader": {
    "match": ["대학원|박사|석사|장학금|교수\\s*컨택|연구실\\s*지원|(?:Ph\\.?D\\.?|doctoral|graduate|grad)[ -]?(?:school|program(?:me)?|admission|application|interview|applicant|stud(?:y|ies)|fellowship)?\\b|master['’]?s\\b|fellowship|scholarship|prospective (?:advisor|supervisor)|research internship"],
    "require": [["프로필|지원자\\s*경험|경험.{0,12}근거|(?:내|지원자)\\s*(?:자료|이력)|applicant profile|(?:application|applicant) (?:folder|materials|profile)|my profile|evidence inventory", "(?:미국\\s*)?(?:대학원|석사|박사)\\s*지원(?:을|을 위한)?\\s*(?:전체\\s*)?(?:준비|시작)|(?:start|plan|prepare for).{0,12}(?:my |a )?(?:US |U\\.S\\. )?(?:graduate|grad school|PhD) applications?\\s*[.!?]?$", "(?:미국\\s*)?(?:대학원|박사|석사)\\s*지원(?:을|을 위한)?\\s*(?:도와|준비|계획|시작)|(?:help (?:me )?(?:with|prepare|plan)|prepare|plan|start).{0,10}(?:(?:my|the|a|US|U\\.S\\.) ){0,3}(?:graduate(?: school)?|grad school|PhD|doctoral) applications?\\s*[.!?]?$"], ["정리|추출|읽어|분석|목록|만들|구성|구조화|build|inventory|extract|read|organize|summari[sz]e|structure", "(?:미국\\s*)?(?:대학원|석사|박사)\\s*지원(?:을|을 위한)?\\s*(?:전체\\s*)?(?:준비|시작)|(?:start|plan|prepare for).{0,12}(?:my |a )?(?:US |U\\.S\\. )?(?:graduate|grad school|PhD) applications?\\s*[.!?]?$", "(?:미국\\s*)?(?:대학원|박사|석사)\\s*지원(?:을|을 위한)?\\s*(?:도와|준비|계획|시작)|(?:help (?:me )?(?:with|prepare|plan)|prepare|plan|start).{0,10}(?:(?:my|the|a|US|U\\.S\\.) ){0,3}(?:graduate(?: school)?|grad school|PhD|doctoral) applications?\\s*[.!?]?$"]],
    "exclude": ["(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)", "(?:대학원|박사|석사)\\s*지원\\s*(?:준비|계획).{0,5}(?:물|비용|기간|일정|뜻)|(?:준비물|준비 비용|준비 기간)"]
  },
  "apply-program-fit-mapper": {
    "match": ["대학원|박사|석사|장학금|교수\\s*컨택|연구실\\s*지원|(?:Ph\\.?D\\.?|doctoral|graduate|grad)[ -]?(?:school|program(?:me)?|admission|application|interview|applicant|stud(?:y|ies)|fellowship)?\\b|master['’]?s\\b|fellowship|scholarship|prospective (?:advisor|supervisor)|research internship", "연구실|(?:program(?:me)?|faculty|lab) fit"],
    "require": [["연구\\s*(?:핏|적합)|(?:연구실|교수|프로그램|대학원|학과).{0,15}(?:핏|적합|맞는|맞을|맞을지|후보)|(?:연구실|교수|프로그램|대학원|학과)(?:을|를|도|들을)?\\s*추천(?!서|인)|맞는.{0,12}(?:대학원|연구실|교수|프로그램)|(?:program(?:me)?|faculty|lab|research) fit|(?:program(?:me)?s?|labs?|advisors?).{0,24}(?:match|fit)|(?:match|shortlist).{0,24}(?:program(?:me)?s?|labs?|advisors?)", "(?:박사|석사)\\s*과정.{0,20}(?:맞는지|맞을지|적합)|(?:지원자|내 관심사|내 연구).{0,25}맞는.{0,12}(?:연구실|지도교수|과정)"], ["찾아|골라|비교|평가|매칭|분석|정리|추천|알려|봐\\s*줘|맞을까|map|assess|compare|match|rank|shortlist|find|evaluate"]],
    "exclude": ["(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)", "(?:SOP|statement of purpose|학업\\s*계획서).{0,45}(?:관점|검토|심사|평가)|(?:review|critique|score).{0,25}(?:SOP|statement of purpose)"]
  },
  "apply-program-theme-extractor": {
    "match": ["대학원|박사|석사|장학금|교수\\s*컨택|연구실\\s*지원|(?:Ph\\.?D\\.?|doctoral|graduate|grad)[ -]?(?:school|program(?:me)?|admission|application|interview|applicant|stud(?:y|ies)|fellowship)?\\b|master['’]?s\\b|fellowship|scholarship|prospective (?:advisor|supervisor)|research internship", "프로그램|대학원|program(?:me)?|funding call"],
    "require": [["선발\\s*(?:기준|주제)|선발.{0,8}(?:중시|중점)|공식\\s*(?:트랙|모집)\\s*주제|selection criteria|declared theme|what.{0,32}(?:selects for|look(?:s)? for)|admissions priorities", "선발.{0,12}(?:중요|보는)|(?:학과|교수|심사위원).{0,8}중요하게\\s*보는"], ["정리|추출|분석|파악|찾아|알려|extract|identify|infer|determine|summari[sz]e|what", "뭐야|어떤"]],
    "exclude": ["(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "apply-research-direction-mapper": {
    "match": ["교수|지도교수|연구실|교신저자|professor|prospective (?:advisor|supervisor)|faculty member|PI['’]s|lab['’]s"],
    "require": [["최근.{0,16}(?:연구|방향|관심)|연구\\s*(?:방향|동향|흐름)|(?:recent|current|emerging|shifting|new).{0,18}(?:research|direction|agenda|interests)|research (?:trajectory|direction)"], ["파악|분석|추적|정리|알려|찾아|map|trace|identify|summari[sz]e|infer|analy[sz]e"]],
    "exclude": ["(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "apply-dossier-evaluator": {
    "match": ["대학원|박사|석사|장학금|교수\\s*컨택|연구실\\s*지원|(?:Ph\\.?D\\.?|doctoral|graduate|grad)[ -]?(?:school|program(?:me)?|admission|application|interview|applicant|stud(?:y|ies)|fellowship)?\\b|master['’]?s\\b|fellowship|scholarship|prospective (?:advisor|supervisor)|research internship"],
    "require": [["경쟁력|지원\\s*자격|프로필.{0,10}(?:점수|평가)|dossier|competitive(?:ness)?|eligibility|rate my profile"], ["평가|채점|진단|확인|점수|알려|assess|evaluate|score|rate|check|am I competitive"]],
    "exclude": ["(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "apply-package-auditor": {
    "match": ["대학원|박사|석사|장학금|교수\\s*컨택|연구실\\s*지원|(?:Ph\\.?D\\.?|doctoral|graduate|grad)[ -]?(?:school|program(?:me)?|admission|application|interview|applicant|stud(?:y|ies)|fellowship)?\\b|master['’]?s\\b|fellowship|scholarship|prospective (?:advisor|supervisor)|research internship", "\\bCV\\b.{0,20}\\bSOP\\b|\\bSOP\\b.{0,20}\\bCV\\b|지원\\s*서류.{0,8}전체"],
    "require": [["(?:서류|패키지|자료|CV.{0,8}SOP).{0,24}(?:일관성|누락|최종|전체)|(?:전체|최종).{0,18}(?:지원서|지원\\s*서류|패키지)|(?:application|admissions) (?:package|packet)|(?:consistency|coherence).{0,30}(?:CV|materials|documents)"], ["검토|검수|점검|확인|감사|audit|check|review|verify", "봐\\s*줘|봐\\s*주"]],
    "exclude": ["(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "apply-cv-builder": {
    "match": ["학술\\s*(?:CV|이력서)|academic CV", "대학원|박사|석사|장학금|교수\\s*컨택|연구실\\s*지원|(?:Ph\\.?D\\.?|doctoral|graduate|grad)[ -]?(?:school|program(?:me)?|admission|application|interview|applicant|stud(?:y|ies)|fellowship)?\\b|master['’]?s\\b|fellowship|scholarship|prospective (?:advisor|supervisor)|research internship"],
    "require": [["(?<![A-Za-z])CV(?![A-Za-z])|이력서|curriculum vitae"], ["작성|초안|구성|재구성|고쳐|수정|다듬|바꿔|만들|write|draft|build|restructur|revise|tailor|turn.{0,25}into|convert"]],
    "exclude": ["(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "apply-cold-email-drafter": {
    "match": ["교수|지도교수|연구실|professor|prospective (?:advisor|supervisor)|PhD|doctoral"],
    "require": [["컨택|콘택|연락\\s*(?:메일|이메일)|콜드\\s*메일|cold (?:e?mail|outreach)|outreach (?:e?mail|message)|(?:e-?mail|message).{0,25}(?:advisor|professor|supervisor)","(?:교수님?|지도교수)(?:께|에게).{0,15}(?:이?메일|연락)"],["써|작성|초안|고쳐|검토|다듬|준비|draft|write|revise|review|compose"],["지원|컨택|콘택|콜드|prospective|cold e?mail|cold outreach|PhD|doctoral|RA (?:position|opening)"]],
    "exclude": ["추천서|recommendation letter|letter of recommendation", "(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)", "과제|성적\\s*(?:이의|문의)|수강|lecture|homework|grade appeal"]
  },
  "apply-recommendation-letter-strategist": {
    "match": ["대학원|박사|석사|장학금|교수\\s*컨택|연구실\\s*지원|(?:Ph\\.?D\\.?|doctoral|graduate|grad)[ -]?(?:school|program(?:me)?|admission|application|interview|applicant|stud(?:y|ies)|fellowship)?\\b|master['’]?s\\b|fellowship|scholarship|prospective (?:advisor|supervisor)|research internship", "지도교수|학술\\s*추천서|academic recommendation"],
    "require": [["추천서|추천인|recommend(?:er|ation letter)|reference letter|letter(?:s)? of recommendation|referees?"], ["선정|골라|누구|부탁|요청|준비|전략|정리|작성|choose|plan|select|ask|request|prepar|draft|strateg", "\\bpick\\b|써\\s*줘|초안"]],
    "exclude": ["(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "apply-interview-prep": {
    "match": ["대학원|박사|석사|장학금|교수\\s*컨택|연구실\\s*지원|(?:Ph\\.?D\\.?|doctoral|graduate|grad)[ -]?(?:school|program(?:me)?|admission|application|interview|applicant|stud(?:y|ies)|fellowship)?\\b|master['’]?s\\b|fellowship|scholarship|prospective (?:advisor|supervisor)|research internship"],
    "require": [["면접|인터뷰|interview|supervisor call"], ["준비|연습|예상\\s*질문|모의|도와|rehearse|practice|prepare|prep|mock|coach|simulate"]],
    "exclude": ["(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "brainstorm-personal-statements": {
    "match": ["(?<![A-Za-z0-9])S\\.?O\\.?P(?![A-Za-z0-9])|statement of purpose|personal (?:history |background )?statement|학업\\s*계획서|(?:대학원|박사|석사|입학|지원|유학).{0,12}(?:에세이|자기소개서|동기서)|(?:graduate|grad school|admissions?|application) essay|(?:대학원|장학금|MBA|석사|박사).{0,10}지원\\s*동기", "personal essay|개인\\s*진술서|자기소개서|지원\\s*에세이"],
    "require": [["소재|개인\\s*서사|중심\\s*이야기|경험.{0,12}(?:고르|골라|선별)|brainstorm|narrative (?:spine|themes?)|story ideas|choose.{0,12}(?:stories|experiences)", "스토리텔링|storytelling|narrative outline"]],
    "exclude": ["질문(?:과 피드백)?만|코칭만|내가 직접 (?:쓰|쓸|작성)|대신\\s*(?:써|쓰|작성).{0,5}(?:말|않)|질문.{0,10}코칭|coach me|questions only|only ask|without (?:re)?writing|(?:I'll|I will|I want to) write (?:it|the prose|every word) myself|don't (?:draft|write|rewrite)|do not (?:draft|write|rewrite)", "(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "oma-academic-writing": {
    "match": ["(?<![A-Za-z0-9])S\\.?O\\.?P(?![A-Za-z0-9])|statement of purpose|personal (?:history |background )?statement|학업\\s*계획서|(?:대학원|박사|석사|입학|지원|유학).{0,12}(?:에세이|자기소개서|동기서)|(?:graduate|grad school|admissions?|application) essay|(?:대학원|장학금|MBA|석사|박사).{0,10}지원\\s*동기", "research statement|지원\\s*에세이|지원서"],
    "require": [["학술\\s*(?:영어|영문|문체)|동사 선택|학술적.{0,8}문체|academic (?:English|register)|scholarly (?:English|prose)|hedging|verb choice"], ["검토|수정|다듬|첨삭|교정|점검|윤문|revise|edit|audit|polish|review|check"]],
    "exclude": ["질문(?:과 피드백)?만|코칭만|내가 직접 (?:쓰|쓸|작성)|대신\\s*(?:써|쓰|작성).{0,5}(?:말|않)|질문.{0,10}코칭|coach me|questions only|only ask|without (?:re)?writing|(?:I'll|I will|I want to) write (?:it|the prose|every word) myself|don't (?:draft|write|rewrite)|do not (?:draft|write|rewrite)", "(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "academic-writing": {
    "match": ["(?<![A-Za-z0-9])S\\.?O\\.?P(?![A-Za-z0-9])|statement of purpose|personal (?:history |background )?statement|학업\\s*계획서|(?:대학원|박사|석사|입학|지원|유학).{0,12}(?:에세이|자기소개서|동기서)|(?:graduate|grad school|admissions?|application) essay|(?:대학원|장학금|MBA|석사|박사).{0,10}지원\\s*동기", "research statement|연구\\s*계획서|지원\\s*에세이"],
    "require": [["논증|주장.{0,8}근거|argument(?:ative)? (?:structure|flow)|claim.{0,16}(?:evidence|support)"], ["검토|점검|개선|정리|다듬|평가|review|audit|check|strengthen|revise|critique"]],
    "exclude": ["질문(?:과 피드백)?만|코칭만|내가 직접 (?:쓰|쓸|작성)|대신\\s*(?:써|쓰|작성).{0,5}(?:말|않)|질문.{0,10}코칭|coach me|questions only|only ask|without (?:re)?writing|(?:I'll|I will|I want to) write (?:it|the prose|every word) myself|don't (?:draft|write|rewrite)|do not (?:draft|write|rewrite)", "(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "general-writing": {
    "match": ["(?<![A-Za-z0-9])S\\.?O\\.?P(?![A-Za-z0-9])|statement of purpose|personal (?:history |background )?statement|학업\\s*계획서|(?:대학원|박사|석사|입학|지원|유학).{0,12}(?:에세이|자기소개서|동기서)|(?:graduate|grad school|admissions?|application) essay|(?:대학원|장학금|MBA|석사|박사).{0,10}지원\\s*동기", "지원\\s*에세이|연구\\s*계획서"],
    "require": [["내 (?:문체|목소리|말투)|지원자.{0,6}(?:목소리|문체)|문장\\s*리듬|가독성|my (?:voice|cadence)|(?:author|applicant)['’]s voice|rhythm|readability"], ["살려|유지|다듬|개선|높여|윤문|교정|보존|edit|revise|keep|preserve|polish|improve"]],
    "exclude": ["질문(?:과 피드백)?만|코칭만|내가 직접 (?:쓰|쓸|작성)|대신\\s*(?:써|쓰|작성).{0,5}(?:말|않)|질문.{0,10}코칭|coach me|questions only|only ask|without (?:re)?writing|(?:I'll|I will|I want to) write (?:it|the prose|every word) myself|don't (?:draft|write|rewrite)|do not (?:draft|write|rewrite)", "(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "red-pen": {
    "match": ["(?<![A-Za-z0-9])S\\.?O\\.?P(?![A-Za-z0-9])|statement of purpose|personal (?:history |background )?statement|학업\\s*계획서|(?:대학원|박사|석사|입학|지원|유학).{0,12}(?:에세이|자기소개서|동기서)|(?:graduate|grad school|admissions?|application) essay|(?:대학원|장학금|MBA|석사|박사).{0,10}지원\\s*동기", "지원\\s*에세이|지원서|admissions draft|application draft"],
    "require": [["빨간\\s*펜|문장별.{0,16}(?:첨삭|교정|표시|지적)|줄별.{0,12}첨삭|엄격.{0,10}첨삭|red[ -]pen|line.by.line|strict (?:copy|line)[ -]?edit|mark up.{0,15}(?:each line|every sentence)", "line by line"]],
    "exclude": ["질문(?:과 피드백)?만|코칭만|내가 직접 (?:쓰|쓸|작성)|대신\\s*(?:써|쓰|작성).{0,5}(?:말|않)|질문.{0,10}코칭|coach me|questions only|only ask|without (?:re)?writing|(?:I'll|I will|I want to) write (?:it|the prose|every word) myself|don't (?:draft|write|rewrite)|do not (?:draft|write|rewrite)", "(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  },
  "prompt-me": {
    "match": ["(?<![A-Za-z0-9])S\\.?O\\.?P(?![A-Za-z0-9])|statement of purpose|personal (?:history |background )?statement|학업\\s*계획서|(?:대학원|박사|석사|입학|지원|유학).{0,12}(?:에세이|자기소개서|동기서)|(?:graduate|grad school|admissions?|application) essay|(?:대학원|장학금|MBA|석사|박사).{0,10}지원\\s*동기", "지원\\s*에세이|입학\\s*에세이|my admissions essay"],
    "require": [["질문(?:과 피드백)?만|코칭만|내가 직접 (?:쓰|쓸|작성)|대신\\s*(?:써|쓰|작성).{0,5}(?:말|않)|질문.{0,10}코칭|coach me|questions only|only ask|without (?:re)?writing|(?:I'll|I will|I want to) write (?:it|the prose|every word) myself|don't (?:draft|write|rewrite)|do not (?:draft|write|rewrite)", "질문.{0,14}도와|코칭해|writing coach|coach me"]],
    "exclude": ["(?:라우팅|routing-skills|(?:에이전트\\s*)?스킬|agent skills?).{0,14}(?:리포에? )?(?:추가|등록|설치)|(?:add|register|install).{0,25}(?:skill|route).{0,15}(?:router|repo)"]
  }
}
```
