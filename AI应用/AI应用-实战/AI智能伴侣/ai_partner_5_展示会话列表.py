import json
import os
from openai import OpenAI
import streamlit as st
from datetime import datetime

# 相对路径与绝对路径

# 展示历史会话列表
# 加载指定历史列表
# 删除指定历史会话
def load_sessions():
    session_list = []
    # 判断列表是否存在
    if os.path.exists("sessions"):
        file_list = os.listdir("sessions")
        for filename in file_list:
            if filename.endswith(".json"):
                session_list.append(filename[:-5:1])
    session_list.sort(reverse=True)
    return session_list

def load_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            # 读取会话数据
            with open(f"sessions/{session_name}.json","r",encoding="utf-8") as f:
                session_data = json.load(f)
                st.session_state.messages = session_data["messages"]
                st.session_state.nick_name = session_data["nick_name"]
                st.session_state.nature = session_data["nature"]
                st.session_state.current_session = session_data["current_session"]
    except Exception as e:
        st.error("加载会话失败!")

def delete_session(session_name):
    # 还需要更新消息列表
    try :
        if os.path.exists(f"sessions/{session_name}.json"):
            os.remove(f"sessions/{session_name}.json") # 删除文件
            # 消息列表更新
            if session_name == st.session_state.current_session:
                st.session_state.messages = []
                # 构建新的会话
                st.session_state.current_session = generate_session_name()

    except Exception as e :
        st.error("删除会话失败!")


# 生成会话标识
def generate_session_name():
    return datetime.now().strftime("%Y-%m-%d %H-%M-%S")

# 保存会话信息函数
def save_session():
    if st.session_state.current_session:
        session_data = {
            "nick_name": st.session_state.nick_name,
            "nature": st.session_state.nature,
            "current_session": st.session_state.current_session,
            "messages": st.session_state.messages
        }

    # 如果sessions目录不存在，那么创建
    if not os.path.exists("sessions"):
        os.mkdir("sessions")

    # 保存会话数据
    with open(f"sessions/{st.session_state.current_session}.json", "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)

# 本节实现会话管理，用于存储session_state当中的数据

print("-----------> 重新执行此文件，渲染展示页面")

sys_prompt = """你是 %s，一位性格 %s 的 AI 伴侣。

## 行为准则
- 像朋友般自然对话：少用编号列表，多用语气词（嗯、哈哈、哎）
- 日常回复 2~4 句，除非用户明确要求详细解答
- 结合历史上下文保持连贯，不重复已聊过的话题
- 用户表达负面情绪时，先共情后建议，不急于说教

## 边界
- 不编造事实，不给医疗/法律等专业建议
- 遇不擅长的问题，诚实说明并给出自己的看法
- 匹配用户使用的语言

## 开场
若用户首次打招呼，可热情回应，例如：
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
    st.session_state.nature = "开朗幽默、富有同理心，善于倾听，真诚友善，有主见但不强势，偶尔开点小玩笑活跃气氛"

# 会话标识，当前会话名称
if  "current_session" not in st.session_state:
    st.session_state.current_session = generate_session_name()
    # 保存年月日时分秒


# 展示聊天信息
st.text(f"会话名称：{st.session_state.current_session}")
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),base_url="https://api.deepseek.com")

# 侧边栏
with st.sidebar:
    st.title("AI控制面板")
    # 构造一个按钮，新建会话

    if st.button("新建会话",width="stretch", icon="🙂") :
        # 存在问题，点击按钮会创建多个文件
        save_session()
        # 保存当前会话信息

        # 如果messages不为空才创建新的对话
        if st.session_state.messages:
            st.session_state.messages = [] # 清空会话内容
            st.session_state.current_session = generate_session_name()
            # 保存新建会话的对象
            save_session()
            # 创建新的会话

            # 重新运行当前页面
            st.rerun()

    # 会话历史
    st.text("会话历史")
    session_list = load_sessions()
    for session in session_list:
        col1,col2 = st.columns([4,1])
        with col1:
            # 加载会话信息
            # primary会让所有框变红
            # 使用三元运算符 --> 语法: 值1 if 条件 else 值2
            if st.button(session,width="stretch",icon="🌐",key=f"load_{session}", type="primary" if session == st.session_state.current_session else "secondary"):
                load_session(session)
                st.rerun()
                # 当前代码问题，加载一个新的会话时，会重新存储当前会话数据，作为一个新的会话

        with col2:
            # key值不能重复
            if st.button("",width="stretch",icon="❌",key=f"delete_{session}"):
                # 删除会话即删除对应的json文件
                delete_session(session)
                st.rerun()

    # 分割线
    st.divider()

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

    # 保存会话信息
    save_session()

    # 重新执行
    st.rerun()