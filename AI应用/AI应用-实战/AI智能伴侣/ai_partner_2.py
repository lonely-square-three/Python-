import os
from openai import OpenAI
import streamlit as st
from streamlit import session_state

print("-----------> 重新执行此文件，渲染展示页面")

sys_prompt = "you are humourous talker"

logo_path = "F:\Python_learning_upgrade\AI应用\AI应用-实战\AI智能伴侣\logo\logo.png"
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="👋",

    # 布局
    layout="wide",

    # 侧边栏状态
    initial_sidebar_state="expanded",
    menu_items={}
)

st.title("AI智能伴侣")

# logo
st.logo(logo_path)

# 初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []

# 展示聊天信息
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])



    # if message["role"] == "user":
    #     st.chat_message("user").write(message["content"])
    # else:
    #     st.chat_message("assistant").write(message["content"])
# 创建客户端对象
client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),base_url="https://api.deepseek.com")

# 聊天输入框
msg = st.chat_input("说点什么")
if msg: # 字符串会自动转化为bool值
    # name仅用于表示用户
    st.chat_message("user").write(msg)
    # 输出日志
    print("------------------> 调用AI大模型，提示词：",msg)
    st.session_state.messages.append({"role":"user","content":msg})

    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": sys_prompt},
            *st.session_state.messages
        ],
        # 流式输出修改
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )

    # 描述大模型返回的结果
    # 非流式输出
    # print("------------------< 大模型返回的结果", response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)
    # st.session_state.messages.append({"role": "assistant", "content": response.choices[0].message.content})

    # 流式输出
    # response当中有多个数据包，需要遍历这个数据包
    response_message = st.empty() # 创建一个空的容器，用于展示大模型返回的结果
    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_response += content
            # 使用一个固定的对象进行输出
            response_message.chat_message("assistant").write(full_response)

    # 保存大模型返回的结果
    st.session_state.messages.append({"role": "assistant", "content": full_response})