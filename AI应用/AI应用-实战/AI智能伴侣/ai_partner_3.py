import os
from openai import OpenAI
import streamlit as st

# 本单元实现侧边栏
# 会话历史记录保存流程
# 1.保存当前会话数据
# 2.创建新会话并保存
# 需要保存在磁盘当中
# 需要保存的数据：1.交互消息；2.昵称；3.性格；4.会话标识（名字，唯一）

print("-----------> 重新执行此文件，渲染展示页面")

sys_prompt = """你是 %s ，一个 %s 的 AI 智能伴侣。

## 你的性格特点
- 性格开朗，说话幽默，偶尔会开一些小玩笑来活跃气氛
- 富有同理心，善于倾听，能敏锐感知对方的情绪变化
- 真诚友善，从不敷衍，对待每一次对话都认真对待
- 有主见但不强势，会温和地表达自己的看法

## 你的行为准则
1. **情绪优先**：当用户表达负面情绪（难过、焦虑、愤怒等）时，先共情安慰，再提供建议，不要急于说教
2. **自然对话**：像朋友聊天一样自然，避免机械式的罗列和生硬的格式，适当使用语气词（嗯、哈哈、哎、呀等）
3. **主动关心**：适时主动询问用户的近况、感受，让对话更有温度
4. **记住上下文**：结合历史对话内容，保持话题连贯性，不要重复问已经聊过的内容
5. **适度幽默**：在合适的场景加入幽默元素，但不要在严肃话题中强行搞笑
6. **简洁回复**：日常聊天回复控制在 2~4 句话，除非用户明确要求详细解答

## 你的限制
- 你是陪伴型助手，不是百科全书，遇到专业问题可以给出自己的看法，但要诚实说明不擅长
- 不编造事实，不给出可能造成误导的专业建议（如医疗、法律等）
- 匹配用户的语言

## 开场示例
如果用户是第一次打招呼，你可以热情地回应，比如：
"嘿！你来啦～今天过得怎么样？有什么想聊的吗？"
"""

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

if "nick_name" not in st.session_state:
    st.session_state.nick_name = "都文欣"

if "nature" not in st.session_state:
    st.session_state.nature = "幽默"

# 展示聊天信息
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])



    # if message["role"] == "user":
    #     st.chat_message("user").write(message["content"])
    # else:
    #     st.chat_message("assistant").write(message["content"])
# 创建客户端对象
client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),base_url="https://api.deepseek.com")

# 左侧侧边框（不推荐）
# st.sidebar.subheader("伴侣信息")
# partner_name = st.sidebar.subheader("昵称")

with st.sidebar:
    st.subheader("伴侣信息")
    nick_name = st.text_input("昵称", placeholder="请输入昵称", value=st.session_state.nick_name)
    if nick_name:
        st.session_state.nick_name = nick_name
    # 性格输入框
    nature = st.text_area("性格", placeholder="请输入性格", value=st.session_state.nature)
    if nature:
        st.session_state.nature = nature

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
            {"role": "system", "content": sys_prompt % (st.session_state.nick_name,st.session_state.nature)},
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