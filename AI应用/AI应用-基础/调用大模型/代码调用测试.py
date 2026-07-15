'''
PyPI，全称Python Package Index，
是由Python官方和社区共同维护的Python第三方软件包的官方仓库
pip，是Python官方提供的Python包管理工具，提供了对Python包的查找，下载，安装，卸载等功能
'''


# 用于获取操作系统信息
import os
# 引入openai提供的库
from openai import OpenAI

# 建立客户端对象，DEEPSEEK_API_KEY为环境变量，值是APIKEY值
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")

response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "你是谁，你能帮我做什么"},
    ],
    stream=False,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}}
)

print(response.choices[0].message.content)
