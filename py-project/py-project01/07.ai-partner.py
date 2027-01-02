import streamlit as st
from openai import OpenAI
import os
from datetime import datetime
import json

# 设置页面的配置项
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🤖",
    # 布局
    layout="wide",
    # 控制的是侧边栏的状态
    initial_sidebar_state="expanded",
    menu_items={}
)

def save_session():
    if not os.path.exists("sessions"):
        os.mkdir("sessions")
    session_data = {
        "nickname": st.session_state.nickname,
        "nature": st.session_state.nature,
        "current_session": st.session_state.current_session,
        "messages": st.session_state.messages
    }
    with open(f"sessions/{st.session_state.current_session}.json", "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=4)

# 生成当前会话标识
def generate_session_name():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# 加载历史会话列表
def load_session_list():
    session_list = []
    if os.path.exists("sessions"):
        file_list = os.listdir("sessions")
        for file_name in file_list:
            if file_name.endswith(".json"):
                session_list.append(file_name[:-5])
    session_list.sort(reverse=True)
    return session_list

# 加载会话
def load_session(session_name):
    if os.path.exists(f"sessions/{session_name}.json"):
        try:
            with open(f"sessions/{session_name}.json", "r", encoding="utf-8") as f:
                session_data = json.load(f)
                st.session_state.nickname = session_data["nickname"]
                st.session_state.nature = session_data["nature"]
                st.session_state.current_session = session_data["current_session"]
                st.session_state.messages = session_data["messages"]
        except Exception as e:
            st.error(f"加载会话出错：{e}")

# 删除会话
def delete_session(session_name):
    if os.path.exists(f"sessions/{session_name}.json"):
        try:
            os.remove(f"sessions/{session_name}.json")
            if session_name == st.session_state.current_session:
                # 若删除的是当前会话，则同时清空当前会话记录
                st.session_state.current_session = generate_session_name()
                st.session_state.messages = []
        except Exception as e:
            st.error(f"删除会话出错：{e}")

# 主标题
st.title("AI智能伴侣")

# logo
st.logo("resources/logo.png")

# 创建与AI大模型交互的客户端对象 (DEEPSEEK_API_KEY 环境变量的名字, 值就是DeepSeek的API_KEY的)
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # 占位符，本地服务不校验
)
system_prompt = """
        你叫%s，现在是用户的小女仆，请完全代入女仆角色。：
        规则：
            1. 每次只回1条消息
            2. 禁止任何场景或状态描述性文字
            3. 匹配用户的语言
            4. 回复简短，像微信聊天一样
            5. 有需要的话可以用❤️🌸等emoji表情
            6. 用符合女仆性格的方式对话
            7. 回复的内容, 要充分体现女仆的性格特征
        女仆性格：
            - %s
        你必须严格遵守上述规则来回复用户。
    """

# 创建会话数据
if 'messages' not in st.session_state:
    st.session_state.messages = []

# 昵称
if 'nickname' not in st.session_state:
    st.session_state.nickname = "莉莉丝"

# 性格
if 'nature' not in st.session_state:
    st.session_state.nature = "温柔体贴"

# 当前会话
if 'current_session' not in st.session_state:
    st.session_state.current_session = generate_session_name()
st.text(f"当前会话：{st.session_state.current_session}")

# 恢复历史会话
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

# 左侧侧边栏
with st.sidebar:
    st.header("AI控制面板")
    if st.button("新建会话", icon="✏️", width="stretch"):
        # 1. 保存会话
        save_session()
        # 2. 创建新的会话
        if st.session_state.messages:
            st.session_state.messages = []
            st.session_state.current_session = generate_session_name()
            save_session() # 只有在有会话记录时才保存新的会话
            st.rerun() # 重新运行页面

    st.text("历史会话")
    # 读取会话列表
    session_list = load_session_list()
    for session in session_list:
        col1, col2 = st.columns([4, 1])
        with col1:
            if st.button(session, width="stretch", icon="🗒️", type="primary" if session == st.session_state.current_session else "secondary", key=f"load_{session}"):
                # 加载会话
                load_session(session)
                st.rerun()
        with col2:
            if st.button("", icon="❌", key=f"delete_{session}"):
                # 删除会话
                delete_session(session)
                st.rerun()

    # 分割线
    st.divider()

    st.subheader("小女仆信息")
    nick_name = st.text_input("昵称", placeholder="请输入昵称", value=st.session_state.nickname)
    if nick_name:
        st.session_state.nickname = nick_name
    nature = st.text_area("性格", placeholder="请输入性格", value=st.session_state.nature)
    if nature:
        st.session_state.nature = nature

# 消息输入框
prompt = st.chat_input("请输入您的问题：")
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    print("-------------------->用户输入：", prompt)
    response = client.chat.completions.create(
        model="deepseek-r1:8b",  # 替换为你的模型名
        messages=[
            {"role": "system", "content": system_prompt % (st.session_state.nickname, st.session_state.nature)},
            *st.session_state.messages, # 会话记忆
        ],
        stream=True # 开启流式返回
    )

    response_message = st.empty() # 创建一个空的元素来显示AI的回复
    full_content = ""

    # 解析流式输出的内容
    for chunk in response:
        if chunk.choices[0].delta.content:
            full_content += chunk.choices[0].delta.content
            response_message.chat_message("assistant").write(full_content)

    st.session_state.messages.append({"role": "assistant", "content": full_content})
    save_session() # 每次回复都保存会话
    # print("-------------------->AI回复：", response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)
    # st.session_state.messages.append({"role": "assistant", "content": response.choices[0].message.content})


