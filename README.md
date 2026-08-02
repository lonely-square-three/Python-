# Python 进阶学习

一个综合性的 Python 进阶学习项目，涵盖 AI 应用开发、数据分析、Web 爬虫等领域。

## 项目概览

```
Python_learning_upgrade/
├── AI应用/                          # AI 技术学习与实战
│   ├── AI应用-基础/                 # 大模型基础知识
│   │   ├── 大模型部署.md            # 部署方式：本地/官方API/云平台
│   │   ├── 大模型调用.md            # 网络基础、HTTP协议、SDK调用
│   │   └── 调用大模型/              # 代码调用示例与提示词工程
│   │
│   ├── AI应用-实战/                 # 实战项目
│   │   ├── streamlit学习.py         # Streamlit 框架入门
│   │   └── AI智能伴侣/             # 对话式 AI Web 应用
│   │       ├── ai_partner_1_界面布局.py
│   │       ├── ai_partner_2_多轮记忆.py
│   │       ├── ai_partner_3_流式输出.py
│   │       ├── ai_partner_4_会话管理.py
│   │       └── ai_partner_5_展示会话列表.py
│   │
│   ├── AI应用-爬虫/                 # 网络爬虫学习
│   │   ├── 入门/                    # 爬虫基础概念
│   │   └── 案例/                    # 实战案例
│   │
│   └── 数据分析/                    # 数据分析基础库
│       ├── Numpy_learning/          # 多维数组与数值运算
│       └── matplotlib_learning/     # 数据可视化
│
└── 网络机器人/                      # 网络机器人相关
```

## 模块说明

### 1. AI 应用基础

大模型的部署与调用前置知识，详见 [AI应用/AI应用-基础/README.md](AI应用/AI应用-基础/README.md)

- **部署方式**：本地部署（Ollama）、官方开放 API（DeepSeek）、云服务平台
- **大模型调用**：网络基础、HTTP 协议、OpenAI SDK 客户端
- **提示词工程**：角色 / 任务 / 要求

### 2. AI 实战项目

基于 Streamlit + DeepSeek 构建的对话式 Web 应用，详见 [AI应用/AI应用-实战/README.md](AI应用/AI应用-实战/README.md)

- **技术栈**：Python + Streamlit + OpenAI SDK（调用 DeepSeek API）
- **核心功能**：幽默风格对话、多轮会话记忆、流式输出、会话管理
- **运行命令**：`streamlit run ai_partner_2_多轮记忆.py`

### 3. 网络爬虫

网络爬虫基础知识与实战案例，详见 [AI应用/AI应用-爬虫/readme.md](AI应用/AI应用-爬虫/readme.md)

- 应用场景：搜索引擎、舆情监控、商业分析、AI 训练语料

### 4. 数据分析

Python 数据分析基础库学习，详见 [AI应用/数据分析/](AI应用/数据分析/)

- **Numpy**：多维数组 ndarray 与高效数值运算，详见 [Numpy_learning/README.md](AI应用/数据分析/Numpy_learning/README.md)
- **Matplotlib**：数据可视化绑图库，详见 [matplotlib_learning/README.md](AI应用/数据分析/matplotlib_learning/README.md)

## 快速开始

### 环境要求

- Python 3.8+
- 推荐使用虚拟环境

### 安装依赖

```bash
pip install streamlit openai faker numpy matplotlib
```

### 配置 API 密钥

使用 DeepSeek 官方 API 需要配置环境变量：

```bash
# Windows PowerShell
$env:DEEPSEEK_API_KEY = "你的API密钥"

# Linux/Mac
export DEEPSEEK_API_KEY="你的API密钥"
```

### 运行示例

```bash
# 启动 AI 智能伴侣
cd AI应用/AI应用-实战/AI智能伴侣
streamlit run ai_partner_2_多轮记忆.py
```

浏览器自动打开 `http://localhost:8501` 即可开始对话。

## 学习路线建议

1. **入门**：了解大模型部署与调用基础（AI应用-基础）
2. **实践**：学习 Streamlit 框架，构建 AI 智能伴侣（AI应用-实战）
3. **扩展**：学习数据分析库（Numpy、Matplotlib）
4. **进阶**：探索网络爬虫与数据采集

## 相关资源

- [Streamlit 官方文档](https://docs.streamlit.io/)
- [DeepSeek 开放平台](https://platform.deepseek.com/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Numpy 官方文档](https://numpy.org/doc/)
- [Matplotlib 官方文档](https://matplotlib.org/)
