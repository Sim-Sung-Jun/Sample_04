import streamlit as st
import plotly.graph_objects as go

st.set_page_config(
    page_title="행동이 전체를 바꾼다",
    page_icon="🎯",
    layout="wide",
)

st.markdown("""
<style>
    header[data-testid="stHeader"] { display: none !important; }
    .stAppToolbar { display: none !important; }
    #MainMenu { visibility: hidden !important; }
    footer { visibility: hidden !important; }
    .main > div { padding-top: 2rem !important; }
    .block-container { padding: 2rem 3rem 4rem !important; max-width: 1000px !important; }
    .stApp { background-color: #f8f9fa !important; }

    .hero { background:#f1f3f5; border:1px solid #e9ecef; border-radius:14px; padding:24px 28px; margin-bottom:28px; }
    .hero-badge { display:inline-block; font-size:11px; font-weight:600; padding:3px 12px; border-radius:20px; background:#dbe9ff; color:#1971c2; margin-bottom:10px; }
    .hero-title { font-size:38px; font-weight:900; color:#212529; line-height:1.15; margin-bottom:8px; }
    .hero-sub   { font-size:15px; color:#495057; line-height:1.7; }
    .hero-quote { font-size:13px; color:#868e96; font-style:italic; border-left:3px solid #f59f00; padding-left:12px; margin-top:12px; }

    .sec-divider { display:flex; align-items:center; gap:14px; margin:52px 0 20px; }
    .sec-num {
        font-size:14px; font-weight:800; letter-spacing:.08em; color:#495057;
        white-space:nowrap; padding:6px 12px; border:1px solid #ced4da;
        background:#ffffff; border-radius:999px; line-height:1;
    }
    .sec-line { flex:1; height:2px; background:linear-gradient(90deg,#adb5bd 0%,#dee2e6 100%); border-radius:999px; }
    .sec-title { font-size:22px; font-weight:800; color:#212529; margin-bottom:4px; }
    .sec-sub   { font-size:13px; color:#868e96; margin-bottom:16px; line-height:1.5; }

    .kpi-row  { display:grid; grid-template-columns:repeat(4,1fr); gap:10px; margin-bottom:14px; }
    .kpi-card { background:#fff; border:1px solid #e9ecef; border-radius:10px; padding:12px 16px; min-height:96px; box-shadow:0 1px 3px rgba(0,0,0,0.04); }
    .kpi-label{ font-size:12px; color:#495057; margin-bottom:4px; }
    .kpi-value{ font-size:26px; font-weight:800; line-height:1.2; color:#212529; }
    .kpi-sub  { font-size:11px; color:#adb5bd; margin-top:3px; }
    .green{color:#2f9e44!important;} .red{color:#e03131!important;}
    .blue{color:#1971c2!important;} .orange{color:#e67700!important;}

    .story-steps { display:flex; flex-direction:column; gap:5px; margin-bottom:16px; }
    .step { display:flex; gap:12px; align-items:flex-start; padding:12px 16px; background:#fff; border:1px solid #e9ecef; border-radius:10px; }
    .step-dot { width:24px; height:24px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:12px; font-weight:700; flex-shrink:0; margin-top:1px; }
    .step-title{ font-size:13px; font-weight:700; color:#212529; margin-bottom:3px; }
    .step-desc { font-size:12px; color:#495057; line-height:1.6; }
    .step-tag  { display:inline-block; font-size:10px; font-weight:600; padding:2px 9px; border-radius:20px; margin-top:5px; }

    .cycle-wrap { display:grid; grid-template-columns:repeat(4,1fr); gap:0; margin:14px 0 20px; }
    .cycle-box { background:#fff; border:1px solid #e9ecef; padding:14px 12px; text-align:center; position:relative; }
    .cycle-box:first-child { border-radius:10px 0 0 10px; }
    .cycle-box:last-child  { border-radius:0 10px 10px 0; }
    .cycle-arrow { position:absolute; right:-10px; top:50%; transform:translateY(-50%); font-size:14px; color:#adb5bd; z-index:1; }
    .cycle-num   { font-size:10px; font-weight:700; color:#adb5bd; margin-bottom:4px; }
    .cycle-title { font-size:13px; font-weight:700; color:#212529; margin-bottom:4px; }
    .cycle-desc  { font-size:11px; color:#868e96; line-height:1.5; }

    .screen-header { display:grid; grid-template-columns:150px 1fr 1fr 110px; gap:8px; padding:6px 14px; font-size:11px; font-weight:600; color:#adb5bd; margin-bottom:4px; }
    .screen-row    { display:grid; grid-template-columns:150px 1fr 1fr 110px; gap:8px; align-items:center; padding:10px 14px; background:#fff; border:1px solid #e9ecef; border-radius:10px; margin-bottom:4px; }
    .screen-row.ctr-win  { border-color:#bde0f5; background:#f0f8ff; }
    .screen-row.cvr-win  { border-color:#b3efd3; background:#f0fff6; }
    .screen-row.both-win { border-color:#ffa8a8; background:#fff5f5; }
    .prod-name { font-size:12px; font-weight:600; color:#212529; }
    .metric-cell { font-size:11px; font-weight:600; }
    .badge { font-size:10px; font-weight:700; padding:3px 10px; border-radius:20px; white-space:nowrap; text-align:center; display:inline-block; }
    .b-blue  { background:#dbe9ff; color:#1971c2; }
    .b-green { background:#d3f9d8; color:#2f9e44; }
    .b-red   { background:#ffe3e3; color:#c92a2a; }
    .b-gray  { background:#f1f3f5; color:#495057; }

    .muscle-grid { display:grid; grid-template-columns:repeat(4,1fr); gap:8px; margin:10px 0 20px; }
    .muscle-card { background:#fff; border:1px solid #e9ecef; border-radius:8px; padding:12px; text-align:center; }
    .muscle-period{ font-size:10px; color:#adb5bd; margin-bottom:4px; }
    .muscle-val   { font-size:14px; font-weight:800; }
    .muscle-sub   { font-size:10px; color:#adb5bd; margin-top:4px; line-height:1.5; }

    .flow-box    { background:#e7f5ff; border:2px solid #228be6; border-radius:10px; padding:12px 16px; font-size:13px; color:#1a1a2e; line-height:1.9; margin-bottom:12px; }
    .insight-box { background:#ebfbee; border-left:4px solid #2f9e44; border-radius:0 8px 8px 0; padding:12px 16px; font-size:13px; color:#1a1a2e; line-height:1.7; margin:10px 0; }
    .quote-box   { background:#fff9db; border-left:4px solid #f59f00; border-radius:0 8px 8px 0; padding:12px 16px; font-size:13px; color:#5c4a00; line-height:1.7; margin:10px 0; }
    .warn-box    { background:#fff5f5; border-left:4px solid #e03131; border-radius:0 8px 8px 0; padding:12px 16px; font-size:13px; color:#5c1a1a; line-height:1.7; margin:10px 0; }
    .divider { height:1px; background:#e9ecef; margin:8px 0 4px; }
</style>
""", unsafe_allow_html=True)

RED = "#e03131"; GREEN = "#2f9e44"; ORANGE = "#f59f00"; BLUE = "#228be6"; GRAY = "#adb5bd"
PL = dict(
    plot_bgcolor="#ffffff", paper_bgcolor="#f8f9fa",
    font=dict(color="#212529", size=11),
    margin=dict(l=10, r=10, t=35, b=30)
)

def flow_box(h):    st.markdown(f'<div class="flow-box">{h}</div>',    unsafe_allow_html=True)
def insight_box(h): st.markdown(f'<div class="insight-box">{h}</div>', unsafe_allow_html=True)
def quote_box(h):   st.markdown(f'<div class="quote-box">{h}</div>',   unsafe_allow_html=True)
def warn_box(h):    st.markdown(f'<div class="warn-box">{h}</div>',    unsafe_allow_html=True)

def kpi(label, value, sub="", tone=""):
    vc = {"ok":"green","bad":"red","blue":"blue","orange":"orange","red":"red"}.get(tone,"")
    st.markdown(
        f'<div class="kpi-card"><div class="kpi-label">{label}</div>'
        f'<div class="kpi-value {vc}">{value}</div>'
        f'<div class="kpi-sub">{sub}</div></div>',
        unsafe_allow_html=True
    )

def sec(num, title, sub):
    st.markdown(f'<div class="sec-divider"><span class="sec-num">{num}</span><div class="sec-line"></div></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">{sub}</div>', unsafe_allow_html=True)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# HERO
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.markdown("""
<div class="hero">
  <div class="hero-badge">셀러 성장 전략</div>
  <div class="hero-title">행동이 전체를 바꾼다</div>
  <div class="hero-sub">
    데이터 분석은 나침반이다. 하지만 나침반만 들고 서있으면 아무 데도 못 간다.<br>
    수단을 많이 갖고, 매일 실행하고, 기록하라. 1년이 쌓이면 경쟁자가 살 수 없는 인사이트가 생긴다.
  </div>
  <div class="hero-quote">
    "단가를 조정해서 최저가를 맞췄더니 순위가 올랐다 — 이게 시작이다.
    앉아서 데이터만 모은다고 아무것도 달라지지 않는다."
  </div>
</div>
""", unsafe_allow_html=True)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SECTION 01
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
sec("SECTION 01", "이기는 게임의 구조 — 수단이 많을수록 유리하다",
    "쿠팡 순위를 올리는 수단은 CTR(클릭)과 CVR(전환) 두 축으로 나뉜다. 둘 다 올려야 이긴다.")

cols1 = st.columns(4)
with cols1[0]: kpi("핵심 수단 총 수", "13가지", "CTR + CVR + 복합", "blue")
with cols1[1]: kpi("CTR 수단", "4가지", "클릭을 만드는 수단", "orange")
with cols1[2]: kpi("CVR 수단", "7가지", "구매를 만드는 수단", "ok")
with cols1[3]: kpi("복합 수단", "2가지", "CTR + CVR 동시 작용", "red")

st.markdown("")

st.markdown("""
<div class="story-steps">
  <div class="step">
    <div class="step-dot" style="background:#dbe9ff;color:#1971c2;">1</div>
    <div>
      <div class="step-title">CTR 수단 — 클릭을 만든다</div>
      <div class="step-desc">썸네일 변경 · 보조 썸네일 추가 · 가격 조정 · 별점 관리</div>
      <span class="step-tag" style="background:#dbe9ff;color:#1971c2;">검색결과 노출 단계</span>
    </div>
  </div>
  <div class="step">
    <div class="step-dot" style="background:#ebfbee;color:#2f9e44;">2</div>
    <div>
      <div class="step-title">CVR 수단 — 구매를 만든다</div>
      <div class="step-desc">무료반품 배너 · 오후 2시 출발 배너 · 상세페이지 개선 · 리뷰 작업 · 업체 단가 협상 · Q&A 관리</div>
      <span class="step-tag" style="background:#ebfbee;color:#2f9e44;">불안 제거 → 구매 전환 단계</span>
    </div>
  </div>
  <div class="step">
    <div class="step-dot" style="background:#fff9db;color:#e67700;">3</div>
    <div>
      <div class="step-title">복합 수단 — CTR + CVR 동시 작용</div>
      <div class="step-desc">썸네일에 무료반품 문구 삽입 → 클릭률 + 전환율 동시 상승. 최저가 달성 → 노출 + 구매 동시↑</div>
      <span class="step-tag" style="background:#fff9db;color:#e67700;">레버리지 극대화</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

flow_box(
    "<b>핵심 원리</b> — 순위 알고리즘은 <b>클릭수 × 전환율 × 매출액</b>의 복합 결과물이다.<br>"
    "수단이 많다고 무조건 좋은 게 아니라, <b>지금 뭐가 부족한지 알고 쓰는 것</b>이 핵심이다.<br>"
    "CTR이 낮으면 썸네일부터. CVR이 낮으면 배너·리뷰·상세페이지부터."
)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SECTION 02
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
sec("SECTION 02", "행동 → 데이터 → 인사이트 사이클",
    "매일 행동하고 기록하면 1년 뒤엔 세상에 나밖에 모르는 공식이 생긴다.")

st.markdown("""
<div class="cycle-wrap">
  <div class="cycle-box">
    <div class="cycle-arrow">→</div>
    <div class="cycle-num">STEP 01</div>
    <div class="cycle-title">행동 실행</div>
    <div class="cycle-desc">썸네일·단가<br>배너·리뷰<br>상세페이지</div>
  </div>
  <div class="cycle-box">
    <div class="cycle-arrow">→</div>
    <div class="cycle-num">STEP 02</div>
    <div class="cycle-title">데이터 기록</div>
    <div class="cycle-desc">언제 뭘 했나<br>순위 변화<br>CTR / CVR</div>
  </div>
  <div class="cycle-box">
    <div class="cycle-arrow">→</div>
    <div class="cycle-num">STEP 03</div>
    <div class="cycle-title">인사이트 분석</div>
    <div class="cycle-desc">패턴 발견<br>효과 검증<br>1년 누적</div>
  </div>
  <div class="cycle-box">
    <div class="cycle-num">STEP 04</div>
    <div class="cycle-title">나만의 공식</div>
    <div class="cycle-desc">상품 전용 전략<br>경쟁자 불가<br>↩ 다시 실행</div>
  </div>
</div>
""", unsafe_allow_html=True)

col_c2, col_i2 = st.columns([3.5, 1])

with col_c2:
    months = ["초보", "1개월", "3개월", "6개월", "1년"]
    decision_time = [180, 120, 60, 30, 10]
    insight_count = [4, 12, 28, 48, 60]

    fig_time = go.Figure()
    fig_time.add_trace(go.Bar(
        x=months, y=decision_time,
        marker_color=[RED, ORANGE, "#f59f00", GREEN, BLUE],
        text=[f"{v}분" for v in decision_time],
        textposition="outside",
        hovertemplate="%{x}<br>판단 시간: %{y}분<extra></extra>"
    ))
    fig_time.update_layout(
        **PL, height=280,
        title=dict(text="행동근육 성장 — 판단에 걸리는 시간 (분)", font=dict(size=12)),
        yaxis=dict(showgrid=True, gridcolor="#f1f3f5", title="분"),
        xaxis=dict(showgrid=False)
    )
    st.plotly_chart(fig_time, use_container_width=True)

    fig_ins = go.Figure()
    fig_ins.add_trace(go.Scatter(
        x=months, y=insight_count,
        mode="lines+markers",
        line=dict(color=BLUE, width=2.5),
        marker=dict(size=8, color=BLUE),
        fill="tozeroy", fillcolor="rgba(34,139,230,0.08)",
        text=[f"{v}건" for v in insight_count],
        textposition="top center",
        hovertemplate="%{x}<br>누적 인사이트: %{y}건<extra></extra>"
    ))
    fig_ins.update_layout(
        **PL, height=260,
        title=dict(text="누적 인사이트 수 — 기록할수록 내 자산이 된다", font=dict(size=12)),
        yaxis=dict(showgrid=True, gridcolor="#f1f3f5", title="인사이트 수 (건)"),
        xaxis=dict(showgrid=False)
    )
    st.plotly_chart(fig_ins, use_container_width=True)

with col_i2:
    st.markdown("")
    insight_box(
        "<b>데이터 분석의 진짜 역할</b><br><br>"
        "어떤 수단을<br>언제 쓸지 알려주는 것<br><br>"
        "CTR 낮음 →<br>썸네일 바꿀 타이밍<br><br>"
        "CVR 높은데 클릭 없음 →<br>가격·썸네일 문제<br><br>"
        "최저가 확인 →<br>단가 협상 나갈 타이밍"
    )
    st.markdown("")
    quote_box(
        "<b>행동근육</b><br><br>"
        "헬스장이랑 똑같다.<br>매일 반복하면<br>몸이 자동 반응.<br><br>"
        "225개 상품도<br>근육으로 관리."
    )


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SECTION 03
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
sec("SECTION 03", "수단별 효과 검증 — 행동과 결과",
    "행동한 것을 기록하면 어떤 수단이 내 상품에 효과적인지 보이기 시작한다.")

st.markdown("""
<div class="screen-header">
  <span>행동 수단</span><span>CTR 효과</span><span>CVR 효과</span><span>사용 타이밍</span>
</div>
<div class="screen-row ctr-win">
  <span class="prod-name">썸네일 변경</span>
  <span class="metric-cell blue">높음</span>
  <span class="metric-cell" style="color:#adb5bd;">보통</span>
  <span class="badge b-blue">CTR 낮을 때</span>
</div>
<div class="screen-row cvr-win">
  <span class="prod-name">무료반품 배너</span>
  <span class="metric-cell" style="color:#adb5bd;">낮음</span>
  <span class="metric-cell green">높음</span>
  <span class="badge b-green">CVR 개선 수단</span>
</div>
<div class="screen-row cvr-win">
  <span class="prod-name">오후 2시 출발 배너</span>
  <span class="metric-cell" style="color:#adb5bd;">낮음</span>
  <span class="metric-cell green">높음</span>
  <span class="badge b-green">불안 제거 효과</span>
</div>
<div class="screen-row both-win">
  <span class="prod-name">업체 단가 협상</span>
  <span class="metric-cell blue">높음</span>
  <span class="metric-cell green">높음</span>
  <span class="badge b-red">복합 효과 최강</span>
</div>
<div class="screen-row cvr-win">
  <span class="prod-name">리뷰 작업</span>
  <span class="metric-cell" style="color:#adb5bd;">낮음</span>
  <span class="metric-cell green">높음</span>
  <span class="badge b-green">CVR 장기 효과</span>
</div>
<div class="screen-row cvr-win">
  <span class="prod-name">상세페이지 개선</span>
  <span class="metric-cell" style="color:#adb5bd;">낮음</span>
  <span class="metric-cell green">높음</span>
  <span class="badge b-green">CVR 기반 강화</span>
</div>
<div class="screen-row">
  <span class="prod-name">보조 썸네일 추가</span>
  <span class="metric-cell blue">보통</span>
  <span class="metric-cell green">보통</span>
  <span class="badge b-gray">CTR + 신뢰 신호</span>
</div>
""", unsafe_allow_html=True)

st.markdown("")
flow_box(
    "CTR과 CVR 수단의 경계는 생각보다 흐릿하다. "
    "예를 들어 썸네일에 <b>'무료반품' 문구를 직접 넣으면</b> "
    "CTR과 CVR 수단이 동시에 작동한다 — <b>이게 레버리지 포인트다</b>.<br>"
    "내 상품이 어떤 수단에 가장 반응하는지 아는 것이 나만의 공식의 핵심이다."
)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SECTION 04
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
sec("SECTION 04", "행동근육 — 성장 단계",
    "운동이랑 똑같다. 처음엔 10kg도 힘들지만 1년이면 50kg이 가볍다.")

st.markdown("""
<div class="muscle-grid">
  <div class="muscle-card">
    <div class="muscle-period">초보 (0개월)</div>
    <div class="muscle-val" style="color:#e03131;">고민 3시간</div>
    <div class="muscle-sub">뭘 해야할지 모름<br>수단 하나씩 처리</div>
  </div>
  <div class="muscle-card">
    <div class="muscle-period">1개월</div>
    <div class="muscle-val" style="color:#e67700;">척척 실행</div>
    <div class="muscle-sub">썸네일+배너+단가<br>한번에 처리 가능</div>
  </div>
  <div class="muscle-card">
    <div class="muscle-period">3개월</div>
    <div class="muscle-val" style="color:#f59f00;">직감 판단</div>
    <div class="muscle-sub">데이터 보자마자<br>뭘 해야할지 보임</div>
  </div>
  <div class="muscle-card">
    <div class="muscle-period">1년</div>
    <div class="muscle-val" style="color:#1971c2;">완전 자동화</div>
    <div class="muscle-sub">몸이 먼저 반응<br>225개 상품 관리</div>
  </div>
</div>
""", unsafe_allow_html=True)

col_c4, col_i4 = st.columns([3.5, 1])

with col_c4:
    fig_formula = go.Figure()
    fig_formula.add_trace(go.Table(
        header=dict(
            values=["<b>#</b>", "<b>행동 내용</b>", "<b>결과</b>"],
            fill_color="#f1f3f5",
            font=dict(color="#495057", size=11),
            align="left",
            height=32,
        ),
        cells=dict(
            values=[
                ["1", "2", "3", "4"],
                [
                    "업체 협상 → 최저가 달성",
                    "썸네일에 무료반품 문구 삽입",
                    "리뷰 50개 돌파",
                    "광고비 잠식률 감소 → 자연매출 개선",
                ],
                [
                    "3주 만에 순위 12계단 상승",
                    "7일 내 CTR 1.8% → 3.4% (2배)",
                    "CVR 2.1% → 3.5% 안정화",
                    "자연매출비중 50% 돌파 → 흑자전환",
                ],
            ],
            fill_color=["#f8f9fa", "#ffffff", "#f8f9fa"],
            font=dict(color=["#1971c2", "#212529", "#2f9e44"], size=11),
            align="left",
            height=36,
        )
    ))
    fig_formula.update_layout(
        **PL, height=260,
        title=dict(text="1년치 기록이 만드는 나만의 공식 — 내 상품만의 비밀", font=dict(size=12)),
    )
    st.plotly_chart(fig_formula, use_container_width=True)

with col_i4:
    st.markdown("")
    insight_box(
        "<b>1년치 쌓이면</b><br><br>"
        "이런 공식이 생긴다:<br><br>"
        '"3월엔 단가가 핵심"<br>'
        '"4월엔 썸네일 효과 큼"<br>'
        '"리뷰 50개가 변곡점"<br><br>'
        "세상에 나밖에<br>모르는 인사이트.<br><br>"
        "<b>경쟁자는 살 수도 없다.</b>"
    )


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SECTION 05
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
sec("SECTION 05", "결론 — 행동(꼬리)이 전체(순위·매출)를 흔든다",
    "데이터 분석 + 행동 실행 + 기록 누적. 셋이 갖춰져야 이기는 게임이 완성된다.")

cols5 = st.columns(4)
with cols5[0]: kpi("데이터 분석", "나침반", "방향을 알려준다", "blue")
with cols5[1]: kpi("행동 실행", "엔진", "실제로 순위를 바꾼다", "orange")
with cols5[2]: kpi("기록 누적", "자산", "경쟁자가 살 수 없는 것", "ok")
with cols5[3]: kpi("행동근육", "해자", "1년 후 따라올 수 없다", "red")

st.markdown("")

warn_box(
    "<b>이것만은 기억하자</b><br><br>"
    "데이터만 모으는 사람 vs 행동하면서 데이터를 쌓는 사람 — 1년 후 격차는 따라잡을 수 없다.<br>"
    "수단이 많을수록, 매일 실행할수록, 꼼꼼히 기록할수록 이기는 게임이다."
)

quote_box(
    "<b>최종 결론</b><br><br>"
    "앉아서 데이터만 모은다고 아무것도 달라지지 않는다.<br>"
    "매일의 행동이 데이터가 되고, 데이터가 인사이트가 되고, 인사이트가 나만의 공식이 된다.<br><br>"
    "<b>행동(꼬리)이 전체(순위·매출)를 흔든다.</b>"
)
