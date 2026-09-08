# JSON Spec 스키마

`build_pptx.py` 가 읽는 중간 표현. 서브프로세스 1개 = 슬라이드 1장.

## 최상위 (단일 슬라이드)

| 키 | 타입 | 설명 |
|---|---|---|
| `mega_process` | string | 메가 프로세스명 (예: 재무보고) |
| `mega_process_no` | string | 메가 프로세스 번호 (예: FR) |
| `sub_process` | string | 서브 프로세스명 (예: 전표관리) |
| `sub_process_no` | string | 서브 프로세스 번호 (예: FR-02) |
| `departments` | string[] | 통제수행부서. 여러 개면 모두 나열 |
| `version` | string | 버전 (예: 2022_V1) |
| `date` | string | 작성일자 |
| `lanes` | string[] | (선택) **진짜 가로 스윔레인**. 위→아래 순서의 부서명. 주면 부서별 가로 레인이 수평 구분선으로 나뉘고 노드는 자기 레인에 배치된다. 없으면 좌측 라벨 띠만(레거시). |
| `edge_routing` | string | (선택) `"elbow"` 면 모든 엣지를 **직각(orthogonal) 꺾은선**으로 그린다(정답지 직각 흐름). `fromSide`/`toSide` 에 수직으로 빠져 평행 면이면 Z, 수평↔수직 면이면 L 자로 꺾는다(정렬 좌표는 직선화). 없으면 두 면 중점을 잇는 단일 직선(레거시). |
| `groups` | Group[] | (선택) **소제목/그룹박스**. 병렬 시나리오 소제목·부차 수행주체 컨테이너(정답지 관례). |
| `nodes` | Node[] | 흐름 노드 목록 |
| `edges` | Edge[] | 노드 간 화살표 |
| `risks` | object | `{ "WA": "위험 서술", "RB": "...", ... }` 코드→설명 (순서 보존). 코드는 `W*` 또는 `R*`, 둘 다 빨강 육각형. |
| `controls` | object | `{ "C1": "통제명", ... }` 코드→이름 (순서 보존) |

여러 장을 한 파일에 담으려면: `{ "slides": [ <위 객체>, <위 객체>, ... ] }`

> `lanes` 를 쓸 때도 `departments` 는 머리말표용으로 그대로 채운다. 보통 둘이 같다.

## Node

| 키 | 타입 | 설명 |
|---|---|---|
| `id` | string | 고유 ID (edges 에서 참조) |
| `type` | string | `terminator` \| `process`(=`manual`) \| `automated` \| `system` \| `document` \| `decision` \| `systematic_decision` \| `service_org` \| `offpage` \| `ipe` \| `connector` \| `text`. 의미·판별은 reference/style.md 도형표 참조. |
| `label` | string | 박스 안 텍스트. 줄바꿈은 `\n` |
| `lane` | number | (선택, `lanes` 사용 시) 이 노드가 속한 레인 인덱스(0=맨 위). 주면 `y` 는 **레인 내부** 0~1 로 해석. |
| `x`, `y` | number(0~1) | 캔버스 내 **중심** 정규화 좌표 (0,0=좌상단). `lane` 지정 시 `y` 는 해당 레인 내부 비율. |
| `w`, `h` | number(inch) | (선택) 크기 override. 없으면 type 기본값 |
| `doc` | string \| string[] | (선택) 이 단계의 **산출물/문서**. 박스 아래에 작은 문서(물결) 도형으로 첨부 (예: `"기안품의서"`). **배열이면 문서 여러 장을 겹쳐 그린다** (예: `["양산일정표","시운전완료보고서"]` — 정답지 FA 스택 관례). |
| `ipe` | bool | (선택) `true` 면 이 단계가 만든 정보가 **IPE(회사 산출 정보)** 임을 표시. `doc` 이 있으면 그 문서 위에, 없으면 박스 좌하단에 파랑 IPE 배지를 얹는다. |
| `controls` | string[] | (선택) 이 노드에 붙는 통제 코드 (예: `["C1","C2"]`) |
| `risks` | string[] | (선택) 이 노드에 붙는 위험 코드. `W*` 또는 `R*` (예: `["WA","RB"]`) |

도형 type 기본 크기(inch): terminator 1.2×0.5 / process·manual·automated 1.7×0.8 /
system 1.4×1.0 / document 1.5×0.85 / decision 1.7×1.0 / systematic_decision 1.8×1.05 /
service_org 1.7×0.85 / offpage 1.3×0.8 / ipe 1.6×0.72.

## Group (소제목 / 그룹박스)

| 키 | 타입 | 설명 |
|---|---|---|
| `label` | string | 소제목/컨테이너 제목 (예: `"지출관리"`, `"현 업"`) |
| `style` | string | `"title"` = 밑줄 볼드 소제목(박스 없음, 시나리오 컬럼 머리). `"box"`(기본) = 진회색 머리띠 컨테이너(부차 수행주체를 감쌈, 예 "현 업"). |
| `x`,`y` | number(0~1) | 캔버스 내 **좌상단** 정규화 좌표 |
| `w`,`h` | number(0~1) | 캔버스 대비 너비·높이 비율 ("title" 은 `w` 만 의미, 높이 자동) |

> **병렬 시나리오 = 컬럼 분리.** 한 서브프로세스에 독립 시나리오가 여럿이면(발급/사용, 연간/월간/일간,
> 지출/입금) 각 시나리오를 **세로 컬럼**으로 나누고, 각 컬럼 위에 `style:"title"` 소제목 + 자체 Start
> 를 둔다. 노드가 34개인 TR-06 같은 대형 프로세스는 이렇게 컬럼으로 쪼개야 겹치지 않는다.

## Edge

| 키 | 타입 | 설명 |
|---|---|---|
| `from` | string | 출발 노드 id |
| `to` | string | 도착 노드 id |
| `fromSide` | string | (선택) 출발 면 `N`\|`S`\|`E`\|`W`. 기본 `S` |
| `toSide` | string | (선택) 도착 면. 기본 `N` |
| `label` | string | (선택) 화살표 중간 라벨. **decision 분기엔 거의 필수** (예: `"예"`, `"아니오"`, 조건문). |

화살표는 두 면의 중점을 직선으로 잇고 끝에 삼각 화살촉을 붙인다. 노드를 같은
x 또는 같은 y 로 정렬하면 직선이 직각처럼 깔끔하게 보인다. 슬라이드에
`edge_routing: "elbow"` 를 주면 정렬과 무관하게 항상 직각으로 꺾어 그린다(정답지
관례). 이때 `fromSide`/`toSide` 가 라우팅 방향을 결정하므로 면을 꼭 지정한다.

## 좌표 잡는 요령
- 세로 흐름: 같은 `x`, `y` 를 0.06 → 0.26 → 0.5 ... 처럼 키운다.
- 분기: 부모에서 여러 자식으로 갈 때 자식들의 `y` 는 같게, `x` 만 벌린다.
- 합류: 여러 부모를 한 자식으로. 자식 `toSide` 를 부모 방향에 맞춘다.
- 박스 폭(정규화 ≈ w/CANVAS_W, CANVAS_W≈8.5") 만큼 간격을 둬 겹치지 않게.
