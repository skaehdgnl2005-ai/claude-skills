# korean-cpa-advisor-skill — 한국 공인회계사 실무 어드바이저 Claude 스킬

> A Claude skill that forces verifiable answers on Korean accounting, tax and audit questions — mandatory scoping, web-verified figures, no fabricated citations — plus an A/B evaluation of what it actually changes.

**한 줄로**: 현직 공인회계사가 Claude 에게 회계·세무·감사 질문을 할 때, "그럴듯한 답"이 아니라 **조문·문단·URL 로 검증 가능한 답**만 내놓도록 답변 절차를 강제하는 스킬. 스킬 유무를 같은 질문으로 병렬 비교한 A/B 평가 문서를 함께 둔다.

## 무엇을 만들었나

- **STEP 0 필수 분기**: 답변 전에 (1) 적용 회계기준(K-IFRS / 일반기업 / 중소기업) (2) 귀속 사업연도 — *신고연도 ≠ 귀속연도* (3) 규정의 시행 상태를 확정. 파악 불가면 답하지 않고 되묻는다
- **수치 검증 강제**: 세율·한도·기한·기준금액은 웹 검색(law.go.kr > 국세법령정보 > 공식기관 순)으로 현행 여부 확인 후 URL 병기. 검색 불가 환경에서는 수치 옆에 **`⚠️ 기억 기반 — 검증 필요`** 라벨을 붙인다. 기억만으로 단정하는 것은 금지 행동
- **허위 인용 금지**: 존재하지 않는 예규·판례·업종코드 생성 절대 금지. 원문 미확인 번호에는 `(번호 미검증)` 표기, 확실치 않으면 검색 키워드 안내로 대체
- **개정 4단계 라벨**: `[시행 중]` / `[통과·미시행]` / `[발표안]` / `[폐지·개정됨]` — 발표안을 현행처럼 서술하는 것을 차단
- **references/ 7종 progressive disclosure**: recent-changes(최신 변경 화이트리스트) · accounting-standards · tax · audit · sources · pitfalls(LLM 오류 패턴·용어 매핑) · templates(검토메모·의견서·질의서). 질문 유형별로 필요한 파일만 읽는다

## 왜 이렇게 만들었나 (설계 결정)

- **가장 어려웠던 문제 — LLM 은 한국 세법·회계에서 구조적으로 틀린다.** 구버전 세율 인용, 없는 예규 생성, US GAAP 혼입, "접대비"류 구 용어. 모델을 바꿀 수 없으니 **오류가 나는 지점마다 절차적 차단기**를 두는 방식을 택했다: 시점 오류 → STEP 0 귀속연도, 수치 오류 → 웹 검증 강제, 인용 오류 → 허위 생성 금지 + 미검증 표기, 상태 오류 → 4단계 라벨
- **기각한 대안**: 방대한 세법 지식을 references 에 전부 적어 두기 → 학습 데이터가 틀렸을 가능성이 높은 항목만 **화이트리스트**(`recent-changes.md`)로 좁혔다. 나머지는 검색으로 검증하게 한다
- **차별점**: (1) 스킬의 효과를 주장이 아니라 **A/B 실험**으로 잰다 (2) 그 실험이 스킬 자체의 사실 오류 6건을 찾아냈고 그 결과를 숨기지 않고 동봉한다 (3) 출력 형식(결론 → 근거 → 실무 유의점 → 검증 경로)이 실무자 대 실무자 수준을 강제한다

## 어떻게 검증했나

`FEEDBACK-2026-08-22.md` — 8개 파일 정독 + 동일 질문 **스킬 없음 vs 스킬 적용 병렬 실행** + 핵심 주장 웹 사실검증. 자동화 테스트는 없다.

- **A/B 실행 7회** (법인세율·신고기한·RCPS 자본분류·기업업무추진비 한도, Fable 4회 + Sonnet 4회 중 스킬 적용 8회, 기준선 7회 비교)
  - Fable: 기준선도 4/4 정답. 스킬의 가치는 정답을 바꾼 것이 아니라 **검증 가능성**(조문·문단·URL·라벨)과 **누락 보완**(지방소득세 0.1%p 인상, 전통시장 추가한도 20% 개정 발굴). 비용: 토큰 1.9~2.3배, 시간 3~9배
  - Sonnet: 기준선 3/4 — 법인지방소득세 신고기한 오답을 **스킬이 정정**(tax.md 표 덕분). 오버헤드는 토큰 1.2~1.6배로 작음. 반면 인용 강제가 약한 모델에서 **틀린 조문을 채워 넣는 역효과**(조특법 §6① 오인용)도 관찰
- **recent-changes.md 사실 주장 12건 웹 대조** → 10건 확인, 2건 부분 오류
- **스킬 자체 오류·누락 6건 발견**(A1~A7 중 사실 오류; 예: 대형비상장 기준 1,000억→5,000억, 법인세 기한 "종료일이 속하는 달의 말일부터 3개월", 전통시장 한도 10%→20%) + 무출처 수치 1건. 프로토콜 충돌 8건(B1 "되묻기 vs 단순질문 짧게" 는 스킬 적용 8회 중 7회 보고). **law.go.kr 봇 차단(8/8 실패)** 으로 1순위 검증 경로가 실제로 안 열린다는 것도 이 평가에서 드러났다
- 결론(원문): "쓸 만하고 방향도 맞다. 스킬에 틀린 사실이 들어 있으면 모델은 자기 지식보다 스킬을 신뢰하므로 없는 것보다 나쁜 답이 나온다" → A항 수정이 최우선

## 기술 스택

- Claude Skill 규격 (SKILL.md 프런트매터 + references/ 7 md), 웹 검색·code execution 활용. 코드 없음 — 산출물은 프롬프트 체계 자체.

## 실행 방법

```powershell
# Claude.ai: korean-cpa-advisor/ 폴더를 zip → Settings → Capabilities → Skills → Upload
#   (사전: "Code execution and file creation" 활성화, 웹 검색 켜기)
# Claude Code: 폴더를 스킬 디렉터리로 복사
Copy-Item -Recurse .\korean-cpa-advisor "$env:USERPROFILE\.claude\skills\"
```

자동 발동이 안 되면 질문 앞에 "korean-cpa-advisor 스킬을 사용해서 답해줘". 상세는 `README-설치방법.md`.

## 프로젝트 구조

```
korean-cpa-advisor/SKILL.md            답변 프로토콜: STEP 0 분기 → 최신변경 대조 → 수치 검증 → 인용 규칙 → 4단계 라벨 → 출력 형식 → 절대 금지
korean-cpa-advisor/references/
  recent-changes.md                    ★ 학습데이터가 틀렸을 가능성이 높은 항목 화이트리스트 (기준일 2026-08, 정기 갱신)
  accounting-standards.md · tax.md · audit.md
  sources.md · pitfalls.md · templates.md
FEEDBACK-2026-08-22.md                 A/B 평가 + 사실검증 + 수정 제안 (A1~A9, B1~B8, C1~C4)
README-설치방법.md                     설치·유지보수 안내
```

## 상태

- v1.0.0 (기준일 2026-08). 실사용자 Claude.ai 계정에 업로드해 사용 중.
- 스킬 프런트매터의 라이선스 표기는 `Proprietary. 개인 실무 보조용.` — 원저작자 결정에 따라 저장소는 공개하되 표기는 유지한다.
- 다음 계획: FEEDBACK A1~A8 사실 수정 → B1 분기 문구 교체 + B4 law.go.kr fallback → recent-changes 항목별 출처 URL 병기 → 재zip.
