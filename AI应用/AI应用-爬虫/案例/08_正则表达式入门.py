import re

s1 = "19912345678是我的手机号，你记住了吗？我的另一个手机号是19812345678，两个QQ号分别是12345678 和 87654321你记住了吗？"
s2 = "我的手机号是19912345678，你记住了吗？我的另一个手机号是19812345678，两个QQ号分别是12345678 和 87654321你记住了吗？"

# match - 从字符串的开头开始匹配，只会匹配第一个匹配项
# \会被默认为转移字符，两种解决方法
# re.match(r"1[3-9]\d{9}")
result = re.match("1[3-9]\\d{9}",s1) 
print(result.group()) # 获取到匹配的结果
print("获取到的匹配位置为" + str(result.span()))

# 获取索引项的开始匹配
print(result.start())

# 获取索引项的结束匹配
print(result.end())

# search - 从任意位置开始匹配，搜索第一个匹配项
result = re.search("1[3-9]\\d{9}",s2) 
print(result.group()) # 获取到匹配的结果
print("获取到的匹配位置为" + str(result.span()))

# 获取索引项的开始匹配
print(result.start())

# 获取索引项的结束匹配
print(result.end())

# findall - 从任意位置开始搜索所有匹配项
result = re.findall("1[3-9]\\d{9}",s2)
print(type(result)) # 返回的list对象

for re in result:
    print(re)