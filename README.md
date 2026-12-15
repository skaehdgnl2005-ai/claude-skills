# claude-skills — 회계 실무와 생성 AI 프롬프트를 위한 Claude 스킬 모음

> Claude skills in two groups. Three lightweight prompt-writing guides for generative tools (Kling video, Nano Banana image, Suno music), and two skills built for a practicing Korean CPA: one turns process narratives into K-ICFR flowcharts (Mermaid + submission-ready pptx), the other forces verifiable answers to accounting/tax/audit questions. The two CPA skills were validated adversarially — a default-FAIL verification spec and a with/without A/B fact-check.

**한 줄로**: 현직 회계사의 반복 업무를 관찰해, 판단 규칙을 프롬프트로 성문화한 스킬들이다. 코드보다 "언제 답하면 안 되는가"를 정한 규칙이 본체다.

## 스킬 목록

| 폴더 | 무엇 | 검증 |
|---|---|---|
| [icfr-flowchart](./icfr-flowchart/) | 업무기술서(내부회계관리제도 프로세스 문서) → 플로우차트. JSON 중간 표현 하나에서 Mermaid 미리보기와 제출용 `.pptx`를 함께 생성. 정답지 5종을 역공학한 판정 규칙("노드 수 ≈ 통제 수 + 1~3", "주기적 모니터링 통제는 노드가 아니라 C 배지") | `docs/VERIFY-PROMPT.md` 적대적 검증 스펙: 모든 항목 기본값 FAIL, python-pptx 단정으로 도형·색·태그 매핑 강제 |
| [korean-cpa-advisor](./korean-cpa-advisor/) | 회계·세무·감사 질문에 검증 가능한 답만 내놓게 하는 스킬. STEP 0 필수 분기(적용 기준·귀속연도·시행 상태)를 확정 못 하면 답변 금지, 존재하지 않는 예규·판례 생성 금지, 미검증 번호에 라벨 부착 | `FEEDBACK-2026-08-22.md`: 스킬 유무 A/B 7회, 사실 주장 12건 웹 검증, 자체 오류 6건 적발 |

### 생성 AI 프롬프트 가이드

영상·이미지·음악 생성 도구에 넣을 프롬프트를 쓰거나 다듬을 때 쓰는 가벼운 스킬이다. 사용자의 의도를 바꾸지 않는 것을 우선한다.

| 폴더 | 무엇 | 근거 |
|---|---|---|
| [kling-3-omni-prompt](./kling-3-omni-prompt/) | Kling VIDEO 3.0 Omni 영상 프롬프트. 여러 샷을 한 클립으로 묶을지 나눌지 판단하고, 참조 이미지마다 역할을 붙인다 | 공식 문서 5건과 확인일, 확인하지 못한 기능을 `references/sources.md`에 구분해 기록 |
| [nano-banana-2-prompt](./nano-banana-2-prompt/) | Nano Banana 2(Gemini 3.1 Flash Image) 이미지 생성·편집 프롬프트. 바꿀 것과 유지할 것을 함께 적는다 | 공식 자료 4건과 확인일 |
| [suno-v6-prompt](./suno-v6-prompt/) | Suno v6 Custom 모드용 Style·Lyrics. 무가사 곡도 구간별 연주와 편곡을 쓴다 | 공식 자료와 사용자 지정 형식을 구분해 기록 |

세 스킬의 예시는 **실제 생성 결과로 성능을 검증한 것이 아니다.**

## 설계 원칙
- **책임 경계**: 결정론적으로 매핑할 수 있는 것(통제 C)은 스킬이 확정하고, 판단이 필요한 것(위험 W, 법령 해석)은 초안으로만 제시해 회계사 검수를 강제한다.
- **모르면 답하지 않는다**: 검증할 수 없는 수치는 "기억 기반" 라벨을 달거나 답변을 거부한다.
- **스킬도 테스트한다**: 산출물 검증 스펙과 A/B 평가 문서를 스킬과 같은 저장소에 둔다.

## 설치
각 폴더를 zip으로 묶어 Claude.ai 스킬로 업로드하거나, Claude Code의 `.claude/skills/` 아래에 두면 된다. 상세는 각 폴더의 README 또는 `SKILL.md`.

## 이력
2026-09-08에 개별 저장소 2개를 `git subtree`로 통합했다. 각 폴더의 커밋 히스토리는 보존되어 있다. 2026-12-15에 생성 AI 프롬프트 가이드 3종을 추가했다.
