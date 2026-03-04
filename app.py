import streamlit as st
from datetime import datetime
import time

st.set_page_config(
    page_title="抗AI指数",
    page_icon="🍎",
    layout="centered"
)

# ================== 主题模式切换 ==================
mode = st.toggle("🌙 深色模式")

if mode:
    bg_color = "#000000"
    card_color = "rgba(28,28,30,0.9)"
    text_color = "#FFFFFF"
    sub_color = "#A1A1A6"
    button_color = "#FFFFFF"
    button_text = "#000000"
else:
    bg_color = "#f5f5f7"
    card_color = "rgba(255,255,255,0.9)"
    text_color = "#000000"
    sub_color = "#6e6e73"
    button_color = "#000000"
    button_text = "#FFFFFF"

# ================== CSS ==================
st.markdown(f"""
<style>

html, body, [class*="css"] {{
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", sans-serif;
    background-color: {bg_color};
    color: {text_color};
}}

.block-container {{
    padding-top: 40px;
}}

.card {{
    background: {card_color};
    backdrop-filter: blur(25px);
    border-radius: 28px;
    padding: 35px;
    box-shadow: 0 20px 40px rgba(0,0,0,0.15);
    margin-bottom: 20px;
    animation: fadeIn 0.4s ease-in-out;
}}

@keyframes fadeIn {{
    from {{opacity: 0; transform: translateY(10px);}}
    to {{opacity: 1; transform: translateY(0);}}
}}

.title {{
    text-align:center;
    font-size:28px;
    font-weight:600;
    margin-bottom:5px;
}}

.subtitle {{
    text-align:center;
    font-size:14px;
    color:{sub_color};
    margin-bottom:30px;
}}

.stButton>button {{
    border-radius:20px;
    height:48px;
    font-size:15px;
    border:none;
}}

.next-btn button {{
    width:100%;
    background:{button_color};
    color:{button_text};
}}

.back-btn button {{
    width:100%;
    background:transparent;
    color:{sub_color};
}}

</style>
""", unsafe_allow_html=True)

# ================== 题库 ==================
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

# ================== 状态初始化 ==================
if "step" not in st.session_state:
    st.session_state.step = 0
if "answers" not in st.session_state:
    st.session_state.answers = [None] * len(questions)
if "finished" not in st.session_state:
    st.session_state.finished = False

total_steps = len(questions)

# ================== 标题 ==================
st.markdown('<div class="title">你的工作抗AI指数</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI时代 · 职业安全评估</div>', unsafe_allow_html=True)

# 进度条
st.progress(st.session_state.step / total_steps)

# ================== 测试流程 ==================
if not st.session_state.finished:

    q, options = questions[st.session_state.step]

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f"### {q}")

    choice = st.radio(
        "",
        list(options.keys()),
        index=list(options.keys()).index(st.session_state.answers[st.session_state.step])
        if st.session_state.answers[st.session_state.step] else None,
        key=f"q_{st.session_state.step}"
    )

    if choice:
        st.session_state.answers[st.session_state.step] = choice
        time.sleep(0.15)
        if st.session_state.step < total_steps - 1:
            st.session_state.step += 1
        else:
            st.session_state.finished = True
        st.rerun()

    col1, col2 = st.columns(2)

    with col1:
        if st.session_state.step > 0:
            if st.button("← 上一题", key="back"):
                st.session_state.step -= 1
                st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ================== 结果页 ==================
else:

    score = sum(
        questions[i][1][ans]
        for i, ans in enumerate(st.session_state.answers)
    )

    if score <= 18:
        level = "高风险"
        advice = "建议升级判断力与沟通能力，减少流程型工作占比。"
    elif score <= 26:
        level = "中等风险"
        advice = "建议强化决策能力，主动掌握AI工具。"
    elif score <= 34:
        level = "安全区"
        advice = "建议打造个人影响力，成为AI管理者。"
    else:
        level = "顶级安全"
        advice = "建议布局战略能力，扩大杠杆效应。"

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f"## 你的抗AI等级：{level}")
    st.markdown(f"### 综合得分：{score}")
    st.markdown('</div>', unsafe_allow_html=True)

    report = f"""
《AI时代职业升级报告》

生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}

抗AI等级：{level}
综合得分：{score}

核心建议：
{advice}

升级方向：
1. 强化不可替代能力
2. 主动掌握AI工具
3. 提升跨领域整合能力
4. 构建个人品牌
"""

    st.download_button(
        "下载完整职业升级报告",
        report,
        file_name="AI职业升级报告.txt"
    )

    if st.button("重新测试"):
        st.session_state.step = 0
        st.session_state.answers = [None] * len(questions)
        st.session_state.finished = False
        st.rerun()