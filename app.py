import streamlit as st
import importlib.util
import os

# 页面基础配置（必须放在所有内容之前）
st.set_page_config(
    page_title="多页面应用",
    page_icon="🏙️",
    layout="wide"
)

# 获取pages文件夹中的所有Python文件
def get_page_files():
    pages_dir = "pages"
    if not os.path.exists(pages_dir):
        os.makedirs(pages_dir)  # 不存在则创建文件夹
    # 筛选出.py文件并排除__init__.py
    page_files = [f for f in os.listdir(pages_dir) 
                 if f.endswith(".py") and f != "__init__.py"]
    # 提取文件名作为页面名称（去除.py后缀）
    page_names = [os.path.splitext(f)[0] for f in page_files]
    return dict(zip(page_names, page_files))

# 动态导入并运行页面
def load_page(page_file):
    pages_dir = "pages"
    file_path = os.path.join(pages_dir, page_file)
    
    # 动态导入模块
    spec = importlib.util.spec_from_file_location("page_module", file_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

# 获取页面列表
page_dict = get_page_files()
page_list = ["首页"] + list(page_dict.keys())  # 首页+其他页面

# 左侧导航栏
selected_page = st.sidebar.radio(
    "导航菜单",
    page_list,
    index=0
)

# 主内容区
if selected_page == "首页":
    # 主页仅显示一张图片和一段文字
    st.title("欢迎来到我的应用")
    
    image_url = "https://act-upload.mihoyo.com/nap-obc-indep/2025/12/01/73751405/1a556c84769ae60649af2b27ed728bab_4410663657696349435.jpg?x-oss-process=image/format,webp"
    st.image(image_url, use_column_width=True)
    
    # 主页文字内容
    st.write("""
    这是一个多功能应用集合，包含了音乐播放、学生档案管理和南宁美食数据等实用工具。
    请通过左侧导航栏选择您需要使用的功能页面。
    """)
else:
    # 加载选中的页面
    st.title(selected_page)
    try:
        load_page(page_dict[selected_page])
    except Exception as e:
        st.error(f"加载页面失败：{str(e)}")

# 隐藏默认样式
hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
</style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)