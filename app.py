import streamlit as st

st.set_page_config(
    page_title="工作抗AI指数",
    page_icon="🍎",
    layout="centered"
)

# ================= 苹果风 CSS =================
st.markdown("""
<style>

html, body, [class*="css"]  {
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", sans-serif;
    background-color: #f5f5f7;
}

.block-container {
    padding-top: 30px;
    padding-bottom: 30px;
}

.title {
    text-align: center;
    font-size: 26px;
    font-weight: 600;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    font-size: 14px;
    color: #8e8e93;
    margin-bottom: 30px;
}

.card {
    background: rgba(255,255,255,0.8);
    backdrop-filter: blur(20px);
    border-radius: 24px;
    padding: 30px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.05);
    margin-bottom: 20px;
}

.stRadio > div {
    gap: 12px;
}

.stRadio label {
    background-color: #f2f2f7;
    padding: 14px 16px;
    border-radius: 14px;
    display: block;
    transition: all 0.2s ease;
}

.stRadio label:hover {
    background-color: #e5e5ea;
}

.stButton>button {
    width: 100%;
    border-radius: 20px;
    height: 50px;
    background-color: black;
    color: white;
    font-weight: 500;
    font-size: 16px;
    border: none;
}

.stButton>button:hover {
    background-color: #333;
}

.result-card {
    text-align: center;
    padding: 40px 20px;
}

.score {
    font-size: 56px;
    font-weight: 700;
    margin-bottom: 10px;
}

.level {
    font-size: 20px;
    font-weight: 500;
    margin-bottom: 10px;
}

.desc {
    font-size: 15px;
    color: #6e6e73;
}

</style>
""", unsafe_allow_html=True)

# ================= 数据 =================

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

# ================= 状态管理 =================

if "step" not in st.session_state:
    st.session_state.step = 0
if "score" not in st.session_state:
    st.session_state.score = 0

total_steps = len(questions)

# ================= 标题 =================
st.markdown('<div class="title">你的工作抗AI指数</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI时代 · 职业安全评估</div>', unsafe_allow_html=True)

# 进度条
st.progress(st.session_state.step / total_steps)

# ================= 测试流程 =================
if st.session_state.step < total_steps:

    q, options = questions[st.session_state.step]

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f"### {q}")

    choice = st.radio(
        "",
        list(options.keys()),
        index=None,
        key=f"q_{st.session_state.step}"
    )

    if choice:
        if st.button("下一步"):
            st.session_state.score += options[choice]
            st.session_state.step += 1
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ================= 结果页 =================
else:

    score = st.session_state.score

    if score <= 18:
        percent = "20%"
        level = "高风险"
        desc = "你的工作高度标准化，未来被替代风险较高。"
    elif score <= 26:
        percent = "40%"
        level = "中等风险"
        desc = "部分工作可被AI替代，升级能力结构是关键。"
    elif score <= 34:
        percent = "70%"
        level = "安全区"
        desc = "你具备较强判断能力，未来更可能利用AI。"
    else:
        percent = "90%+"
        level = "顶级安全"
        desc = "你处于核心价值创造层，AI只能放大你。"

    st.markdown('<div class="card result-card">', unsafe_allow_html=True)
    st.markdown(f'<div class="score">{percent}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="level">{level}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="desc">{desc}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("重新测试"):
        st.session_state.step = 0
        st.session_state.score = 0
        st.rerun()