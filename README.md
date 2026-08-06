# Python 进阶学习

一个综合性的 Python 进阶学习项目，涵盖 AI 应用开发、数据分析、Web 爬虫等领域。

## 项目概览

```
Python_learning_upgrade/
├── AI应用/
│   ├── AI应用-基础/                    # 大模型基础知识
│   │   ├── 大模型部署.md
│   │   ├── 大模型调用.md
│   │   └── 调用大模型/                 # 代码调用与提示词工程
│   │
│   ├── AI应用-实战/                    # Streamlit + DeepSeek 实战
│   │   ├── streamlit学习.py
│   │   ├── 01-文件操作入门--json操作.py
│   │   ├── 02-文件操作入门.py
│   │   └── AI智能伴侣/                # 对话式 AI Web 应用
│   │       ├── ai_partner_1_界面布局.py
│   │       ├── ai_partner_2_多轮记忆.py
│   │       ├── ai_partner_3_流式输出.py
│   │       ├── ai_partner_4_会话管理.py
│   │       └── ai_partner_5_展示会话列表.py
│   │
│   ├── AI应用-数据分析/                # 数据分析全流程
│   │   ├── 01_Jupyter演示.ipynb
│   │   ├── 02_Pandas入门.ipynb
│   │   ├── 03_Pandas_DataFrame与Series.ipynb
│   │   ├── 04_Pandas数据读取与写入.ipynb
│   │   ├── 05_Pandas数据清洗.ipynb
│   │   ├── 06_Pandas数据排序与分组.ipynb
│   │   ├── 07_Matplotlib入门.ipynb
│   │   ├── 08_Matplotlib核心图表.ipynb
│   │   ├── 09_TMDB-TOP300电影榜单分析.ipynb
│   │   ├── 10_TDMB-TOP300电影榜单数据统计.py
│   │   ├── 11_sales销售数据可视化分析.ipynb
│   │   └── 11_sales销售数据可视化分析.py
│   │
│   └── AI应用-爬虫/                    # 网络爬虫学习
│       ├── 入门/                       # 爬虫基础（requests、BeautifulSoup、XPath）
│       └── 案例/                       # 实战案例（电影榜单爬取、正则表达式、数据清洗）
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

### 3. 数据分析

Python 数据分析全流程学习，详见 [AI应用/AI应用-数据分析/README.md](AI应用/AI应用-数据分析/README.md)

- **Jupyter Notebook**：交互式编程笔记本，代码、图表、笔记一体化
- **Pandas**：DataFrame 与 Series、数据读写、数据清洗、排序分组
- **Matplotlib**：折线图、柱状图、饼状图、子图布局
- **实战案例**：TMDB TOP300 电影榜单分析、销售数据可视化分析

### 4. 网络爬虫

网络爬虫基础知识与实战案例，详见 [AI应用/AI应用-爬虫/readme.md](AI应用/AI应用-爬虫/readme.md)

- **入门**：requests 请求、BeautifulSoup 解析、XPath 语法
- **案例**：电影榜单爬取、CSV 数据处理、正则表达式、数据清洗

## 快速开始

### 环境要求

- Python 3.8+
- 推荐使用虚拟环境

### 安装依赖

```bash
pip install streamlit openai faker numpy matplotlib pandas jupyter lxml requests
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

# 启动 Jupyter Notebook
cd AI应用/AI应用-数据分析
jupyter notebook
```

## 学习路线

1. **入门**：了解大模型部署与调用基础（AI应用-基础）
2. **实践**：学习 Streamlit 框架，构建 AI 智能伴侣（AI应用-实战）
3. **数据**：掌握 Pandas 数据处理与 Matplotlib 可视化（AI应用-数据分析）
4. **扩展**：学习网络爬虫与数据采集（AI应用-爬虫）

## 相关资源

- [Streamlit 官方文档](https://docs.streamlit.io/)
- [DeepSeek 开放平台](https://platform.deepseek.com/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Pandas 官方文档](https://pandas.pydata.org/)
- [Matplotlib 官方文档](https://matplotlib.org/)
- [Jupyter 官方文档](https://jupyter.org/)
