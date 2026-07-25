# 编程 Log

> AI 智能伴侣项目开发过程中遇到的报错与排查记录，按发现时间反向排序。

---

## 报错 1 — 修改昵称/性格后发送消息报 `NameError: name 'client' is not defined`

### 报错信息

```
NameError: name 'client' is not defined

File "F:\Python_learning_upgrade\AI应用\AI应用-实战\AI智能伴侣\ai_partner_5_展示会话列表.py", line 179, in <module>
    response = client.chat.completions.create(
```

### 现象

修改了侧边栏的昵称、性格后，在聊天框发送消息，立刻抛 `NameError`。看似"改名字惹的祸"，其实与改名无关。

### 根本原因

`ai_partner_5_展示会话列表.py` 从头到尾**只 import 了 `OpenAI` 类，但从未实例化 `client` 对象**：

```python
from openai import OpenAI       # 只引入类，不创建对象
...
response = client.chat...       # ← client 在内存里根本不存在
```

对照前四个文件均显式写了 `client = OpenAI(...)`，唯独第五个漏了。

### 为什么"改了名才出现"？

- 改昵称/性格 → Streamlit 触发 `rerun` → `session_state.messages` 已有历史 → 重新渲染历史消息
- 界面变化让人误以为是"改名引发的错误"，实际是之后在聊天框发消息时才首次执行到第 179 行
- 没改名时根本没走到 `client`，自然没报错 → 这是一种**时序巧合**

### 概念辨析

| 写法 | 作用 |
| --- | --- |
| `from openai import OpenAI` | 把类 `OpenAI` 引入当前文件命名空间（拿到"工具箱"） |
| `client = OpenAI(api_key=..., base_url=...)` | 实际创建一个客户端对象（"开箱使用"） |

类比：`from datetime import datetime` 只是引入工具，`now = datetime.now()` 才真正造出一个对象。

### 修复

在 `st.logo(logo_path)` 后补：

```python
client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
```

---

## 报错 2 — 点击历史会话后保存成新记录而非覆盖原记录

### 现象

点击侧边栏某个历史会话 → 再发消息 → `sessions/` 下出现一个**新的**时间戳文件，而不是覆盖原会话。

### 根本原因

`load_session()` 函数第 29 行**拼写错误**——存的是 `"current_session"`（两个 r），读的却是 `"currrent_session"`（三个 r）：

```python
st.session_state.current_session = session_data["currrent_session"]  # ← 三个 r
```

### 连锁反应

```
点击会话 → load_session 执行到第 29 行
        → session_data["currrent_session"] 查不到该 key
        → 抛 KeyError
        → 被 except 捕获 → 显示"加载会话失败!" → 函数中途退出
        → st.session_state.current_session 未被覆盖，仍是旧的会话标识
        → st.rerun() 重跑脚本
        → 用户发消息 → save_session() 以"未更新的旧标识"作文件名
        → 写入新文件，而非覆盖原会话文件
```

### 伴生隐患（`save_session` 结构不安全）

第 39 行 `if` 只保护了字典构造，未保护写文件操作：

```python
def save_session():
    if st.session_state.current_session:
        session_data = { ... }          # 仅当 if 成立才赋值

    if not os.path.exists("sessions"):  # if 之外，照常执行
        os.mkdir("sessions")

    with open(...) as f:                # 若上面 if 不成立，session_data 为上一轮残留
        json.dump(session_data, ...)
```

### 修复

**1. 第 29 行拼写**：

```python
st.session_state.current_session = session_data["current_session"]  # 两个 r
```

**2. `save_session` 用 early return 收紧作用域**：

```python
def save_session():
    if not st.session_state.current_session:
        return
    session_data = {
        "nick_name": st.session_state.nick_name,
        "nature": st.session_state.nature,
        "current_session": st.session_state.current_session,
        "messages": st.session_state.messages
    }
    if not os.path.exists("sessions"):
        os.mkdir("sessions")
    with open(f"sessions/{st.session_state.current_session}.json", "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)
```

---

## 报错 3 — `st.button()` 缺少 `label` 参数

### 报错信息

```
TypeError: ButtonMixin.button() missing 1 required positional argument: 'label'

File "F:\Python_learning_upgrade\AI应用\AI应用-实战\AI智能伴侣\ai_partner_5_展示会话列表.py", line 155, in <module>
    if st.button(icon="❌"):
File "F:\Python_learning_upgrade\.venv\lib\site-packages\streamlit\runtime\metrics_util.py", line 568, in wrapped_func
    result = non_optional_func(*args, **kwargs)
```

### 报错原因

> `st.button()` 的第一个位置参数 `label` 为**必填项**，用于设置按钮上显示的文字。

第 155 行调用时只传入了关键字参数 `icon="❌"`，遗漏了 `label`，因此 Python 抛出 `missing 1 required positional argument: 'label'`。

### 错误写法 vs 正确写法

```python
# ❌ 错误：缺少 label
if st.button(icon="❌"):
    pass

# ✅ 正确：补全 label 参数
if st.button("删除", icon="❌"):
    pass
```

| 对比项 | 错误写法 | 正确写法 |
| --- | --- | --- |
| `label` | 缺失 | `"删除"` |
| `icon` | `"❌"` | `"❌"` |
| 结果 | 抛出 `TypeError` | 渲染出带 ❌ 图标的删除按钮 |

### 修复建议

1. **必填项优先**：调用 `st.button()` 时务必先传入 `label`（按钮文字），`icon` 属于可选美化参数
2. **同列对照**：同文件第 151 行 `st.button(session, icon="🌐")` 写法正确，两处按钮可对照修改
3. **如不需文字**：若希望只显示图标，可将 `label` 传空字符串 `""`（部分 Streamlit 版本支持），但推荐保留简短文字以保证可读性与无障碍访问性

---

## 报错 4 — `width` 关键字参数拼写错误

### 报错信息

```
TypeError: ButtonMixin.button() got an unexpected keyword argument 'witdh'

File "F:\Python_learning_upgrade\AI应用\AI应用-实战\AI智能伴侣\ai_partner_5_展示会话列表.py", line 151, in <module>
    if st.button(session,witdh="stretch",icon="🌐",key=f"load_{session}"):
```

### 报错原因

两层问题叠加：

1. **拼写错误**：写成 `witdh`，正确拼写是 `width`
2. **版本依赖**：`st.button()` 的 `width` 参数在 Streamlit 1.33+ 才支持，即便拼对了，版本过低仍会报 `unexpected keyword argument 'width'`

### 修复

```python
# 正确写法：补全 label + 修正 width 拼写
if st.button(session, width="stretch", icon="🌐", key=f"load_{session}"):
```

先确认版本：

```powershell
streamlit --version
```

若低于 1.33，升级：

```powershell
pip install -U streamlit
```