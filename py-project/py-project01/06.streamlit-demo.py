import streamlit as st

# 设置页面的配置项
st.set_page_config(
    page_title="Streamlit入门",
    page_icon="🧊",
    # 布局
    layout="wide",
    # 控制的是侧边栏的状态
    initial_sidebar_state="expanded",
    menu_items={}
)

# 标题
st.title("streamlit title")
st.header("streamlit header")
st.subheader("streamlit subheader")


# 段落
st.write("streamlit subheader")

# 图片
st.image("./images/esili.png", width=500)

# 音频
st.audio("resources/audio.mp3")

# 视频
st.video("resources/news.mp4")

# logo
st.logo("resources/logo.png")

# 表格
student_data = {
    "姓名": ["王林", "李慕婉", "贝罗", "莫厉海", "石萧"],
    "学号": ["20260001", "20260002", "20260003", "20260004", "20260005"],
    "语文": [98, 90, 59, 29, 80],
    "数学": [88, 78, 65, 70, 39],
    "英语": [99, 89, 87, 59, 62],
    "总分": [285, 257, 211, 158, 181]
}
st.table(student_data)

# 输入框
name = st.text_input("请输入姓名:")
st.write(name)

# 密码输入框
password = st.text_input("请输入密码：", type="password")
st.write(password)

# 单选按钮
gender = st.radio("选择您的性别：", ["男", "女", "未知"], index=2)
st.write(gender)