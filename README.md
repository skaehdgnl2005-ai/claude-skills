# claude-skills — 회계사 실무를 위한 Claude 스킬 모음

> Two Claude skills built for a practicing Korean CPA: one turns process narratives into K-ICFR flowcharts (Mermaid + submission-ready pptx), the other forces verifiable answers to accounting/tax/audit questions. Both were validated adversarially — a default-FAIL verification spec and a with/without A/B fact-check.

**한 줄로**: 현직 회계사의 반복 업무를 관찰해, 판단 규칙을 프롬프트로 성문화한 스킬들이다. 코드보다 "언제 답하면 안 되는가"를 정한 규칙이 본체다.

## 스킬 목록

| 폴더 | 무엇 | 검증 |
|---|---|---|
| [icfr-flowchart](./icfr-flowchart/) | 업무기술서(내부회계관리제도 프로세스 문서) → 플로우차트. JSON 중간 표현 하나에서 Mermaid 미리보기와 제출용 `.pptx`를 함께 생성. 정답지 5종을 역공학한 판정 규칙("노드 수 ≈ 통제 수 + 1~3", "주기적 모니터링 통제는 노드가 아니라 C 배지") | `docs/VERIFY-PROMPT.md` 적대적 검증 스펙: 모든 항목 기본값 FAIL, python-pptx 단정으로 도형·색·태그 매핑 강제 |
| [korean-cpa-advisor](./korean-cpa-advisor/) | 회계·세무·감사 질문에 검증 가능한 답만 내놓게 하는 스킬. STEP 0 필수 분기(적용 기준·귀속연도·시행 상태)를 확정 못 하면 답변 금지, 존재하지 않는 예규·판례 생성 금지, 미검증 번호에 라벨 부착 | `FEEDBACK-2026-08-22.md`: 스킬 유무 A/B 7회, 사실 주장 12건 웹 검증, 자체 오류 6건 적발 |

## 설계 원칙
- **책임 경계**: 결정론적으로 매핑할 수 있는 것(통제 C)은 스킬이 확정하고, 판단이 필요한 것(위험 W, 법령 해석)은 초안으로만 제시해 회계사 검수를 강제한다.
- **모르면 답하지 않는다**: 검증할 수 없는 수치는 "기억 기반" 라벨을 달거나 답변을 거부한다.
- **스킬도 테스트한다**: 산출물 검증 스펙과 A/B 평가 문서를 스킬과 같은 저장소에 둔다.

## 설치
각 폴더를 zip으로 묶어 Claude.ai 스킬로 업로드하거나, Claude Code의 `.claude/skills/` 아래에 두면 된다. 상세는 각 폴더 README.

## 이력
2026-09-08에 개별 저장소 2개를 `git subtree`로 통합했다. 각 폴더의 커밋 히스토리는 보존되어 있다.
