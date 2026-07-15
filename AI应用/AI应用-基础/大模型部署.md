## 本地部署
Ollama是一个运行在本地，管理大语言模型的工具。

### 安装方法（自定义目录）
需要提前准备好安装包，在cmd当中切换至Ollama安装包目录，执行如下命令：
```angular2html
OllamaSetup.exe /F:Ollama[此处为自定义目录]
```
安装完成后，执行Ollama --help查看默认帮助
若需要部署具体的模型，执行命令:
```angular2html
Ollama run qwen3.5:2b
```
安装完成后Ollama自带一个客户端对话工具，使用```Ollama list```罗列出当前本地已经部署的模型

## 官方开放API
以DeepSeek API开放平台为例，在platform创建API key