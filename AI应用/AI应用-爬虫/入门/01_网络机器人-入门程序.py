import requests

# 定义url
target_url = "https://www.tiobe.com/tiobe-index/"

# 发送请求，获取数据
response = requests.get(target_url)


# 输出数据到控制台
# 响应的是前段页面的代码
print(response.text)