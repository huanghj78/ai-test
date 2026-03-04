import streamlit as st
from datetime import datetime
import time

st.set_page_config(page_title="AI Resistance Index", page_icon="🧠", layout="centered")

# ===================== 深空科技风CSS =====================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"] {
    background: linear-gradient(135deg, #060b18 0%, #0d1b2e 30%, #0a1628 60%, #111827 100%);
    color: #e2e8f0;
    font-family: 'Inter', sans-serif;
    min-height: 100vh;
}

/* 深空背景粒子效果 */
.stApp {
    background: linear-gradient(135deg, #060b18 0%, #0d1b2e 30%, #0a1628 60%, #111827 100%);
    background-attachment: fixed;
}

.block-container {
    padding-top: 32px;
    padding-bottom: 40px;
    max-width: 780px;
}

/* 顶部系统标题栏 */
.terminal-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 10px 20px;
    background: rgba(0,242,255,0.04);
    border: 1px solid rgba(0,242,255,0.12);
    border-radius: 10px;
    margin-bottom: 24px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    color: #4a9eff;
    letter-spacing: 1.5px;
}

.terminal-dot {
    display: inline-block;
    width: 8px; height: 8px;
    border-radius: 50%;
    margin-right: 6px;
}
.dot-green { background: #00ff88; box-shadow: 0 0 6px #00ff88; }
.dot-yellow { background: #ffcc00; box-shadow: 0 0 6px #ffcc00; }
.dot-red { background: #ff4466; box-shadow: 0 0 6px #ff4466; }

/* 主标题 */
.title {
    text-align: center;
    font-size: 28px;
    font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
    background: linear-gradient(90deg, #00f2ff 0%, #4a9eff 50%, #a855f7 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: 3px;
    margin-bottom: 6px;
}

.subtitle {
    text-align: center;
    font-size: 12px;
    color: #4a9eff;
    letter-spacing: 2px;
    margin-bottom: 28px;
    font-family: 'JetBrains Mono', monospace;
    opacity: 0.7;
}

/* 主面板 - 半透明悬浮 */
.panel {
    background: rgba(13, 27, 46, 0.75);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(0, 242, 255, 0.18);
    border-radius: 16px;
    padding: 32px 36px;
    box-shadow:
        0 0 40px rgba(0, 100, 255, 0.08),
        0 20px 60px rgba(0, 0, 0, 0.5),
        inset 0 1px 0 rgba(255,255,255,0.05);
    animation: panelIn 0.35s cubic-bezier(0.16, 1, 0.3, 1);
    position: relative;
    overflow: hidden;
}

.panel::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(0,242,255,0.4), transparent);
}

@keyframes panelIn {
    from { opacity: 0; transform: translateY(12px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* 进度区域 */
.progress-row {
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 24px;
}

.progress-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    color: #00f2ff;
    white-space: nowrap;
    min-width: 60px;
    letter-spacing: 1px;
}

.progress-bar-wrap {
    flex: 1;
    height: 4px;
    background: rgba(255,255,255,0.06);
    border-radius: 4px;
    overflow: hidden;
}

.progress-bar-fill {
    height: 100%;
    border-radius: 4px;
    background: linear-gradient(90deg, #00f2ff, #4a9eff, #a855f7);
    box-shadow: 0 0 8px rgba(0,242,255,0.5);
    transition: width 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

/* 问题标签 */
.q-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: #00f2ff;
    letter-spacing: 2px;
    margin-bottom: 10px;
    opacity: 0.6;
}

.q-text {
    font-size: 18px;
    font-weight: 600;
    color: #f0f6ff;
    margin-bottom: 24px;
    line-height: 1.5;
}

/* 选项按钮 */
.stRadio > div {
    gap: 10px;
}

.stRadio label {
    background: rgba(0, 242, 255, 0.04) !important;
    border: 1px solid rgba(0, 242, 255, 0.15) !important;
    padding: 14px 18px !important;
    border-radius: 10px !important;
    transition: all 0.2s ease !important;
    font-size: 14px !important;
    color: #c8d8f0 !important;
    cursor: pointer !important;
}

.stRadio label:hover {
    background: rgba(0, 242, 255, 0.1) !important;
    border-color: rgba(0, 242, 255, 0.4) !important;
    box-shadow: 0 0 12px rgba(0, 242, 255, 0.15) !important;
    color: #ffffff !important;
}

/* 按钮 */
.stButton > button {
    width: 100%;
    height: 46px;
    border-radius: 10px;
    background: linear-gradient(90deg, rgba(0,242,255,0.15), rgba(168,85,247,0.15));
    color: #a0c8ff;
    border: 1px solid rgba(0,242,255,0.25) !important;
    font-weight: 500;
    font-size: 13px;
    letter-spacing: 1px;
    transition: all 0.2s ease;
    font-family: 'JetBrains Mono', monospace;
}

.stButton > button:hover {
    background: linear-gradient(90deg, rgba(0,242,255,0.25), rgba(168,85,247,0.25));
    border-color: rgba(0,242,255,0.5) !important;
    box-shadow: 0 0 16px rgba(0,242,255,0.2);
    color: #ffffff;
}

/* 隐藏streamlit进度条，用自定义的 */
.stProgress { display: none; }

/* 用 container 模拟 panel 面板样式 */
[data-testid="stVerticalBlock"] > [data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(13, 27, 46, 0.75) !important;
    backdrop-filter: blur(20px) !important;
    -webkit-backdrop-filter: blur(20px) !important;
    border: 1px solid rgba(0, 242, 255, 0.18) !important;
    border-radius: 16px !important;
    padding: 32px 36px !important;
    box-shadow:
        0 0 40px rgba(0, 100, 255, 0.08),
        0 20px 60px rgba(0, 0, 0, 0.5),
        inset 0 1px 0 rgba(255,255,255,0.05) !important;
    animation: panelIn 0.35s cubic-bezier(0.16, 1, 0.3, 1) !important;
    position: relative !important;
    overflow: hidden !important;
}

/* ===== 结果页 ===== */
.result-terminal {
    background: rgba(6, 11, 24, 0.9);
    backdrop-filter: blur(24px);
    border: 1px solid rgba(0, 242, 255, 0.2);
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 0 60px rgba(0, 100, 255, 0.12), 0 30px 80px rgba(0,0,0,0.6);
    animation: panelIn 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

.terminal-titlebar {
    display: flex;
    align-items: center;
    padding: 12px 20px;
    background: rgba(0,242,255,0.05);
    border-bottom: 1px solid rgba(0,242,255,0.1);
    gap: 8px;
}

.terminal-title-text {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    color: #4a9eff;
    letter-spacing: 2px;
    margin-left: 8px;
}

.result-body {
    padding: 32px 36px;
}

/* 评分大字 */
.score-display {
    display: flex;
    align-items: baseline;
    gap: 8px;
    margin-bottom: 6px;
}

.score-number {
    font-family: 'JetBrains Mono', monospace;
    font-size: 64px;
    font-weight: 700;
    background: linear-gradient(90deg, #00f2ff, #4a9eff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1;
    animation: countUp 0.8s ease-out;
}

@keyframes countUp {
    from { opacity: 0; transform: translateY(20px) scale(0.8); }
    to   { opacity: 1; transform: translateY(0) scale(1); }
}

.score-max {
    font-family: 'JetBrains Mono', monospace;
    font-size: 20px;
    color: rgba(74,158,255,0.4);
}

.level-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 16px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 1px;
    margin-bottom: 28px;
    font-family: 'JetBrains Mono', monospace;
}

.level-danger  { background: rgba(255,68,102,0.12); border: 1px solid rgba(255,68,102,0.4); color: #ff6688; }
.level-warning { background: rgba(255,170,0,0.12);  border: 1px solid rgba(255,170,0,0.4);  color: #ffaa00; }
.level-safe    { background: rgba(0,255,136,0.1);   border: 1px solid rgba(0,255,136,0.35); color: #00ff88; }
.level-elite   { background: rgba(168,85,247,0.12); border: 1px solid rgba(168,85,247,0.4); color: #c084fc; }

/* 分区报告 */
.report-section {
    margin-bottom: 20px;
    padding: 20px 24px;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 12px;
    border-left: 3px solid rgba(0,242,255,0.5);
}

.report-section-title {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    letter-spacing: 2px;
    color: #00f2ff;
    margin-bottom: 12px;
    opacity: 0.7;
}

.report-section-content {
    font-size: 14px;
    color: #b0c4de;
    line-height: 1.7;
}

.report-item {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    margin-bottom: 8px;
    font-size: 13px;
    color: #c8d8f0;
}

.report-item-icon {
    color: #00f2ff;
    font-size: 12px;
    margin-top: 2px;
    flex-shrink: 0;
}

/* 指标条 */
.metric-row {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 10px;
}

.metric-label {
    font-size: 12px;
    color: #8899aa;
    width: 90px;
    flex-shrink: 0;
    font-family: 'JetBrains Mono', monospace;
}

.metric-bar-bg {
    flex: 1;
    height: 6px;
    background: rgba(255,255,255,0.06);
    border-radius: 4px;
    overflow: hidden;
}

.metric-bar-fill {
    height: 100%;
    border-radius: 4px;
    background: linear-gradient(90deg, #00f2ff, #4a9eff);
    box-shadow: 0 0 6px rgba(0,242,255,0.4);
}

.metric-val {
    font-family: 'JetBrains Mono', monospace;
    font-size: 12px;
    color: #4a9eff;
    width: 30px;
    text-align: right;
}

/* 下载按钮特殊样式 */
.stDownloadButton > button {
    background: linear-gradient(90deg, rgba(0,242,255,0.2), rgba(74,158,255,0.2)) !important;
    border: 1px solid rgba(0,242,255,0.4) !important;
    color: #00f2ff !important;
    font-family: 'JetBrains Mono', monospace !important;
    letter-spacing: 1px !important;
}

.stDownloadButton > button:hover {
    box-shadow: 0 0 20px rgba(0,242,255,0.3) !important;
}

/* 分割线 */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(0,242,255,0.2), transparent);
    margin: 24px 0;
}

</style>
""", unsafe_allow_html=True)

# ===================== 题库 =====================
questions = [
    ("你的日常工作主要是？",
     {"重复执行流程":1,"按规则处理事务":2,"分析并给出建议":3,"制定策略与创新":4}),
    ("遇到复杂问题时？",
     {"查模板照做":1,"搜索拼接答案":2,"结合经验调整":3,"重新定义问题":4}),
    ("你的成果更偏向？",
     {"标准报表":1,"信息整理":2,"决策建议":3,"创新成果":4}),
    ("工作是否需要创造力？",
     {"基本不需要":1,"偶尔需要":2,"经常需要":3,"创造力决定价值":4}),
    ("对人际关系依赖程度？",
     {"几乎没有":1,"偶尔沟通":2,"频繁协作":3,"高度依赖信任":4}),
    ("你的核心优势？",
     {"熟练度":1,"整理能力":2,"判断力":3,"洞察与创新":4}),
    ("工作标准化程度？",
     {"高度标准化":1,"大部分标准":2,"部分标准":3,"难以标准化":4}),
    ("是否承担结果责任？",
     {"不承担":1,"辅助承担":2,"共同承担":3,"直接负责":4}),
    ("是否依赖复杂情境理解？",
     {"不需要":1,"简单判断":2,"复杂分析":3,"情境决定成败":4}),
    ("如果AI接管80%工作？",
     {"我可能被替代":1,"还能补充工作":2,"转向高价值部分":3,"成为AI管理者":4}),
]

# ===================== 状态 =====================
if "step" not in st.session_state:
    st.session_state.step = 0
if "answers" not in st.session_state:
    st.session_state.answers = [None] * len(questions)
if "finished" not in st.session_state:
    st.session_state.finished = False

total_steps = len(questions)

# ===================== 顶部系统栏 =====================
st.markdown("""
<div class="terminal-header">
    <div>
        <span class="terminal-dot dot-green"></span>
        <span class="terminal-dot dot-yellow"></span>
        <span class="terminal-dot dot-red"></span>
    </div>
    <span>AI-RESISTANCE-ASSESSMENT-SYSTEM v2.4.1</span>
    <span style="opacity:0.4">● ONLINE</span>
</div>
""", unsafe_allow_html=True)

# ===================== 主标题 =====================
st.markdown('<div class="title">AI RESISTANCE INDEX</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">CAREER RESILIENCE · DEEP EVALUATION SYSTEM</div>', unsafe_allow_html=True)

# ===================== 测试逻辑 =====================
if not st.session_state.finished:

    q, options = questions[st.session_state.step]
    current = st.session_state.step + 1
    pct = int(st.session_state.step / total_steps * 100)

    # 自定义进度条（左侧数值）
    st.markdown(f"""
    <div class="progress-row">
        <span class="progress-num">{current:02d} / {total_steps:02d}</span>
        <div class="progress-bar-wrap">
            <div class="progress-bar-fill" style="width:{pct}%"></div>
        </div>
        <span class="progress-num" style="text-align:right;min-width:36px">{pct}%</span>
    </div>
    """, unsafe_allow_html=True)

    with st.container():
        st.markdown(f'<div class="q-label">QUESTION_{current:02d} / DIMENSION_{current}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="q-text">{q}</div>', unsafe_allow_html=True)

        choice = st.radio("选项", list(options.keys()), index=None, key=f"q_{st.session_state.step}", label_visibility="collapsed")

        if choice:
            st.session_state.answers[st.session_state.step] = choice
            time.sleep(0.08)
            if st.session_state.step < total_steps - 1:
                st.session_state.step += 1
            else:
                st.session_state.finished = True
            st.rerun()

    if st.session_state.step > 0:
        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        if st.button("← PREV"):
            st.session_state.step -= 1
            st.rerun()

else:
    # ===================== 计算结果 =====================
    scores_per_q = [questions[i][1][ans] for i, ans in enumerate(st.session_state.answers)]
    score = sum(scores_per_q)

    # 各维度得分（按题目分组）
    dim_work     = scores_per_q[0]   # 工作类型
    dim_problem  = scores_per_q[1]   # 问题解决
    dim_output   = scores_per_q[2]   # 成果类型
    dim_creative = scores_per_q[3]   # 创造力
    dim_social   = scores_per_q[4]   # 人际依赖
    dim_core     = scores_per_q[5]   # 核心优势
    dim_standard = scores_per_q[6]   # 标准化
    dim_resp     = scores_per_q[7]   # 责任承担
    dim_context  = scores_per_q[8]   # 情境理解
    dim_future   = scores_per_q[9]   # 未来适应

    # 等级判断
    if score <= 18:
        level_key = "danger"
        level_text = "HIGH RISK"
        level_emoji = "⚠"
        level_cn = "高风险区"
    elif score <= 26:
        level_key = "warning"
        level_text = "MODERATE RISK"
        level_emoji = "⚡"
        level_cn = "中等风险"
    elif score <= 34:
        level_key = "safe"
        level_text = "SAFE ZONE"
        level_emoji = "🛡"
        level_cn = "安全区间"
    else:
        level_key = "elite"
        level_text = "ELITE TIER"
        level_emoji = "🚀"
        level_cn = "顶级安全"

    # ===================== 动态建议生成 =====================
    def gen_risk_analysis(scores):
        items = []
        if scores[0] <= 2:
            items.append("工作以执行为主，流程高度可复制，AI替代风险较高")
        else:
            items.append("工作涉及策略与创新，具备较强的不可替代性")
        if scores[3] <= 2:
            items.append("创造力维度偏低，建议主动培养创意思维与跨界能力")
        else:
            items.append("创造力维度突出，是抵御AI替代的核心壁垒")
        if scores[4] <= 2:
            items.append("人际协作依赖度低，社交资本积累空间较大")
        else:
            items.append("高度依赖人际信任，情感智能是你的差异化优势")
        if scores[6] <= 2:
            items.append("工作标准化程度高，需警惕自动化浪潮的冲击")
        else:
            items.append("工作难以标准化，具备天然的AI防护屏障")
        return items

    def gen_strengths(scores):
        strengths = []
        if scores[2] >= 3:
            strengths.append("决策建议与创新成果产出能力")
        if scores[4] >= 3:
            strengths.append("复杂人际关系与信任网络构建")
        if scores[5] >= 3:
            strengths.append("深度判断力与洞察力")
        if scores[8] >= 3:
            strengths.append("复杂情境理解与应变能力")
        if scores[9] >= 3:
            strengths.append("AI协作与管理潜力")
        if not strengths:
            strengths.append("执行效率与流程熟练度")
        return strengths

    def gen_actions(scores, level):
        actions = []
        if level in ("danger", "warning"):
            if scores[3] <= 2:
                actions.append("立即启动创造力训练：参与设计思维、创意工作坊或跨领域项目")
            if scores[9] <= 2:
                actions.append("学习AI工具使用，从被替代者转型为AI协作者")
            if scores[7] <= 2:
                actions.append("主动承担更多决策责任，积累不可替代的判断经验")
            actions.append("构建个人专业品牌，强化领域内的稀缺性认知")
        else:
            if scores[9] >= 3:
                actions.append("深化AI管理能力，布局AI时代的领导力优势")
            if scores[4] >= 3:
                actions.append("持续扩展高质量人脉网络，构建信任资本护城河")
            actions.append("将现有优势系统化，形成可传授的方法论与知识体系")
            actions.append("探索AI+专业领域的融合创新，成为行业标杆")
        return actions

    risk_items   = gen_risk_analysis(scores_per_q)
    strengths    = gen_strengths(scores_per_q)
    actions      = gen_actions(scores_per_q, level_key)

    # 各维度百分比（用于指标条）
    metrics = [
        ("创造力",   dim_creative),
        ("人际资本", dim_social),
        ("判断力",   dim_core),
        ("情境理解", dim_context),
        ("未来适应", dim_future),
    ]

    # ===================== 渲染结果终端 =====================
    st.markdown('<div class="result-terminal">', unsafe_allow_html=True)

    # 终端标题栏
    st.markdown(f"""
    <div class="terminal-titlebar">
        <span class="terminal-dot dot-green"></span>
        <span class="terminal-dot dot-yellow"></span>
        <span class="terminal-dot dot-red"></span>
        <span class="terminal-title-text">AI-RESISTANCE-TERMINAL · ASSESSMENT COMPLETE</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="result-body">', unsafe_allow_html=True)

    # 评分 + 等级
    st.markdown(f"""
    <div class="score-display">
        <span class="score-number">{score}</span>
        <span class="score-max">/ 40</span>
    </div>
    <div class="level-badge level-{level_key}">{level_emoji} {level_text} · {level_cn}</div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # 区块1：风险分析
    risk_html = "".join([f'<div class="report-item"><span class="report-item-icon">▸</span><span>{item}</span></div>' for item in risk_items])
    st.markdown(f"""
    <div class="report-section">
        <div class="report-section-title">◈ RISK ANALYSIS · 风险分析</div>
        <div class="report-section-content">{risk_html}</div>
    </div>
    """, unsafe_allow_html=True)

    # 区块2：核心优势
    strength_html = "".join([f'<div class="report-item"><span class="report-item-icon" style="color:#00ff88">✦</span><span>{s}</span></div>' for s in strengths])
    st.markdown(f"""
    <div class="report-section" style="border-left-color:rgba(0,255,136,0.5)">
        <div class="report-section-title" style="color:#00ff88">◈ CORE STRENGTHS · 核心优势</div>
        <div class="report-section-content">{strength_html}</div>
    </div>
    """, unsafe_allow_html=True)

    # 区块3：能力雷达（指标条）
    metrics_rows = ""
    for label, val in metrics:
        pct_m = int(val / 4 * 100)
        metrics_rows += (
            '<div class="metric-row">'
            f'<span class="metric-label">{label}</span>'
            '<div class="metric-bar-bg">'
            f'<div class="metric-bar-fill" style="width:{pct_m}%"></div>'
            '</div>'
            f'<span class="metric-val">{pct_m}%</span>'
            '</div>'
        )
    metrics_section = (
        '<div class="report-section" style="border-left-color:rgba(168,85,247,0.5)">'
        '<div class="report-section-title" style="color:#c084fc">◈ CAPABILITY METRICS · 能力指标</div>'
        + metrics_rows +
        '</div>'
    )
    st.markdown(metrics_section, unsafe_allow_html=True)

    # 区块4：行动建议
    action_html = "".join([f'<div class="report-item"><span class="report-item-icon" style="color:#ffaa00">→</span><span>{a}</span></div>' for a in actions])
    st.markdown(f"""
    <div class="report-section" style="border-left-color:rgba(255,170,0,0.5)">
        <div class="report-section-title" style="color:#ffaa00">◈ ACTION PLAN · 行动建议</div>
        <div class="report-section-content">{action_html}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div></div>', unsafe_allow_html=True)  # result-body + result-terminal

    # ===================== 操作按钮 =====================
    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # 生成纯文本报告（结构化）
    report_lines = [
        "═══════════════════════════════════════",
        "  AI RESISTANCE INDEX · 职业抗AI能力报告",
        "═══════════════════════════════════════",
        f"  评估时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"  综合得分：{score} / 40",
        f"  风险等级：{level_emoji} {level_text} · {level_cn}",
        "",
        "───────────────────────────────────────",
        "  ◈ 风险分析",
        "───────────────────────────────────────",
    ] + [f"  ▸ {item}" for item in risk_items] + [
        "",
        "───────────────────────────────────────",
        "  ◈ 核心优势",
        "───────────────────────────────────────",
    ] + [f"  ✦ {s}" for s in strengths] + [
        "",
        "───────────────────────────────────────",
        "  ◈ 能力指标",
        "───────────────────────────────────────",
    ] + [f"  {label:<8} {'█' * int(val/4*10)}{'░' * (10-int(val/4*10))} {int(val/4*100)}%" for label, val in metrics] + [
        "",
        "───────────────────────────────────────",
        "  ◈ 行动建议",
        "───────────────────────────────────────",
    ] + [f"  → {a}" for a in actions] + [
        "",
        "═══════════════════════════════════════",
        "  Powered by AI Resistance Index System",
        "═══════════════════════════════════════",
    ]
    report = "\n".join(report_lines)

    col1, col2 = st.columns(2)
    with col1:
        st.download_button("⬇ 下载评估报告", report, "AI职业抗性报告.txt", use_container_width=True)
    with col2:
        if st.button("↺ 重新评估", use_container_width=True):
            st.session_state.step = 0
            st.session_state.answers = [None] * len(questions)
            st.session_state.finished = False
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)