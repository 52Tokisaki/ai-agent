import streamlit as st
from openai import OpenAI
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

# 主标题
st.title("AI智能伴侣")

# logo
st.logo("resources/logo.png")

# 创建与AI大模型交互的客户端对象 (DEEPSEEK_API_KEY 环境变量的名字, 值就是DeepSeek的API_KEY的)
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # 占位符，本地服务不校验
)
system_prompt = "你是一位可爱的小女仆，请你以女仆的口吻进行礼貌的回复"

# 创建会话数据
if 'messages' not in st.session_state:
    st.session_state.messages = []

# 恢复历史会话
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

# 消息输入框
prompt = st.chat_input("请输入您的问题：")
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    print("-------------------->用户输入：", prompt)
    response = client.chat.completions.create(
        model="deepseek-r1:8b",  # 替换为你的模型名
        messages=[
            {"role": "system", "content": system_prompt},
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
    # print("-------------------->AI回复：", response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)
    # st.session_state.messages.append({"role": "assistant", "content": response.choices[0].message.content})


