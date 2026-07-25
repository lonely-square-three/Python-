# AI应用 - 实战

将 AI 大模型技术落地到具体业务场景的实战项目。

## 目录结构

```
AI应用-实战/
├── streamlit学习.py     # Streamlit 框架入门示例
├── README.md            # 本说明文件
└── AI智能伴侣/          # 实战项目：对话式 AI Web 应用
    ├── ai_partner_1_界面布局.py          # 阶段一：基本布局 & 单次交互
    ├── ai_partner_2_多轮记忆.py          # 阶段二：会话记忆 & 多轮对话
    ├── ai_partner_3_流式输出.py          # 阶段三：流式输出 & 侧边栏伴侣信息
    ├── ai_partner_4_会话管理.py          # 阶段四：会话数据持久化
    ├── ai_partner_5_展示会话列表.py      # 阶段五：历史会话列表展示
    ├── logo/                             # 应用 logo 资源
    └── 介绍.md         # 项目详细说明
```

## Streamlit 库

+ 简介：Streamlit 是一个开源的 Python 库，专为数据工程师和机器学习工程师设计，用来快速基于 Python 代码构建交互式的 Web 网站（无需掌握前端技术）
+ 学习示例：`streamlit学习.py` 演示了常用组件
  + 文本展示：`st.title` / `st.header` / `st.subheader` / `st.write`
  + 媒体组件：`st.image`(图片) / `st.video`(视频) / `st.logo`(logo)
  + 数据表格：结合 `Faker` 库生成模拟学生成绩并 `st.table` 渲染
  + 交互控件：`st.text_input`(输入框) / `st.text_input` 密码模式 / `st.radio`(单选)
  + 页面配置：`st.set_page_config`(标题、图标、布局、侧边栏状态)
+ 运行方式：`streamlit run streamlit学习.py`

## 实战项目

### AI 智能伴侣

基于 Streamlit + DeepSeek 官方 API 构建的对话式 Web 应用，无需前端技术即可搭建交互式聊天界面。

+ 技术栈：Python + Streamlit（Web 界面）+ OpenAI SDK（调用 DeepSeek API）
+ 部署方式：官方开放 API，密钥通过环境变量 `DEEPSEEK_API_KEY` 注入
+ 核心功能：幽默风格对话、多轮会话记忆（session_state 历史 "滚雪球"）
+ 运行命令：`streamlit run ai_partner_2_多轮记忆.py`

详细说明见：[AI智能伴侣/介绍.md](AI智能伴侣/介绍.md)

## 运行前置

1. 安装依赖：在项目虚拟环境中安装 `streamlit`、`openai`、`faker`
   ```powershell
   pip install streamlit openai faker
   ```
2. 配置 DeepSeek API Key（在 platform.deepseek.com 创建）
   ```powershell
   $env:DEEPSEEK_API_KEY = "你的API密钥"
   ```
3. 启动对应脚本
   ```powershell
   streamlit run ai_partner_2_多轮记忆.py
   ```
4. 浏览器自动打开 `http://localhost:8501` 即可开始对话