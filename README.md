# icfr-flowchart-skill — 업무기술서 → 내부회계(K-ICFR) 플로우차트 생성 스킬

> A Claude skill that turns Korean ICFR process narratives into a JSON IR, then renders it as both a Mermaid preview and a submission-grade .pptx — with an adversarial verification spec that defaults to FAIL.

**한 줄로**: 현직 회계사가 내부회계관리제도 감사 조서용 **프로세스 플로우차트**를 만들 때, 업무기술서·통제표 텍스트를 넣으면 통제(C)는 결정론적으로 매핑하고 위험(W)은 초안으로만 제안한 뒤, Mermaid 미리보기와 제출용 `.pptx` 를 동시에 생성한다.

## 무엇을 만들었나

- **JSON 중간표현(IR) → 이중 렌더**: 한 spec(`reference/spec-schema.md`)에서 Mermaid `flowchart`(채팅·아티팩트 즉시 미리보기)와 python-pptx 슬라이드(머리말표 6칸 · 부서 스윔레인 · 도형 · W/C 배지 · 우측 범례)를 함께 만든다
- **범례 전체 도형 지원**: terminator · manual · automated · document(스택) · system(원통) · decision · systematic_decision · service_org · offpage · IPE — `examples/shape-legend.json` 한 장에 전부 렌더
- **레이아웃 문법**: 정규화 좌표, 시나리오 컬럼(`groups` title), 중첩 그룹박스(`groups` box), 진짜 가로 스윔레인(`lanes` + 노드 `lane`), 직각 엣지(`edge_routing: elbow`), 분기 라벨
- **책임 경계를 스킬에 명시**: 통제(C)는 Control 열에서 그대로 매핑(결정론), 위험(W)은 "초안" 표기 후 **회계사 검수 STOP** 을 거쳐야 확정. 감사 산출물이므로 최종 책임은 사용자에게 있다고 스킬 본문이 선언한다
- **골든 예제**: `examples/FR-02.*` (재무보고 > 전표관리, 통제 3 · 위험 3 · 노드 7) — json / mmd / pptx / png 4종

## 왜 이렇게 만들었나 (설계 결정)

- **가장 어려웠던 문제 — "정답지처럼" 그리는 기준이 문서화돼 있지 않았다.** 5개 메가프로세스(매출·자금·고정자산·공시·인사) 정답지 플로우차트를 우리 산출물과 노드 단위로 대조(`docs/COMPARE-FEEDBACK-PROMPT.md`)해 관례를 역설계하고 SKILL.md 에 규칙으로 성문화했다:
  - **입도(altitude)**: 가장 압축된 정답지는 **노드 수 ≈ 통제 수 + 1~3** (HR-04: C 2개 → 노드 3개). 동사 하나 = 노드 하나로 과분해하지 않고, 통제·산출물이 갈리는 지점에서만 나눈다
  - **주기적 모니터링 통제는 노드가 아니다** — 흐름 노드로 그리지 않고 모니터링 대상 노드의 **C 배지로만** 표현(DC-01, FA-03 관례)
  - **시나리오 분리 vs 핸드오프**: 트리거·주기가 다르고 상호 핸드오프가 없을 때만 컬럼 분리(TR-01/02/06). 한 흐름의 산출물이 다음 흐름의 입력이면 하나의 연속 흐름(DC-02)
  - **원통 판정 = 시스템에 입력·전기·반영하는가**(내부/외부 구분 아님), IPE 는 결산 추정치·부채 계산의 기초가 되는 회사 산출 계산자료에만
- **기각한 대안**: LLM 이 pptx 를 직접 그리게 하기 → 도형·좌표·색이 매번 흔들려 기각. 렌더는 전부 `scripts/build_pptx.py` 가 spec 에서 결정론적으로 수행하고, LLM 은 spec 작성과 위험 초안만 맡는다.
- **차별점**: (1) 출하 골든 예제를 회귀 기준으로 삼는 적대적 검증 프롬프트 동봉 (2) 규칙마다 근거 정답지 코드(FA-10, HR-05 …)를 병기해 왜 그런 규칙인지 추적 가능 (3) 렌더 결함(배지 충돌·doc 가림)을 실측해 좌표 간격 규칙으로 환산

## 어떻게 검증했나

- **자동화 테스트 없음(pytest 미구성).** 대신 새 세션에 붙여넣는 **적대적 검증 스펙**(`docs/VERIFY-PROMPT.md`)이 있다: 모든 항목의 기본값은 **FAIL**, PASS 는 스크립트 종료코드 0 · python-pptx 구조 단정(노드 7개, 태그 `C[1] C[2]`/`W[A] W[B]`/`W[C]` 대괄호 표기, 머리말 6칸) · 정규식 카운트 등 **객관 증거**가 있을 때만 부여. "문서에 그렇게 적혀 있다"는 증거가 아니다
- **이번 저장소 정리 시 재확인**: `python scripts/build_pptx.py examples/FR-02.json out.pptx` → 종료코드 0, `saved … (1 slide(s))`, python-pptx 로 열어 도형 35개 · C[1]~C[3] · W[A]~W[C] 전부 존재
- **정답지 대조 5회차**: SA(8) · TR(8) · FA(11) · DC(3) · HR(7) 서브프로세스 정답지와 8개 차원(노드·도형·통제·위험·레인·문서·분기·레이아웃)으로 비교하고 차이를 SKILL.md 규칙 변경으로 환산(`docs/COMPARE-FEEDBACK-PROMPT.md` 절차). 렌더 결함은 LibreOffice PNG 로 육안 확인
- 정답지·업무기술서 원본은 고객사 자료이므로 **저장소에 포함하지 않는다**

## 기술 스택

- Claude Skill (SKILL.md + reference/ + scripts/), Python 3, python-pptx 1.0, Mermaid, LibreOffice headless(PNG 미리보기, 선택)

## 실행 방법

```bash
python -m pip install python-pptx                               # 최초 1회
python scripts/build_pptx.py examples/FR-02.json out.pptx       # spec → pptx
soffice --headless --convert-to png --outdir . out.pptx         # (선택) PNG 미리보기
```

- **Claude.ai**: 이 폴더를 zip → Settings → Capabilities → Skills 업로드 → 업무기술서를 붙여넣고 "내부회계 플로우차트로 만들어줘"
- **Claude Code**: `~/.claude/skills/icfr-flowchart/` 로 복사하면 `/icfr-flowchart` 로 호출
- 여러 서브프로세스를 한 파일로: spec 을 `{"slides":[ {...}, {...} ]}` 로 준다

## 프로젝트 구조

```
SKILL.md                    스킬 본체 — 분해 규칙(시나리오·입도·도형·부서·분기·문서) + 검수 STOP + 체크리스트
scripts/build_pptx.py       JSON spec → .pptx 결정론 렌더러 (스윔레인·그룹박스·elbow 엣지·doc 스택·범례)
reference/spec-schema.md    중간 JSON 스키마     reference/style.md   도형·색·레이아웃 규칙 (정답지 관례 포함)
examples/FR-02.{json,mmd,pptx,png}      골든 예제   examples/shape-legend.*   전체 도형 렌더
docs/VERIFY-PROMPT.md       적대적 검증 스펙 (기본 FAIL · python-pptx 단정)
docs/COMPARE-FEEDBACK-PROMPT.md   정답지 대조 → 스킬 개선 절차
```

## 상태

- 5회차 정답지 대조까지 반영된 스킬. 실사용자(회계사) Claude.ai 계정에 업로드해 사용 중.
- 위험(W) 문구 자동 제안의 품질은 여전히 사람 검수에 의존한다 — 설계상 의도된 경계.
- 다음 계획: `build_pptx.py` 구조 단정을 pytest 로 옮겨 VERIFY-PROMPT 의 T1 회귀를 자동화.
