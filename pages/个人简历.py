import streamlit as st
from datetime import datetime
import base64
from io import BytesIO

# 页面配置
st.set_page_config(
    page_title="个人简历生成器",
    page_icon="📄",
    layout="wide"
)

# 自定义CSS样式
st.markdown("""
    <style>
    .main {
        background-color: #0F172A;
        color: #E2E8F0;
    }
    .stTextInput>div>div>input,
    .stTextArea textarea,
    .stSelectbox select,
    .stDateInput input {
        background-color: #1E293B;
        color: #E2E8F0;
        border: 1px solid #334155;
        border-radius: 4px;
    }
    .stRadio label {
        color: #E2E8F0;
    }
    .section-title {
        color: #3B82F6;
        font-size: 1.2rem;
        font-weight: bold;
        margin: 1rem 0 0.5rem 0;
        padding-bottom: 0.3rem;
        border-bottom: 2px solid #334155;
    }
    .preview-container {
        background-color: #1E293B;
        padding: 2rem;
        border-radius: 8px;
        height: 100%;
    }
    .preview-header {
        text-align: center;  /* 头部内容居中对齐 */
        margin-bottom: 2rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid #334155;
    }
    .preview-avatar {
        width: 150px;
        height: 150px;
        border-radius: 8px;
        object-fit: cover;
        border: 2px solid #3B82F6;
        margin: 0 auto 1rem;  /* 居中显示并添加底部间距 */
        display: block;
    }
    .preview-name {
        color: #E2E8F0;
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
    }
    .preview-contact {
        color: #94A3B8;
        font-size: 0.9rem;
        line-height: 1.5;
    }
    .preview-section {
        margin-bottom: 1.5rem;
    }
    .preview-section-title {
        color: #3B82F6;
        font-size: 1.1rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
        padding-bottom: 0.2rem;
    }
    .skill-tag {
        display: inline-block;
        background-color: #334155;
        color: #E2E8F0;
        padding: 0.3rem 0.6rem;
        border-radius: 15px;
        margin: 0.2rem;
        font-size: 0.8rem;
    }
    .header-divider {
        height: 1px;
        background-color: #334155;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# 初始化会话状态（存储表单数据）
if 'resume_data' not in st.session_state:
    st.session_state.resume_data = {
        'name': '黄彩鸿',
        'position': '软件测试',
        'phone': '11111111111',
        'email': '21111111@qq.com',
        'birthdate': datetime(2005, 6, 7),
        'gender': '男',
        'education': '本科',
        'language': ['中文', '英语'],
        'work_experience': 0,
        'expected_salary': (3000, 5000),
        'introduction': '本人积极阳光，专业知识扎实，责任心强。在学校期间认真学习专业课程，成绩优良。曾担任学生会学习部干事，组织过多次学术交流活动。熟练掌握Java、Python等编程语言，具备良好的团队协作能力和沟通能力。',
        'skills': ['Java', 'MySQL', 'Python', '软件测试'],
        'avatar': None,
        'avatar_base64': None  # 存储头像的base64编码，用于预览
    }

# 辅助函数：将上传的图片转换为base64编码
def image_to_base64(img_file):
    if img_file:
        return base64.b64encode(img_file.getvalue()).decode()
    return None

# 页面标题
st.title("📄 个人简历生成器")

# 左右分栏布局
col1, col2 = st.columns([1, 1.2])

with col1:
    # 个人信息表单区
    st.markdown('<div class="section-title">个人信息表单</div>', unsafe_allow_html=True)

    # 基本信息
    name = st.text_input("姓名", value=st.session_state.resume_data['name'], key='name')
    if name != st.session_state.resume_data['name']:
        st.session_state.resume_data['name'] = name

    position = st.text_input("职位", value=st.session_state.resume_data['position'], key='position')
    if position != st.session_state.resume_data['position']:
        st.session_state.resume_data['position'] = position

    phone = st.text_input("电话", value=st.session_state.resume_data['phone'], key='phone')
    if phone != st.session_state.resume_data['phone']:
        st.session_state.resume_data['phone'] = phone

    email = st.text_input("邮箱", value=st.session_state.resume_data['email'], key='email')
    if email != st.session_state.resume_data['email']:
        st.session_state.resume_data['email'] = email

    birthdate = st.date_input("出生日期", value=st.session_state.resume_data['birthdate'], key='birthdate')
    if birthdate != st.session_state.resume_data['birthdate']:
        st.session_state.resume_data['birthdate'] = birthdate

    # 性别选择
    gender = st.radio("性别", ['男', '女', '其他'], 
                     index=['男', '女', '其他'].index(st.session_state.resume_data['gender']),
                     key='gender')
    if gender != st.session_state.resume_data['gender']:
        st.session_state.resume_data['gender'] = gender

    # 教育背景
    education = st.selectbox("学历", ['本科', '专科', '硕士', '博士'], 
                            index=['本科', '专科', '硕士', '博士'].index(st.session_state.resume_data['education']),
                            key='education')
    if education != st.session_state.resume_data['education']:
        st.session_state.resume_data['education'] = education

    # 语言能力
    language = st.multiselect("语言能力", ['中文', '英语', '日语', '韩语'], 
                             default=st.session_state.resume_data['language'],
                             key='language')
    if language != st.session_state.resume_data['language']:
        st.session_state.resume_data['language'] = language

    # 专业技能
    st.markdown('<div class="section-title">专业技能</div>', unsafe_allow_html=True)
    skills = st.multiselect("技能标签", ['Java', 'MySQL', 'Python', '软件测试', 'Linux', 'HTML', 'CSS', 'JavaScript'], 
                           default=st.session_state.resume_data['skills'],
                           key='skills')
    if skills != st.session_state.resume_data['skills']:
        st.session_state.resume_data['skills'] = skills

    # 工作经验
    st.markdown('<div class="section-title">工作经验</div>', unsafe_allow_html=True)
    work_exp = st.slider("工作经验（年）", 0, 10, value=st.session_state.resume_data['work_experience'], key='work_exp')
    if work_exp != st.session_state.resume_data['work_experience']:
        st.session_state.resume_data['work_experience'] = work_exp

    # 期望薪资
    salary = st.slider("期望薪资（元/月）", 2000, 20000, value=st.session_state.resume_data['expected_salary'], key='salary')
    if salary != st.session_state.resume_data['expected_salary']:
        st.session_state.resume_data['expected_salary'] = salary

    # 个人简介
    st.markdown('<div class="section-title">个人简介</div>', unsafe_allow_html=True)
    intro = st.text_area("简介内容", value=st.session_state.resume_data['introduction'], height=150, key='intro')
    if intro != st.session_state.resume_data['introduction']:
        st.session_state.resume_data['introduction'] = intro

    # 头像上传
    st.markdown('<div class="section-title">头像上传</div>', unsafe_allow_html=True)
    avatar = st.file_uploader("上传头像（JPG/PNG）", type=['jpg', 'png'], key='avatar')
    if avatar is not None:
        # 转换为base64并更新状态
        st.session_state.resume_data['avatar'] = avatar
        st.session_state.resume_data['avatar_base64'] = image_to_base64(avatar)
        # 显示上传预览
        st.image(avatar, width=150, caption="当前头像预览")

with col2:
    # 简历预览区
    st.markdown('<div class="section-title">简历实时预览</div>', unsafe_allow_html=True)
    st.markdown('<div class="preview-container">', unsafe_allow_html=True)

    # 预览头部（先显示头像，再显示姓名和基本信息）
    st.markdown('<div class="preview-header">', unsafe_allow_html=True)
    
    # 头像显示（在姓名和基本信息上方）
    if st.session_state.resume_data['avatar_base64']:
        avatar_html = f'<img src="data:image/png;base64,{st.session_state.resume_data["avatar_base64"]}" class="preview-avatar">'
        st.markdown(avatar_html, unsafe_allow_html=True)
    
    # 姓名和基本信息（在头像下方）
    st.markdown(f"### {st.session_state.resume_data['name']}")
    st.markdown(f"**职位**：{st.session_state.resume_data['position']}")
    st.markdown(f"**性别**：{st.session_state.resume_data['gender']} | **学历**：{st.session_state.resume_data['education']}")
    st.markdown(f"**工作经验**：{st.session_state.resume_data['work_experience']}年 | **期望薪资**：{st.session_state.resume_data['expected_salary'][0]}-{st.session_state.resume_data['expected_salary'][1]}元")
    st.markdown(f"**联系方式**：{st.session_state.resume_data['phone']} | {st.session_state.resume_data['email']}")
    st.markdown(f"**语言能力**：{', '.join(st.session_state.resume_data['language'])}")
    
    st.markdown('</div>', unsafe_allow_html=True)  # 关闭preview-header
    
    st.markdown('<div class="header-divider"></div>', unsafe_allow_html=True)

    # 个人简介
    st.markdown('<div class="preview-section">', unsafe_allow_html=True)
    st.markdown('<div class="preview-section-title">个人简介</div>', unsafe_allow_html=True)
    st.markdown(f'<p style="color:#E2E8F0">{st.session_state.resume_data["introduction"]}</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # 专业技能
    st.markdown('<div class="preview-section">', unsafe_allow_html=True)
    st.markdown('<div class="preview-section-title">专业技能</div>', unsafe_allow_html=True)
    skills_html = ''.join([f'<span class="skill-tag">{skill}</span>' for skill in st.session_state.resume_data["skills"]])
    st.markdown(skills_html, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)  # 关闭preview-container

# 隐藏Streamlit默认元素
st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)