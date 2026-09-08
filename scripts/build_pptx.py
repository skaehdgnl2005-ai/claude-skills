#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_pptx.py — 내부회계관리제도(K-ICFR) 프로세스 플로우차트 PPTX 생성기

사용법:
    python build_pptx.py <spec.json> <out.pptx>

입력 JSON 스키마는 reference/spec-schema.md 참고.
한 개의 서브프로세스 = 슬라이드 1장 (S&W 양식: 머리말표 / 부서 스윔레인 /
흐름 캔버스 / 오른쪽 위험(W)·통제(C) 범례).

여러 서브프로세스를 한 파일에 담으려면 spec 을 {"slides":[ ... ]} 로 주면 됨.
"""
import json
import sys

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

# ---- palette (S&W 양식 근사) -------------------------------------------------
DARK      = RGBColor(0x3F, 0x3F, 0x3F)
NODE_FILL = RGBColor(0xD9, 0xE2, 0xF3)
NODE_LINE = RGBColor(0x5B, 0x9B, 0xD5)
RISK_FILL = RGBColor(0xE8, 0x31, 0x2F)
CTRL_FILL = RGBColor(0x92, 0xD0, 0x50)
IPE_FILL  = RGBColor(0x1F, 0x4E, 0x79)   # IPE 파랑(짙은 파랑, 흰 글씨) — 범례의 IPE 평행사변형
SO_HEADER = RGBColor(0xAD, 0xB9, 0xCA)   # Service Organisation 머리띠(연회색-파랑)
LINE_CLR  = RGBColor(0x5B, 0x9B, 0xD5)
LANE_LINE = RGBColor(0x80, 0x80, 0x80)   # swimlane divider
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
BLACK     = RGBColor(0x1A, 0x1A, 0x1A)
FONT      = "Malgun Gothic"

# 도형 매핑. S&W 확장 범례(도형 이미지)의 모든 도형을 지원한다.
# process=manual(사람이 하는 일), automated=시스템 자동수행(predefined process),
# systematic_decision=시스템 자동판단(이중선 마름모), service_org=외부 서비스조직,
# offpage=다른 프로세스로 연결(off-page reference), ipe=Information Produced by Entity(평행사변형)
SHAPE_MAP = {
    "terminator":          MSO_SHAPE.ROUNDED_RECTANGLE,
    "process":             MSO_SHAPE.RECTANGLE,   # Manual Activity
    "manual":              MSO_SHAPE.RECTANGLE,   # alias of process
    "automated":           MSO_SHAPE.FLOWCHART_PREDEFINED_PROCESS,  # Automated Activity
    "system":              MSO_SHAPE.CAN,
    "document":            MSO_SHAPE.FLOWCHART_DOCUMENT,
    "decision":            MSO_SHAPE.DIAMOND,
    "systematic_decision": MSO_SHAPE.DIAMOND,     # + 이중 외곽선(자동판단)
    "service_org":         MSO_SHAPE.RECTANGLE,   # + 머리띠(외부 서비스조직)
    "service_organization":MSO_SHAPE.RECTANGLE,   # alias
    "offpage":             MSO_SHAPE.FLOWCHART_OFFPAGE_CONNECTOR,  # Off-page reference
    "off_page":            MSO_SHAPE.FLOWCHART_OFFPAGE_CONNECTOR,  # alias
    "ipe":                 MSO_SHAPE.PARALLELOGRAM,  # IPE (독립 도형)
    "connector":           MSO_SHAPE.FLOWCHART_CONNECTOR,  # on-page 연결자(작은 원)
    "text":                MSO_SHAPE.RECTANGLE,   # 자유 주석(Insert Text) — 채움 없음
}
DEFAULT_SIZE = {  # (w, h) inches
    "terminator":          (1.20, 0.50),
    "process":             (1.70, 0.80),
    "manual":              (1.70, 0.80),
    "automated":           (1.70, 0.80),
    "system":              (1.40, 1.00),
    "document":            (1.50, 0.85),
    "decision":            (1.70, 1.00),
    "systematic_decision": (1.80, 1.05),
    "service_org":         (1.70, 0.85),
    "service_organization":(1.70, 0.85),
    "offpage":             (1.30, 0.80),
    "off_page":            (1.30, 0.80),
    "ipe":                 (1.60, 0.72),
    "connector":           (0.40, 0.40),
    "text":                (1.50, 0.44),
}
# 채움 없는(주석) 타입
NO_FILL_TYPES = {"text"}
# IPE 는 짙은 파랑 + 흰 글씨
IPE_TYPES = {"ipe"}

# ---- slide geometry (inches) -------------------------------------------------
SW, SH = 13.333, 7.5
M      = 0.18
HDR_Y, HDR_H = 0.14, 0.56
FLOW_X = M
FLOW_Y = HDR_Y + HDR_H + 0.06
FLOW_W = 9.05
FLOW_H = SH - FLOW_Y - M
TITLE_H = 0.32
BAND_W  = 0.42
CANVAS_X = FLOW_X + BAND_W + 0.08
CANVAS_Y = FLOW_Y + TITLE_H + 0.08
CANVAS_W = FLOW_W - BAND_W - 0.16
CANVAS_H = FLOW_H - TITLE_H - 0.16
LEG_X = FLOW_X + FLOW_W + 0.12
LEG_W = SW - LEG_X - M


def _set_font(run, size=9, bold=False, color=BLACK):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = FONT
    rPr = run._r.get_or_add_rPr()
    ea = rPr.makeelement(qn("a:ea"), {"typeface": FONT})
    rPr.append(ea)


def _fill_tf(shape, text, size=9, bold=False, color=BLACK, wrap=True):
    tf = shape.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for mg in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, mg, Inches(0.03))
    lines = str(text).split("\n")
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = lines[0]
    _set_font(r, size, bold, color)
    for extra in lines[1:]:
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        r2 = p2.add_run()
        r2.text = extra
        _set_font(r2, size, bold, color)


def _disp(code):
    """WA -> W[A], C1 -> C[1]."""
    if not code:
        return ""
    head, rest = code[0], code[1:]
    return f"{head}[{rest}]"


def _add_box(slide, mso, left, top, w, h, fill, line, text, size, color,
             bold=False, wrap=True):
    shp = slide.shapes.add_shape(mso, Inches(left), Inches(top), Inches(w), Inches(h))
    if fill is None:                       # 채움 없음(주석/투명 텍스트)
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(1.0)
    shp.shadow.inherit = False
    if text is not None:
        _fill_tf(shp, text, size=size, color=color, bold=bold, wrap=wrap)
    return shp


def _add_arrow(connector):
    ln = connector.line._get_or_add_ln()
    tail = ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"})
    ln.append(tail)


def _anchor(rect, side):
    l, t, w, h = rect
    return {
        "N": (l + w / 2, t),
        "S": (l + w / 2, t + h),
        "E": (l + w, t + h / 2),
        "W": (l, t + h / 2),
    }.get(side, (l + w / 2, t + h / 2))


# ---- connectors --------------------------------------------------------------
STRAIGHT, ELBOW = 1, 2          # MSO_CONNECTOR values (1=직선, 2=bentConnector3)


def _route(p1, s1, p2, s2):
    """직각(elbow) 라우팅 — 출발 면 s1 ~ 도착 면 s2 를 잇는 꺾은선 좌표.
    정답지 흐름과 동일하게 면에 수직으로 빠진 뒤, 평행 면이면 중간에서 한 번
    꺾는 Z, 수평↔수직 면이면 L 자로 꺾는다. 정렬된 좌표는 직선으로 붕괴된다."""
    x1, y1 = p1
    x2, y2 = p2
    h1 = s1 in ("E", "W")
    h2 = s2 in ("E", "W")
    if h1 and h2:                         # 수평·수평 → Z(수평/수직/수평)
        mx = (x1 + x2) / 2
        pts = [(x1, y1), (mx, y1), (mx, y2), (x2, y2)]
    elif not h1 and not h2:               # 수직·수직 → Z(수직/수평/수직)
        my = (y1 + y2) / 2
        pts = [(x1, y1), (x1, my), (x2, my), (x2, y2)]
    elif h1 and not h2:                   # 수평 출발·수직 도착 → L
        pts = [(x1, y1), (x2, y1), (x2, y2)]
    else:                                 # 수직 출발·수평 도착 → L
        pts = [(x1, y1), (x1, y2), (x2, y2)]
    out = [pts[0]]                        # 연속 중복점 제거(정렬 시 직선화)
    for p in pts[1:]:
        if abs(p[0] - out[-1][0]) > 1e-6 or abs(p[1] - out[-1][1]) > 1e-6:
            out.append(p)
    return out


def _segment(slide, x1, y1, x2, y2, arrow):
    """직선 커넥터 한 구간. arrow=True 인 마지막 구간에만 화살촉을 붙인다."""
    conn = slide.shapes.add_connector(STRAIGHT, Inches(x1), Inches(y1),
                                      Inches(x2), Inches(y2))
    conn.line.color.rgb = LINE_CLR
    conn.line.width = Pt(1.25)
    conn.shadow.inherit = False
    if arrow:
        _add_arrow(conn)
    return conn


def _header_table(slide, meta):
    cols = ["메가 프로세스", "서브 프로세스", "서브 프로세스 번호",
            "통제수행부서", "버전", "작성일자"]
    vals = [meta.get("mega_process", ""), meta.get("sub_process", ""),
            meta.get("sub_process_no", ""), ", ".join(meta.get("departments", [])),
            meta.get("version", ""), meta.get("date", "")]
    gt = slide.shapes.add_table(2, 6, Inches(M), Inches(HDR_Y),
                                Inches(SW - 2 * M), Inches(HDR_H))
    tbl = gt.table
    tbl.first_row = False
    tbl.horz_banding = False
    weights = [1.25, 1.25, 1.35, 1.55, 0.9, 1.1]
    total = SW - 2 * M
    s = sum(weights)
    for i, wgt in enumerate(weights):
        tbl.columns[i].width = Emu(int(Inches(total * wgt / s)))
    for c in range(6):
        _style_cell(tbl.cell(0, c), cols[c], DARK, WHITE, bold=True, size=10)
        _style_cell(tbl.cell(1, c), vals[c], WHITE, BLACK, bold=False, size=10)


def _style_cell(cell, text, fill, color, bold, size):
    cell.fill.solid()
    cell.fill.fore_color.rgb = fill
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    for mg in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(cell, mg, Inches(0.02))
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = str(text)
    _set_font(r, size=size, bold=bold, color=color)


def _lane_geom(n):
    """Vertical geometry (top, height) of each of n horizontal swimlanes."""
    band_top = FLOW_Y + TITLE_H
    band_h = FLOW_H - TITLE_H
    return band_top, band_h / n


def _draw_lane_band(slide, lanes):
    """Real horizontal swimlanes: one dark left label cell per dept and a
    divider line across the canvas at every internal lane boundary (S&W 양식의
    다부서 핸드오프 표현). Matches 정답지 SA-01/03/06/07 구조."""
    n = len(lanes)
    band_top, lane_h = _lane_geom(n)
    for i, name in enumerate(lanes):
        cell_text = "\n".join(list(str(name).replace(" ", "")))
        _add_box(slide, MSO_SHAPE.RECTANGLE, FLOW_X, band_top + i * lane_h, BAND_W,
                 lane_h, DARK, DARK, cell_text, 10, WHITE, bold=True)
        if i > 0:                                   # internal divider only
            y = band_top + i * lane_h
            conn = slide.shapes.add_connector(
                STRAIGHT, Inches(FLOW_X + BAND_W), Inches(y),
                Inches(FLOW_X + FLOW_W), Inches(y))
            conn.line.color.rgb = LANE_LINE
            conn.line.width = Pt(1.0)
            conn.shadow.inherit = False


def _frame(slide, meta):
    # flow outer box
    box = _add_box(slide, MSO_SHAPE.RECTANGLE, FLOW_X, FLOW_Y, FLOW_W, FLOW_H,
                   WHITE, DARK, None, 9, BLACK)
    box.line.width = Pt(1.5)
    # title band
    _add_box(slide, MSO_SHAPE.RECTANGLE, FLOW_X, FLOW_Y, FLOW_W, TITLE_H,
             DARK, DARK, "Flow Chart", 11, WHITE, bold=True)
    lanes = meta.get("lanes")
    if lanes:                                       # real horizontal swimlanes
        _draw_lane_band(slide, lanes)
    else:                                           # legacy single dept label band
        depts = meta.get("departments", [])
        band_text = "\n".join(list(" , ".join(depts).replace(" ", "")))
        _add_box(slide, MSO_SHAPE.RECTANGLE, FLOW_X, FLOW_Y + TITLE_H, BAND_W,
                 FLOW_H - TITLE_H, DARK, DARK, band_text, 11, WHITE, bold=True)


def _draw_groups(slide, groups):
    """정답지 관례: (1) 병렬 시나리오마다 밑줄 볼드 소제목(style:"title"),
    (2) 부차 수행주체를 감싸는 진회색 머리띠 컨테이너(style:"box", 예 "현 업").
    노드보다 먼저 그려 노드가 위에 얹히게 한다. x/y/w/h 는 캔버스 정규화 좌표."""
    for g in groups:
        x, y = g.get("x", 0.0), g.get("y", 0.0)
        w, h = g.get("w", 0.2), g.get("h", 0.2)
        left = CANVAS_X + x * CANVAS_W
        top = CANVAS_Y + y * CANVAS_H
        gw, gh = w * CANVAS_W, h * CANVAS_H
        label = g.get("label", "")
        if g.get("style") == "title":               # 밑줄 볼드 소제목(박스 없음)
            tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(gw), Inches(0.34))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = str(label)
            _set_font(r, size=12, bold=True, color=BLACK)
            r.font.underline = True
        else:                                       # 머리띠 컨테이너(현 업 등)
            box = _add_box(slide, MSO_SHAPE.RECTANGLE, left, top, gw, gh,
                           WHITE, NODE_LINE, None, 9, BLACK)
            box.line.width = Pt(1.0)
            _add_box(slide, MSO_SHAPE.RECTANGLE, left, top, gw, 0.30,
                     DARK, DARK, label, 11, WHITE, bold=True)


def _attach_doc(slide, rect, text, ipe=False):
    """Tuck a small 산출물/문서(document) shape under a step box — the 정답지
    idiom (기안품의서·견적의뢰서·거래명세표 등이 단계 박스 아래에 붙음). 박스
    바로 다음에 그려 박스 하단을 살짝 덮고 아래로 내려와 라벨이 보이게 한다.
    text 가 list/tuple 이면 문서 여러 장을 겹쳐 그린다(정답지 FA-05 양산일정표+
    시운전완료보고서 식 스택). ipe=True 면 첫 문서 좌상단에 파랑 IPE 배지."""
    left, top, w, h = rect
    texts = list(text) if isinstance(text, (list, tuple)) else [text]
    dw, dh = w * 0.92, 0.46
    dl = left + w * 0.24
    dt = top + h * 0.72
    # 스택 간격: 세로로 문서 높이의 ~65% 씩 내려야 앞장 라벨이 뒷장에 안 가린다
    # (정답지 HR-01 시험관찰표/임금책정표/채용기안서 3단 스택 — 각 장 제목이 다 보임)
    for i, t in enumerate(texts):
        _add_box(slide, MSO_SHAPE.FLOWCHART_DOCUMENT,
                 dl + i * 0.12, dt + i * 0.30, dw, dh,
                 NODE_FILL, NODE_LINE, t, 8, BLACK, wrap=True)
    if ipe:
        _add_box(slide, MSO_SHAPE.PARALLELOGRAM, dl - 0.06, dt - 0.12, 0.40, 0.24,
                 IPE_FILL, IPE_FILL, "IPE", 7, WHITE, bold=True, wrap=False)


def _decorate(slide, ntype, rect):
    """도형 자체(SHAPE_MAP)로 표현되지 않는 시각 요소를 덧그린다.
    systematic_decision=안쪽 이중 마름모 외곽선(시스템 자동판단),
    service_org=상단 머리띠(외부 서비스조직 컨테이너)."""
    left, top, w, h = rect
    if ntype == "systematic_decision":
        iw, ih = w * 0.16, h * 0.16
        d = slide.shapes.add_shape(MSO_SHAPE.DIAMOND,
                                   Inches(left + iw / 2), Inches(top + ih / 2),
                                   Inches(w - iw), Inches(h - ih))
        d.fill.background()
        d.line.color.rgb = NODE_LINE
        d.line.width = Pt(1.0)
        d.shadow.inherit = False
    elif ntype in ("service_org", "service_organization"):
        band_h = min(0.18, h * 0.26)
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top),
                                     Inches(w), Inches(band_h))
        bar.fill.solid()
        bar.fill.fore_color.rgb = SO_HEADER
        bar.line.color.rgb = NODE_LINE
        bar.line.width = Pt(1.0)
        bar.shadow.inherit = False


def _legend(slide, risks, controls):
    """Right-side W/C legend. Row heights adapt to item count so dense
    sub-processes (many controls) still fit on one slide."""
    nr, nc = len(risks), len(controls)
    if nr + nc == 0:
        return
    top = CANVAS_Y + 0.02
    bottom = FLOW_Y + FLOW_H - 0.08
    gap = 0.16 if (nr and nc) else 0.0
    avail = bottom - top - gap
    unit = avail / (1.4 * nr + 1.0 * nc)
    risk_row = max(0.40, min(0.72, 1.4 * unit))
    ctrl_row = max(0.30, min(0.66, 1.0 * unit))
    total = risk_row * nr + gap + ctrl_row * nc
    if total > avail + gap:                       # clamps overflowed -> rescale
        f = (avail + gap) / total
        risk_row *= f
        ctrl_row *= f
    rsz = max(0.22, min(0.46, risk_row - 0.10))
    csz = max(0.22, min(0.46, ctrl_row - 0.06))
    rfont = 8.5 if risk_row >= 0.60 else (7.5 if risk_row >= 0.46 else 6.5)
    cfont = 8.5 if ctrl_row >= 0.50 else (7.5 if ctrl_row >= 0.38 else 6.5)
    y = top
    for code, desc in risks.items():
        _add_box(slide, MSO_SHAPE.HEXAGON, LEG_X, y, rsz, rsz * 0.92,
                 RISK_FILL, RISK_FILL, _disp(code), min(9, rfont + 1), WHITE,
                 bold=True, wrap=False)
        tb = slide.shapes.add_textbox(Inches(LEG_X + rsz + 0.08), Inches(y - 0.03),
                                      Inches(LEG_W - rsz - 0.12), Inches(risk_row))
        _fill_left(tb, desc, rfont)
        y += risk_row
    y += gap
    for code, desc in controls.items():
        _add_box(slide, MSO_SHAPE.OVAL, LEG_X, y, csz, csz,
                 CTRL_FILL, CTRL_FILL, _disp(code), min(9, cfont + 1), BLACK,
                 bold=True, wrap=False)
        tb = slide.shapes.add_textbox(Inches(LEG_X + csz + 0.08), Inches(y - 0.02),
                                      Inches(LEG_W - csz - 0.12), Inches(ctrl_row))
        _fill_left(tb, desc, cfont)
        y += ctrl_row


def _fill_left(tb, text, size):
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = str(text)
    _set_font(r, size=size, color=BLACK)


def _tags(slide, node, rect):
    left, top, w, h = rect
    tag = 0.30
    gap = 0.03
    controls = node.get("controls", [])
    n = len(controls)
    if n:
        cluster = n * tag + (n - 1) * gap
        start = left + w - 0.02 - cluster
        for i, code in enumerate(controls):
            tx = start + i * (tag + gap)
            _add_box(slide, MSO_SHAPE.OVAL, tx, top - tag * 0.55, tag, tag,
                     CTRL_FILL, CTRL_FILL, _disp(code), 7, BLACK, bold=True, wrap=False)
    for i, code in enumerate(node.get("risks", [])):
        tx = left - 0.02 + i * (tag + gap)
        _add_box(slide, MSO_SHAPE.HEXAGON, tx, top - tag * 0.55, tag, tag * 0.92,
                 RISK_FILL, RISK_FILL, _disp(code), 7, WHITE, bold=True, wrap=False)
    # IPE 배지: 문서(doc)가 없는 노드에 ipe:true 면 좌하단에 파랑 IPE 배지를 얹는다.
    # (doc 가 있으면 _attach_doc 이 그 문서 위에 IPE 를 표시)
    if node.get("ipe") and not node.get("doc"):
        _add_box(slide, MSO_SHAPE.PARALLELOGRAM, left - 0.04, top + h - 0.14, 0.40, 0.24,
                 IPE_FILL, IPE_FILL, "IPE", 7, WHITE, bold=True, wrap=False)


def build_slide(prs, spec):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    _header_table(slide, spec)
    _frame(slide, spec)
    if spec.get("groups"):                          # 소제목/그룹박스(노드 뒤에 깔기)
        _draw_groups(slide, spec["groups"])

    lanes = spec.get("lanes")
    n_lanes = len(lanes) if lanes else 0
    band_top, lane_h = _lane_geom(n_lanes) if n_lanes else (0, 0)

    rects = {}
    for node in spec.get("nodes", []):
        ntype = node.get("type", "process")
        w, h = node.get("w"), node.get("h")
        if not w or not h:
            dw, dh = DEFAULT_SIZE.get(ntype, DEFAULT_SIZE["process"])
            w, h = w or dw, h or dh
        cx = CANVAS_X + node["x"] * CANVAS_W
        if n_lanes:                                 # place inside its swimlane
            try:
                li = max(0, min(n_lanes - 1, int(node.get("lane", 0))))
            except (TypeError, ValueError):
                li = 0                              # bad/no lane -> top lane
            ly = min(0.92, max(0.08, node["y"]))    # keep box inside its lane
            cy = band_top + (li + ly) * lane_h
        else:
            cy = CANVAS_Y + node["y"] * CANVAS_H
        left, top = cx - w / 2, cy - h / 2
        rect = (left, top, w, h)
        if ntype in IPE_TYPES:                      # IPE = 짙은 파랑 + 흰 글씨
            fill, line, tcol = IPE_FILL, IPE_FILL, WHITE
        elif ntype in NO_FILL_TYPES:                # 주석 텍스트 = 투명
            fill, line, tcol = None, None, BLACK
        else:
            fill, line, tcol = NODE_FILL, NODE_LINE, BLACK
        shp = _add_box(slide, SHAPE_MAP.get(ntype, MSO_SHAPE.RECTANGLE),
                       left, top, w, h, fill, line,
                       node.get("label", ""), 9.5 if ntype == "terminator" else 9,
                       tcol)
        _decorate(slide, ntype, rect)               # 이중마름모/머리띠 등 추가 장식
        if node.get("doc"):                         # 박스 위에 문서를 덮어 가시화
            _attach_doc(slide, rect, node["doc"], ipe=node.get("ipe"))
        rects[node["id"]] = rect
        _tags(slide, node, rect)

    elbow = spec.get("edge_routing") == "elbow"     # 직각 라우팅 옵트인(정답지 흐름)
    for edge in spec.get("edges", []):
        a = rects.get(edge["from"])
        b = rects.get(edge["to"])
        if not a or not b:
            continue
        s1 = edge.get("fromSide", "S")
        s2 = edge.get("toSide", "N")
        x1, y1 = _anchor(a, s1)
        x2, y2 = _anchor(b, s2)
        pts = _route((x1, y1), s1, (x2, y2), s2) if elbow else [(x1, y1), (x2, y2)]
        for i in range(len(pts) - 1):
            (ax, ay), (bx, by) = pts[i], pts[i + 1]
            _segment(slide, ax, ay, bx, by, arrow=(i == len(pts) - 2))
        if edge.get("label"):                       # 예/아니오/조건 화살표 라벨
            (sx, sy), (nx, ny) = pts[0], pts[1]      # 출발 가까이(분기 라벨 관례)
            dx, dy = nx - sx, ny - sy
            seglen = (dx * dx + dy * dy) ** 0.5 or 1.0
            off = min(0.45, seglen / 2)
            lx, ly = sx + dx / seglen * off, sy + dy / seglen * off
            _add_box(slide, MSO_SHAPE.RECTANGLE, lx - 0.22, ly - 0.13, 0.44, 0.26,
                     WHITE, None, edge["label"], 8, BLACK, wrap=False)

    _legend(slide, spec.get("risks", {}), spec.get("controls", {}))
    return slide


def main():
    if len(sys.argv) < 3:
        print("usage: python build_pptx.py <spec.json> <out.pptx>", file=sys.stderr)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    prs = Presentation()
    prs.slide_width = Inches(SW)
    prs.slide_height = Inches(SH)
    slides = spec["slides"] if "slides" in spec else [spec]
    for s in slides:
        build_slide(prs, s)
    prs.save(sys.argv[2])
    print(f"saved {sys.argv[2]} ({len(slides)} slide(s))")


if __name__ == "__main__":
    main()
