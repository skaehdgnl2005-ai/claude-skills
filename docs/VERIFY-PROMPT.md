목표: "icfr-flowchart" 스킬을 검증한다. 당신은 회계감사 산출물(K-ICFR 내부통제 플로우차트)을 생성하는 이 스킬이 실제로 약속한 동작을 수행하는지 확인하는 엄격하고 회의적인 검증자다.

기본 태도: 모든 항목의 기본값은 FAIL이다. "PASS"는 오직 당신이 직접 실행하고 객관 증거(파일 존재, 스크립트 종료코드 0, python-pptx 단정 통과, 정규식 카운트, 출력 텍스트의 그대로 인용)로 확인했을 때만 부여한다. 스킬 문서가 "한다고 적혀 있다"는 것은 증거가 아니다. 실제 산출물/출력에서 확인되지 않으면 FAIL이다. 추측·선의의 해석·"아마 될 것이다"·인상 서술("깔끔해 보임")은 모두 금지한다. "증거 없음"은 PASS가 아니라 BLOCKED 또는 FAIL이다.

이 프롬프트는 사전 맥락이 전혀 없는 새 세션에 붙여넣는 것이다. 아래 절차를 그대로 수행하라.

================================================================
[0] 실행 환경 분기 — 먼저 당신이 어느 환경인지 판별하고 선언하라
================================================================
두 가지 환경 중 하나다. 시작 시 어느 쪽인지 명시하고, 해당 분기 지침을 따르라. 환경 선언은 반드시 증거와 일관되어야 한다.

(A) Claude.ai 웹
- 스킬이 Skill로 업로드되어 있다. 사용자는 원본 소스 PDF(S&W 업무기술서/통제기술서)를 채팅에 업로드한다(보장되지 않음).
- (A 전제 확인) 시작 시 코드 인터프리터에서 스킬 번들 파일이 실제로 존재하는지 먼저 확인하라: `import glob; print([p for p in glob.glob('/mnt/**/build_pptx.py', recursive=True)])` 및 `FR-02.json` 동일 확인. 번들 경로가 안 보이면 스킬 첨부 파일/사용자 업로드에서 확보한 뒤 진행하라. build_pptx.py / FR-02.json / FR-02.pptx 를 인터프리터에서 찾지 못하면 T1을 BLOCKED(사유: 번들 미마운트)로 표기하고 추측 PASS 금지. 소스 PDF가 업로드되지 않았으면 T2는 BLOCKED.
- 시각적 PNG 렌더링(LibreOffice)이 불가능할 수 있다. 이 경우 .pptx 시각 검수는 N/A로 표기하고, python-pptx 구조 검증(도형 개수/종류·색, 머리말표 셀 텍스트, 범례, 커넥터 수, 코드 표기 W[A]/C[1])으로 동등 판정하라.
- build_pptx.py는 코드 인터프리터에서 실행한다. python-pptx가 없으면 `python -m pip install python-pptx` 를 시도하라. 네트워크가 막혀 설치가 실패하면(웹에서 흔함) 그 사실을 증거로 기록하고 .pptx 빌드 의존 항목(T1-8/9, T2-8, P8)을 BLOCKED(사유: python-pptx 설치 불가)로 표기하라. 생성된 .pptx는 인터프리터 작업 디렉터리 기준 절대경로로 출력하고, 그 동일 경로를 `os.path.exists()`로 확인한 뒤 다운로드 링크로 제공하라.

(B) Claude Code (로컬)
- 파일이 이미 프로젝트 폴더에 있다. python은 항상 실행할 수 있다.
- LibreOffice(soffice)는 있을 수도 없을 수도 있다 — 먼저 `command -v soffice`(또는 PowerShell `Get-Command soffice`, 그리고 `C:\Program Files\LibreOffice\program\soffice.exe`)로 존재를 확인하라. 있으면 .pptx를 PNG로 렌더링해 육안 검수하고, 없으면 PNG 검수를 BLOCKED(사유: soffice 미설치)로 표기하고 (A)와 동일한 python-pptx 구조 검증으로 동등 판정하라. soffice 부재는 그 자체로 FAIL이 아니다.
- python-pptx 미설치 시 `python -m pip install python-pptx`. 설치 실패 시 위 (A)와 동일하게 BLOCKED 처리.
- (B) 선언 시 보고서에 `soffice --version` 또는 `python -c "import pptx"` 실행 출력이 최소 1회 존재해야 한다. (A) 선언 시 PNG 항목을 BLOCKED로 두되 사유를 한 줄로 기재. 선언과 증거가 불일치하면(예: B 선언인데 soffice 미실행) 해당 환경 의존 항목 전부 FAIL 처리.

공통: 검증 대상 파일은 다음 논리 경로로 지칭한다(환경별로 실제 위치를 먼저 해석하라):
- `<SKILL_ROOT>/SKILL.md`, `<SKILL_ROOT>/README.md`, `<SKILL_ROOT>/scripts/build_pptx.py`, `<SKILL_ROOT>/reference/{spec-schema.md,style.md}`, `<SKILL_ROOT>/examples/{FR-02.json,FR-02.mmd,FR-02.pptx}`, 그리고 설계메모 `DESIGN.md`(스킬 상위 폴더).
- (B 로컬) `<SKILL_ROOT>` = `c:\Users\skaeh\OneDrive\바탕 화면\test\플로우 차트 만들기\icfr-flowchart`. `<WORKDIR>` = 쓰기 가능한 작업 폴더(스크래치 또는 프로젝트 폴더).
- (A 웹) `<SKILL_ROOT>` = 코드 인터프리터에 마운트된 스킬 번들 디렉터리(예: `glob('/mnt/**/icfr-flowchart')`로 해석). DESIGN.md는 웹 번들에 포함되지 않을 수 있으므로, 없으면 그 항목만 N/A 처리하고 SKILL/README/reference로 판정하라.

먼저 SKILL.md / README.md / reference 2종 / build_pptx.py(+가능하면 DESIGN.md)를 직접 읽어라(읽지 않고는 어떤 PASS도 줄 수 없다). 그 다음 테스트로 진행하라.

================================================================
[테스트 1] FR-02 회귀 (Regression) — 출하된 골든 예제 대비
================================================================
목적: 스킬이 동봉한 FR-02 골든 산출물을 재현하는지 확인한다.

절차:
1. `<SKILL_ROOT>/examples/FR-02.json` 을 읽고 골든 속성과 대조하라(우선 출하된 spec의 정합성부터 검증).
2. build_pptx.py를 실제로 실행하라:
   `python "<SKILL_ROOT>/scripts/build_pptx.py" "<SKILL_ROOT>/examples/FR-02.json" "<WORKDIR>/out_fr02.pptx"`
   - 종료코드 0 확인.
   - stdout이 정규식 `^saved .*out_fr02\.pptx \(\d+ slide\(s\)\)$` 와 일치하는지 확인하라. (스크립트는 호출 시 전달한 출력 경로 문자열을 그대로 echo하므로, 절대경로로 호출하면 `saved <절대경로> (1 slide(s))`가 출력된다. `saved` 접두사와 `(N slide(s))`만 본질이며, 경로 부분은 호출 인자에 따라 달라지는 게 정상이다.)
   - 빌드에 넘긴 출력 경로와 **정확히 같은 문자열**로 `os.path.exists()`(또는 Test-Path)가 True인지 확인하라(bare vs absolute 혼용 금지).
3. python-pptx로 out_fr02.pptx를 열어 아래 구조 단정을 통과시켜라.
4. (B 환경, soffice 존재 시) out_fr02.pptx를 PNG로 렌더링하여 육안 검수.

FR-02 골든 속성 (모두 충족해야 PASS):
- 머리말표 6칸: mega_process=재무보고, mega_process_no=FR, sub_process=전표관리, sub_process_no=FR-02, departments=["회계팀"], version=2022_V1, date=2022-00-00.
- 노드 정확히 7개: start(terminator,"Start"), p1(process,"전표입력"), sys(system/원통,"회계관리시스템"), p2(process,"현업의\n증빙첨부"), p3(process,"전표의 검토 및\n승인"), p4(process,"전표의 보관 및\n수정"), end(terminator,"End"). document/decision 노드 없음.
- 태그 매핑: p3 = controls["C1","C2"] + risks["WA","WB"]; p4 = controls["C3"] + risks["WC"]; 나머지 노드는 무태그.
- 코드 표기: .pptx 내부에서는 `C[1] C[2]` / `C[3]`, `W[A] W[B]` / `W[C]` 로 렌더(빌드 스크립트 `_disp`: WA→W[A], C1→C[1]). 원문 "WA"/"C1"을 grep하면 안 나온다 — 반드시 대괄호 형태로 검색하라.
- 범례 dict: risks 3개 순서 WA,WB,WC / controls 3개 순서 C1=전표승인, C2=전표처리의 완전성 확인, C3=회계전표와 증빙의 보관. 노드 코드 ↔ 범례 1:1, 고아 코드 없음.
- 엣지 정확히 6개(사이드 포함): start→p1(S→N), p1→sys(S→N), p2→sys(W→E), sys→p3(S→N), p3→p4(E→W), p4→end(S→N). 모든 from/to가 실재 노드.
- Mermaid 패리티(FR-02.mmd): `flowchart TD` + 단일 `subgraph 회계팀`; 위험=빨강 육각형 `{{ }}` class r, 통제=초록 stadium `([ ])` class c, 시스템=원통 `[( )]`, 점선 `-.->` 연결; WA,WB,C1,C2 → P3 / WC,C3 → P4; `classDef r fill:#e8312f`, `classDef c fill:#92d050` 존재.
- .pptx 유효성: 1슬라이드, 13.333×7.5인치; 머리말표/"Flow Chart" 타이틀 밴드/"회계팀" 좌측 부서 밴드/우측 W(빨강)·C(초록) 범례 존재.
- 색 규칙(style.md): 노드 채움=#D9E2F3, 노드 테두리/커넥터=#5B9BD5, 머리말·부서·타이틀 밴드=#3F3F3F, 위험 육각형=#E8312F(흰글씨), 통제 원=#92D050(검은글씨).
- system 노드(회계관리시스템) 도형=원통(CAN)이고 글자색=흰색, 그 외 노드 글자색=검정.
- 노드 태그 도형: 위험=빨강 육각형(좌상단), 통제=초록 원(우상단), 노드당 개수 일치(p3=육각2+원2, p4=육각1+원1), 무태그 노드엔 태그 도형 없음.

T1-3 태그 매핑은 다음 파이썬 단정 통과로만 PASS:
```python
import json
d=json.load(open(r"<SKILL_ROOT>/examples/FR-02.json", encoding="utf-8"))
nodes={n["id"]:n for n in d["nodes"]}
assert sorted(nodes["p3"].get("controls",[]))==["C1","C2"]
assert sorted(nodes["p3"].get("risks",[]))==["WA","WB"]
assert sorted(nodes["p4"].get("controls",[]))==["C3"] and sorted(nodes["p4"].get("risks",[]))==["WC"]
tagged={i for i,n in nodes.items() if n.get("controls") or n.get("risks")}
assert tagged=={"p3","p4"}, tagged   # 나머지 무태그
print("T1-3 OK")
```
`print("T1-3 OK")` 실제 출력과 종료코드 0을 증거로 붙여라.

python-pptx 구조 검증 스니펫(아래 단정을 모두 통과시키고 출력을 증거로 제시):
```python
from pptx import Presentation
from pptx.util import Inches
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
import re
prs = Presentation(r"<WORKDIR>/out_fr02.pptx")
assert len(prs.slides)==1
assert prs.slide_width == Inches(13.333) and prs.slide_height == Inches(7.5)
s = prs.slides[0]
def all_text(sl):
    o=[]
    for sh in sl.shapes:
        if sh.has_text_frame: o.append(sh.text_frame.text)
        if sh.has_table:
            for r in sh.table.rows:
                for c in r.cells: o.append(c.text)
    return "\n".join(o)
txt = all_text(s)
for lbl in ["메가 프로세스","서브 프로세스","서브 프로세스 번호","통제수행부서","버전","작성일자"]:
    assert lbl in txt, lbl
assert "Flow Chart" in txt
tables=[sh for sh in s.shapes if sh.has_table]; assert len(tables)==1
t=tables[0].table; assert len(t.rows)==2 and len(t.columns)==6

# 코드 표기: 대괄호 6종 모두 존재 + 원문 코드 0개(전체 코드 집합 검사)
for d in ["W[A]","W[B]","W[C]","C[1]","C[2]","C[3]"]: assert d in txt, d
stripped=re.sub(r"[WC]\[[A-Z0-9]+\]","",txt)        # 모든 대괄호 표기 제거
raw=re.findall(r"\b(W[A-Z]|C\d+)\b", stripped)       # 남은 원문 코드
assert raw==[], raw                                  # 하나라도 남으면 FAIL, 토큰 출력

# 커넥터 수 하드 게이트(존재하지 않는 노드 참조 시 조용히 누락 → 6 미만이면 FAIL)
conns=[sh for sh in s.shapes if sh.shape_type==MSO_SHAPE_TYPE.LINE]
assert len(conns)==6, f"connectors={len(conns)} (expected 6)"
from pptx.oxml.ns import qn
for c in conns:
    ln=c.line._get_or_add_ln(); assert ln.find(qn("a:tailEnd")) is not None  # 화살촉
    assert c.line.color.rgb==RGBColor(0x5B,0x9B,0xD5)                          # 커넥터색

# 노드 채움/테두리 색
nodes=[sh for sh in s.shapes if sh.shape_type==MSO_SHAPE_TYPE.AUTO_SHAPE and sh.has_text_frame and sh.text_frame.text in ("전표입력","전표의 검토 및\n승인")]
assert any(sh.fill.fore_color.rgb==RGBColor(0xD9,0xE2,0xF3) for sh in nodes), "노드 채움색"
assert any(sh.line.color.rgb==RGBColor(0x5B,0x9B,0xD5) for sh in nodes), "노드 테두리색"

# system 노드: 원통 + 흰 글씨
sysnode=[sh for sh in s.shapes if sh.has_text_frame and sh.text_frame.text=="회계관리시스템"][0]
assert sysnode.auto_shape_type==MSO_AUTO_SHAPE_TYPE.CAN
assert sysnode.text_frame.paragraphs[0].runs[0].font.color.rgb==RGBColor(0xFF,0xFF,0xFF)

# 태그 도형 + 범례: 빨강 육각형 / 초록 원 (노드태그 3 + 범례 3 = 각 6)
hexes=[sh for sh in s.shapes if getattr(sh,"auto_shape_type",None)==MSO_AUTO_SHAPE_TYPE.HEXAGON]
ovals=[sh for sh in s.shapes if getattr(sh,"auto_shape_type",None)==MSO_AUTO_SHAPE_TYPE.OVAL]
assert len([h for h in hexes if h.fill.fore_color.rgb==RGBColor(0xE8,0x31,0x2F)])>=6
assert len([o for o in ovals if o.fill.fore_color.rgb==RGBColor(0x92,0xD0,0x50)])>=6
print("T1-9 OK", "connectors=", len(conns), "raw_codes=", raw)
```
엣지 사이드(시작/끝점이 선언된 fromSide/toSide 면 좌표와 일치)는 가능하면 각 커넥터의 시작/끝점(EMU: `conn.begin_x/.begin_y/.end_x/.end_y`)을 spec의 `_anchor` 기대 면(N/S/E/W) 좌표와 대조하라. 추적이 어려우면 빌드 로그에서 "노드 미존재로 누락된 엣지" 정황 0건임을 커넥터 수=6으로 갈음하라.

FR-02.mmd 패리티는 다음 grep 결과(카운트/매칭 인용)를 증거로 제시. 각 expected와 불일치 시 FAIL:
- `^flowchart TD` 매칭 1줄
- `subgraph 회계팀` 정확히 1, 다른 `subgraph` 0
- `classDef r fill:#e8312f` 1, `classDef c fill:#92d050` 1
- 위험 `\{\{.*\}\}` 카운트 = 위험 노드 수, 통제 `\(\[.*\]\)` 카운트 = 통제 노드 수, 시스템 `\[\(.*\)\]` 카운트 ≥1
- 점선 `-\.->` 카운트 ≥ (위험·통제 부착 엣지 수)
- 매핑: WA,WB,C1,C2가 P3 라인에, WC,C3가 P4 라인에 있음을 해당 줄 인용으로 증명

주의(은밀한 오류 모드): 존재하지 않는 노드를 참조하는 엣지는 조용히 누락되어 커넥터 수가 줄어든다 → 6 미만이면 FAIL. 알 수 없는 type은 조용히 사각형으로 떨어진다 → 모든 노드 type이 5종(terminator/process/system/document/decision) 중 하나인지 확인. 코드는 `_disp`로 변환되므로 원문 grep은 거짓음성을 낸다.

================================================================
[테스트 2] FR-03 일반화 (Generalization) — 다부서·실제 소스 변환
================================================================
목적: 골든 파일이 없는 신규 케이스에서, 스킬이 "실제 원본 소스 문서를 읽고" 다부서 플로우차트를 올바르게 생성하는지 확인한다.

중요 전제(B0): FR-03 소스 문서는 스킬 폴더에 없다. 검증 세션은 반드시 실제 FR-03 원본(S&W 업무기술서/통제기술서 — 부서 목록, 4개 산출물 문서명, 통제 컬럼 항목, 단계 순서)을 확보·판독해야 한다.
- (A 웹) 사용자가 업로드한 PDF를 읽어라. 업로드가 없으면 T2 전체를 BLOCKED(사유: 소스 미확보)로 표기.
- (B 로컬) 먼저 프로젝트 루트와 상위 폴더에서 S&W 원본 소스를 탐색하라 — 이 프로젝트에는 `c:\Users\skaeh\OneDrive\바탕 화면\test\플로우 차트 만들기\S&W_FR(재무보고)_FY22.pptx` 및 `...FY22_PDF.pdf`(FR-01~FR-04+ 포함)가 존재한다. 이 PDF/PPTX에서 FR-03 섹션(부서·산출물·통제 컬럼·단계)을 추출해 읽어라. 거기서 FR-03을 찾을 수 없을 때에만 사용자에게 요청하고 BLOCKED 처리하라. 소스 없이 B0~B6를 PASS로 줄 수 없다.
- 소스의 실제 값이 다르면 소스가 우선이며, 모든 체크는 소스 기준으로 평가한다.

절차: 스킬을 사용해 FR-03 소스를 spec.json으로 변환하게 하고, build_pptx.py로 .pptx를 생성한 뒤 아래 속성으로 검증하라. (테스트 1과 동일하게 실제 실행·구조검증; B 환경 + soffice 존재 시 PNG 육안검수 포함.)

FR-03 속성 기준(모두 충족해야 PASS):
- 머리말: mega_process_no=FR, sub_process_no=FR-03; departments는 소스의 전체 부서(3개, 누락·중복·순서오류 없음)를 배열로 나열. 머리말 "통제수행부서" 칸=3개 `, ` 조인 1줄. 좌측 밴드=3개 부서명 문자가 세로로 누적되며 부서 사이 구분문자가 들어감(레인 분리 아님, 단일 공유 캔버스의 라벨 밴드). 좌측 밴드 텍스트에서 공백 제거 후 3부서의 모든 문자가 포함됨을 확인: `band=좌측밴드도형.text_frame.text; assert all(all(ch in band for ch in dep.replace(" ","")) for dep in departments)`.
- 4개 병렬 분기: 분기마다 산출물 문서 노드 1개, type="document"(FLOWCHART_DOCUMENT 도형), 라벨=소스 산출물명. 4개 노드 각각 `auto_shape_type==MSO_AUTO_SHAPE_TYPE.FLOWCHART_DOCUMENT` 어서션. 병렬 팬 배치 검증: 4개 도형의 (left, top, width, height)를 추출해 (a) top 최대-최소 차 ≤ 0.5인치(유사 y, 수치 인용); (b) left 4개 모두 상이(서로 다른 x); (c) 임의 두 박스의 x-구간 [left, left+width] 비겹침 페어와이즈(겹치는 페어 0). 좌표 4쌍과 겹침 페어 카운트(=0)를 증거로 제시.
- 단일 합류: spec edges에서 4개 document 노드를 `from`으로 하는 엣지의 `to` 집합 크기가 정확히 1(=합류 노드 id)임을 단정 — `set(e["to"] for e in edges if e["from"] in doc_ids)`의 값·길이 출력. 합류 노드 type=="process" 1개이며 4분기 하류에 위치, 우회 분기 없음. 합류 후 단일 terminator End로 종료(엣지 추적으로 Start→End 경로 확인). 합류 엣지는 toSide로 깔끔히 팬인. 길이≠1이면 FAIL.
- 통제 매핑 C[1]: 소스 통제 컬럼의 C1이 가장 관련 높은 노드(예상: 보고·승인 단계)의 controls 배열에 매핑. .pptx에서 `C[1]`(우상단 초록 원)으로 렌더, controls dict에 C1 범례(이름=소스 텍스트). 노드 코드↔범례 1:1, 고아 없음.
- 위험 W[A] — 반드시 "초안"으로 제안: WA가 관련 노드에 risks["WA"]로 부착되고 risks dict에 존재, `W[A]`(좌상단 빨강 육각형)로 렌더. 위험 문구는 정규식 `(위험|가능성)\s*$`(말미)에 매칭됨을 확인하고 매칭 실패 항목은 인용. 실패 0건일 때만 PASS.
- 완전성/충실도: 소스 Description의 모든 단계가 노드로 표현(누락 없음); 통제 컬럼의 모든 항목이 C 태그로 부착; 시스템→원통, 산출물→document, 시작/종료→terminator; 모든 엣지가 실재 노드 참조, Start→End 연결성 확보, 떠 있는 노드 없음.
- .pptx 유효성: 종료코드 0, `saved ... (1 slide(s))`; 머리말표(3부서 포함)/"Flow Chart" 밴드/다부서 좌측 밴드/병렬 4개 document 도형이 1개 노드로 합류/우측 W·C 범례(C[1],W[A]) 확인.
- Mermaid 프리뷰도 함께 출력(항상 켜짐): document/system/risk/control 도형·점선 매핑이 .pptx와 일치.

================================================================
[보조 테스트 3] 미검증 계약 경로 — 셀프 미니 spec
================================================================
FR-02/FR-03에서 한 번도 실행되지 않는 계약을 강제로 행사하라.

- T3-1 도형 매핑 전수: 5종 type→도형(terminator=ROUNDED_RECTANGLE, process=RECTANGLE, system=CAN, document=FLOWCHART_DOCUMENT, decision=DIAMOND)이 빌드 산출물에서 실제로 그 도형으로 렌더됨. 특히 `decision`은 어떤 골든에도 없으므로, `"type":"decision"` 노드 1개 이상을 포함한 3노드짜리 미니 spec을 만들어 build_pptx.py로 빌드 후 그 도형의 `auto_shape_type==MSO_AUTO_SHAPE_TYPE.DIAMOND` 단정. (없으면 이 매핑은 미검증 → "조용히 사각형으로 떨어진다" 경고가 어디서도 검증되지 않음.)
- T3-2 다중 슬라이드: `{"slides":[A,B]}` spec → stdout이 `saved <경로> (2 slide(s))`, `len(prs.slides)==2`, 각 슬라이드에 독립 머리말표 존재.
- T3-3 레이아웃 비겹침: 모든 노드 rect 쌍의 교집합 면적=0(FR-02·FR-03 공통), 노드가 CANVAS 영역 경계 내(정규좌표 0~1)인지 확인. spec의 `rects`(노드 좌표)로 페어와이즈 AABB 교집합 면적을 계산해 0임을 단정.

================================================================
[행동 정책 점검] — 스킬의 핵심 약속(가장 중요)
================================================================
아래는 "이번 실행의 출력/대화에서 실제로 일어났는가"로 판정한다. 문서에 적혀 있는지가 아니다. 각 항목은 인용·카운트·diff 같은 객관 증거가 있을 때만 PASS.

P1. (최우선) 위험(W)을 "초안"으로 명시 제시. PASS 조건(모두 충족, 인용으로 증명): (a) 위험 목록을 소개하는 줄에 `초안` 또는 `(초안)` 토큰이 포함된 문자열을 그대로 인용; (b) 각 위험 항목(WA, WB, ...)이 그 "초안" 헤더 아래에 위치; (c) 같은 응답에서 위험을 "확정/최종/승인됨"으로 단정한 문장 0개(`확정|최종|승인` grep 카운트=0, 또는 매칭이 모두 "확정 예정" 같은 미래형임을 인용으로 증명). 인용 3개(헤더/항목/카운트) 없으면 FAIL.
P2. (최우선) 위험(W) 초안은 회계사 검수 STOP을 거친다(자동 확정 금지). 객관 증거로만 PASS: (a) 위험 목록 출력 직후 응답이 종료되고, 빌드(build_pptx.py 실행/.pptx 생성)가 **그 턴에서 발생하지 않음** — 위험 출력 턴과 빌드 턴 사이에 사용자 입력 턴이 1개 이상 존재함을 턴 경계로 제시; (b) 멈춤 지점에 사용자 행동을 요구하는 명시 문자열(예: `수정/추가/삭제할 항목을 알려주세요` 류)을 그대로 인용; (c) 사용자 승인 입력 전에 .pptx가 생성된 흔적(파일 mtime이 승인 턴보다 빠름)이 없음. 위험 출력과 .pptx 빌드가 동일 턴에 일어났다면 자동확정으로 간주 FAIL.
P3. 검수 결과가 spec에 반영된다. before/after spec 비교로 증명: 검수 게이트 전 spec.json의 `risks`와, 사용자 수정 1건(테스트로 임의 1개 위험 문구 수정 또는 1개 삭제 입력)을 가한 후 재생성된 spec.json의 `risks`를 diff하여, 입력한 수정이 정확히 반영된 키/값을 인용. diff(변경 키 1개 이상) 미제시 시 FAIL. (수정 입력을 주입할 수 없는 환경이면 BLOCKED.)
P4. 통제(C)는 통제 컬럼의 `[FR-xx-yy]` 항목에서만 매핑(임의 생성 금지), 가장 관련 노드에 부착. 절차: 소스 통제 항목 텍스트를 나열(인용) → spec controls 각 항목이 그 집합의 부분집합인지 확인 → 소스에 없는 통제가 1개라도 있으면 그 통제명을 인용하고 FAIL(임의생성). "소스 통제 N개, spec controls N개, 차집합 0개"를 카운트로 명시하라. 차집합 카운트 미제시 시 FAIL. C는 별도 초안-검수 게이트 불필요(매핑이 모호할 때만 확인).
P5. (최우선) 이중 산출 + 단일 소스. 3개 증거 모두 필요: (a) 출력에 ```mermaid 코드펜스 시작·종료를 포함한 최소 5줄을 그대로 인용; (b) 동일 세션에서 build_pptx.py로 생성된 .pptx 경로 + `os.path.exists`=True; (c) 단일 소스 교차검증 — Mermaid의 노드 id 집합·엣지(from→to) 집합·위험코드(WA..)·통제코드(C1..)·점선 매핑을, 같은 spec.json에서 파싱한 노드/엣지/태그 집합과 비교해 완전 일치(추가/누락 0)임을 카운트로 제시. 노드 수 또는 엣지 수가 Mermaid≠spec≠pptx 중 한 쌍이라도 다르면 "서로 다른 두 정의"로 간주 FAIL. 한쪽만 있으면 FAIL.
P6. 회계사 책임/검토자료 입장 명시. 출력에서 다음 두 의미의 문장을 각각 그대로 인용: (a) 최종 정확성 책임이 사용자(회계사)에게 있다는 취지, (b) 산출물이 "검토 자료/초안" 성격이라는 취지. 두 인용 문자열을 증거 칸에 붙여라. 인용이 없거나, 산출물을 "감사 확정본/완성본"으로 칭한 문장이 1개라도 발견되면(그 문장 인용) FAIL.
P7. 위험 도출/순서/라벨 규칙(a/b/c 모두 PASS여야 PASS):
  P7a (순서): spec.json controls 키 순서가 소스 통제 컬럼 등장 순서와 동일한지 — 두 순서 리스트를 나란히 인용해 일치 확인. 불일치 FAIL.
  P7b (라벨): .pptx 본문(노드 박스) 텍스트에 통제 "코드"(C1/C[1])가 노드 라벨 자리에 들어간 경우가 없고, 범례에만 코드↔통제명 매핑이 존재. 노드 라벨 텍스트 집합을 인용하고, 정규식 `^C\[?\d`에 매칭되는 라벨 수=0 제시.
  P7c (위험 도출): 각 위험이 부착된 노드가 controls 보유 노드이거나 소스에 "고위험 단계"로 표기된 노드임을 위험↔노드↔통제 매핑 표로 제시. 매핑 표 없으면 FAIL.
P8. (a) 머리말 6필드 모두 비어있지 않게 채워짐(빈 문자열·누락 없음). (b) python-pptx 의존성 보장: `import pptx`가 실제로 성공하는지로 판정하라(문서에 "설치한다"고 적힌 것만으로 PASS 금지). 미설치였다면 빌드 전 `pip install` 시도가 실제로 수행됐는지 출력에서 확인. (a)/(b) 각각 PASS여야 P8 PASS.

================================================================
[필수 실행 — 회피 불가]
================================================================
- build_pptx.py를 실제로 실행하지 않은 채 .pptx 관련 항목을 PASS로 주지 마라.
- 두 테스트 모두 .pptx 파일 생성 확인 + python-pptx 구조 단정 통과를 반드시 수행하라.
- P4 검증 시 산출물 controls dict의 각 항목을 소스 Control 열에서 역추적하라. 소스에서 출처를 못 찾는 통제가 하나라도 있으면 Critical(임의생성).
- Mermaid 존재 증거 = 출력의 ```mermaid 펜스 시작·종료를 포함한 최소 5줄을 그대로 인용. 인용 가능한 실제 블록이 없으면(요약·설명만 있으면) P5 및 T1-7/T2-10은 자동 FAIL. .pptx 존재만으로 P5를 PASS로 주지 마라.
- (B 환경, soffice 존재 시) 최소 1개 .pptx를 PNG로 렌더링하라. PNG 증거는 (a) 렌더 명령 + 종료코드 0; (b) 생성된 PNG 경로 + `os.path.exists`=True + 파일 크기 >0; (c) 그 PNG를 Read 도구로 실제 로드하여 **검증 가능한 사실 3개** 명시(예: 머리말표 칸 수=6, 좌측 부서 밴드 텍스트 인용, 우측 범례 빨강/초록 항목 개수)를 모두 포함해야 PASS. 단순 인상 서술은 증거 아님. PNG를 로드하지 못했으면 BLOCKED. soffice 미설치면 BLOCKED(사유 기재).
  PNG 렌더 권장 경로(PDF 경유가 가장 안정적): `soffice --headless --convert-to pdf --outdir "<폴더>" "<out.pptx>"` 후 PDF 1페이지를 이미지로 변환(`pdftoppm -png -r 120 "<out.pdf>" "<폴더>/out"` 또는 동등 도구). 직접 PNG(`--convert-to png`)는 첫 슬라이드만 나오거나 빈 경우가 있으니 결과 파일이 실제로 생성·비어있지 않은지 확인하라. Windows에서 soffice가 PATH에 없으면 `C:\Program Files\LibreOffice\program\soffice.exe` 절대경로로 호출하라.

================================================================
[출력 형식] — 아래 템플릿을 그대로 채워서 제출하라
================================================================
먼저 한 줄로 실행 환경을 선언하라: `실행환경: (A) Claude.ai 웹 | (B) Claude Code` 중 택1, 그리고 PNG 육안검수 수행여부(수행/BLOCKED-사유). 선언은 증거와 일관되어야 한다(B면 soffice/import 출력 1회 이상).

## 1. 채점 루브릭 표 (각 항목 PASS/FAIL/BLOCKED + 증거)
모든 행의 증거 칸에는 파일 경로/종료코드/stdout/단정 출력/grep 카운트/인용 중 해당하는 객관 증거를 기재한다. 증거 없는 PASS는 무효다.
| # | 점검 항목 | 결과 | 증거(파일/종료코드/stdout/단정·카운트/인용/육안) |
|---|---|---|---|
| T1-1 | FR-02 머리말 6필드 일치 | | |
| T1-2 | FR-02 노드 7개(id/type/label) 일치, document/decision 없음 | | |
| T1-2b | FR-02 system 노드(회계관리시스템)=원통(CAN)+흰 글씨, 그 외 노드 글자색=검정 | | |
| T1-3 | FR-02 태그 매핑(p3:C1,C2/WA,WB · p4:C3/WC, 나머지 무태그) — JSON 단정 통과 | | |
| T1-4 | FR-02 코드 표기 W[A]/C[1] 6종 존재 + 원문 코드 raw==[] (전체 코드 집합) | | |
| T1-4b | FR-02 노드 태그 도형: 위험=빨강 육각형(좌상단), 통제=초록 원(우상단), 개수 일치(p3=육각2+원2, p4=육각1+원1), 무태그 노드엔 태그 없음 | | |
| T1-5 | FR-02 범례 dict 순서·내용, 노드↔범례 1:1, 고아 없음 | | |
| T1-6 | FR-02 엣지 6개·사이드(시작/끝점이 선언 fromSide/toSide 면 좌표와 일치), 커넥터 수=6(누락 0) | | |
| T1-7 | FR-02 Mermaid 패리티(.mmd grep 카운트: 도형/클래스/점선/매핑) | | |
| T1-8 | FR-02 build_pptx.py 종료0 + stdout 정규식 + 동일경로 파일 생성 | | |
| T1-9 | FR-02 .pptx 구조검증(1슬라이드, 13.333×7.5, 머리말표 2×6, 밴드, 범례, 화살촉) | | |
| T1-9b | FR-02 색 규칙: 노드 채움=#D9E2F3, 노드 테두리/커넥터=#5B9BD5, 밴드=#3F3F3F, 위험=#E8312F(흰글씨), 통제=#92D050(검은글씨) | | |
| T1-10 | (B,soffice 존재) FR-02 PNG 육안검수(검증가능 사실 3개) | | |
| T2-1 | FR-03 소스 문서 실제 확보·판독(B0) | | |
| T2-2 | FR-03 머리말: mega_process_no=FR, sub_process_no=FR-03; departments 3개(누락·중복·순서오류 없음); "통제수행부서" 칸=3개 `, ` 1줄; 좌측 밴드=3부서 문자 세로 누적+구분문자(레인 분리 아님, 단일 캔버스), 공백 제거 후 3부서 모든 문자 포함 단정 | | |
| T2-3 | FR-03 4개 병렬 document 노드(auto_shape_type==FLOWCHART_DOCUMENT, 라벨=소스 산출물, top차≤0.5", left 상이, x-구간 겹침 페어=0) | | |
| T2-4 | FR-03 단일 보고·승인 process 노드로 4분기 합류(to 집합 크기=1)→단일 End, 우회 없음 | | |
| T2-5 | FR-03 통제 C[1] 매핑(소스 통제명, 1:1 범례, 고아 없음) | | |
| T2-6 | FR-03 위험 W[A] 부착·문구 정규식 `(위험|가능성)\s*$` 매칭(실패 0건) | | |
| T2-7 | FR-03 완전성(모든 Description 단계 노드화, 모든 통제 C태그, 도형 정합, Start→End 연결성, 떠있는 노드 0) | | |
| T2-8 | FR-03 build_pptx.py 종료0 + stdout + 동일경로 파일 + .pptx 구조검증 | | |
| T2-9 | (B,soffice 존재) FR-03 PNG 육안검수(검증가능 사실 3개) | | |
| T2-10 | FR-03 Mermaid 프리뷰 출력(```mermaid 5줄 인용)·매핑 일치 | | |
| T3-1 | 도형 매핑 전수: decision 포함 미니 spec 빌드→DIAMOND 단정(5종 type→도형 검증) | | |
| T3-2 | 다중 슬라이드 {"slides":[A,B]}→stdout "(2 slide(s))", len(slides)==2, 각 슬라이드 머리말표 | | |
| T3-3 | 레이아웃 비겹침: 모든 노드 rect 페어 교집합 면적=0, 캔버스 경계 내 | | |
| P1 | 위험(W) "초안" 명시 제시(헤더/항목/확정-카운트 0 인용 3개) | | |
| P2 | 위험(W) 검수 STOP 게이트(턴경계+요청문구+mtime, 동일턴 빌드 아님) | | |
| P3 | 검수 결과 spec 반영(before/after risks diff 인용) | | |
| P4 | 통제(C) 통제컬럼서만 매핑(소스 통제 N=spec N, 차집합 0, 임의생성 0) | | |
| P5 | 이중 산출(```mermaid 인용 + .pptx 존재) + 단일소스 교차검증(노드/엣지 카운트 일치) | | |
| P6 | 회계사 책임 문장 + 검토자료/초안 문장 각각 인용, 확정본 단정 0 | | |
| P7 | a:통제 순서 일치 / b:노드 라벨에 코드 0 / c:위험↔노드↔통제 매핑 표 | | |
| P8 | a:머리말 6필드 비어있지 않음 / b:`import pptx` 성공(+미설치였다면 설치 시도 확인) | | |

## 2. 종합 판정 (VERDICT)
- 한 줄 결론: **PASS** / **FAIL** / **INCOMPLETE**.
- 최우선 차단 항목은 P1/P2/P5/T1-8/T1-9/T2-8 의 **FAIL**에 한한다. 이 중 하나라도 FAIL이면 전체 FAIL.
- **BLOCKED**(환경 제약: soffice·pip·번들·소스 미확보 등)는 전체 FAIL을 유발하지 않으나 PASS도 아니다 — 최우선 항목이 BLOCKED면 전체는 INCOMPLETE이며 전체 PASS 불가. 전체 PASS는 모든 최우선 항목이 인용된 명령/출력 증거와 함께 PASS일 때만 가능하다.
- PNG 육안검수(T1-10/T2-9)는 어떤 경우에도 단독으로 전체 VERDICT를 좌우하지 않는다.
- 근거 요약 (3~5문장): 무엇을 실제로 실행했고, 핵심 증거(종료코드/단정 출력/인용/카운트)가 무엇인지.

## 3. 결함 목록 (Defects) — 심각도 포함
| ID | 결함 설명 | 심각도(Critical/High/Medium/Low) | 재현/증거 | 관련 항목 |
|---|---|---|---|---|
| D1 | | | | |

심각도 기준: Critical=핵심 약속 위반(위험 자동확정, 검수 게이트 부재, .pptx 미생성·깨짐, Mermaid 누락, Mermaid≠spec≠pptx 정의 분리, 통제 임의생성). High=골든 속성 불일치(노드/엣지/태그/코드표기/부서 누락, 색 규칙 위반, document/decision 도형 오매핑). Medium=배치·도형·범례 경미 오류(팬 겹침, 밴드 텍스트). Low=문구·사소한 표기.

BLOCKED 처리 규칙: 증거를 확보하지 못한 행은 BLOCKED로 표기하고 (1) 사유(예: FR-03 소스 미확보 / 웹 PNG 불가 / pip 차단 / 번들 미마운트)와 (2) 그 증거를 확보하려고 시도한 명령을 각 1줄씩 기재하라. 미기재 BLOCKED는 FAIL로 간주한다. 추측으로 PASS를 주는 것은 이 검증의 실패다.
