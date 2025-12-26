import streamlit as st
import pandas as pd

# 1. 页面配置：设置暗黑主题+紧凑布局
st.set_page_config(
    page_title="学生数字档案",
    page_icon="🔮",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. 自定义CSS：核心调整表格样式+保留科幻风格
st.markdown("""
    <style>
    /* 全局容器：限制最大宽度 */
    .main .block-container {
        max-width: 600px !important;
        padding: 2rem 1.5rem !important;
        margin: 0 auto !important;
    }
    /* 全局暗黑背景 */
    .stApp {
        background-color: #0a0e17;
        color: #e0e0e0;
    }
    /* 标题样式 */
    .title {
        color: #ffffff;
        text-shadow: 0 0 8px #61dafb;
        font-size: 2.5rem;
        text-align: center;
        margin-bottom: 2rem;
    }
    /* 卡片样式（科幻边框） */
    .card {
        background-color: #121826;
        border: 1px solid #2d3748;
        border-left: 3px solid #61dafb;
        padding: 1.5rem;
        border-radius: 8px;
        margin-bottom: 1.5rem;
        box-shadow: 0 0 10px rgba(97, 218, 251, 0.2);
    }
    /* Metric数值颜色 */
    .stMetric .value {
        color: #61dafb !important;
    }
    /* 表格样式：白字黑底（核心修改） */
    /* 表格整体背景 */
    .stDataFrame {
        background-color: #000000 !important;  /* 纯黑背景 */
        border: 1px solid #61dafb;  /* 科幻蓝边框 */
    }
    /* 表格表头文字 */
    .stDataFrame thead th {
        color: #ffffff !important;  /* 白色文字 */
        background-color: #121826 !important;  /* 表头稍浅黑底 */
    }
    /* 表格内容文字 */
    .stDataFrame tbody td {
        color: #ffffff !important;  /* 白色文字 */
        background-color: #000000 !important;  /* 内容纯黑底 */
    }
    /* 可编辑文本框样式（适配科幻风格） */
    .stTextArea textarea {
        background-color: #0f172a !important;
        color: #ffffff !important;
        border: 1px solid #61dafb !important;
        font-family: Consolas, monospace;  /* 代码字体 */
    }
    </style>
""", unsafe_allow_html=True)


# 3. 页面内容：学生档案
st.markdown('<div class="title">学生 小陆 数字档案</div>', unsafe_allow_html=True)

# 基础信息（header + text）
st.header("🔍 基础信息")
with st.container():
    st.markdown("""
    - 学生ID: N02-2023-001
    - 注册时间: 2023-09-01 | 精神状态: **正常**
    - 当前位置: 技能安全屋
    """)


# 技能矩阵（metric组件）
st.header("📊 技能矩阵")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Python", value="95%", delta="+3%")
with col2:
    st.metric(label="Java", value="87%", delta="-2%")
with col3:
    st.metric(label="Streamlit课程进度", value="68%", delta="+5%")


# 任务日志（table表格：已改为白字黑底）
st.header("📋 任务日志")
task_data = pd.DataFrame({
    "日期": ["2023-10-01", "2023-10-05", "2023-10-12"],
    "任务": ["学生数字档案", "课程管理系统", "数据可视化"],
    "状态": ["✅ 进行中", "✅ 已完成", "❌ 未完成"],
    "难度": ["★★☆☆☆", "★★★☆☆", "★★★★☆"]
})
st.dataframe(task_data, use_container_width=True)


# 最新代码成果：改为可编辑的文本框（核心修改）
st.header("💻 最新代码成果")
# 初始代码内容
initial_code = '''
def detect_villain(threat_level):
    if threat_level > 8:
        return "⚠️ HIGH DANGER"
    else:
        return "✅ SAFE"

streamlit.code()
'''
# 创建可编辑的文本框（textarea）
edited_code = st.text_area(
    label="代码编辑区",  # 文本框标签
    value=initial_code,  # 初始内容
    height=200,  # 文本框高度
    key="code_editor",
    placeholder="请输入/编辑你的代码..."
)
# 可选：显示编辑后的代码（实时预览）
st.markdown("### 实时预览")
st.code(edited_code, language="python")


# 系统消息（markdown）
st.markdown("""
---
> 📡 SYSTEM MESSAGE: 下一个任务目标已解锁。
> 🕒 CONTROL: 2023-01-03 12:45:48
> 系统状态: 在线 | 连接状态: 已加密
""")