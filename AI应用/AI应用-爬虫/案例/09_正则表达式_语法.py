import re

s1 = "18809090000是我的手机号，188开头的，以00结尾的；我的另一个手机号是15500008888，两个QQ号分别是12345678和87654321，邮箱为python666@163.com"

# 正则表达式
print(re.findall(r"188.*",s1)) # * 表示匹配任意字符
print(re.findall(r"188.?",s1)) # ? 匹配0个或者1个字符(最多出现一次)
print(re.findall(r"188.+",s1)) # + 匹配1个或者多个字符(最少出现一次)

print(re.findall(r"188\d{8}",s1)) # {8} 匹配8个
print(re.findall(r"155\d{6,10}",s1)) # 匹配6到10个
print(re.findall(r"155\d{6,}",s1)) # 匹配6个或者更多

print("第三轮")
# 匹配3或者8
print(re.findall(r"1[38]\d{8}",s1))
# 匹配非3或者8
print(re.findall(r"1[^38]\d{8}",s1))
# 3-9 表示一个范围
print(re.findall(r"1[3-9]\d{8}",s1))
# ^ 表示匹配开头
print(re.findall(r"^1[3-9]\d{9}",s1))
# $ 表示匹配结尾
print(re.findall(r"^1[3-9]\d{9}$",s1))

# \w 匹配任何单词字符(a-z、A-Z、0-9、其他语言字符) -- 默认行为
# \w+至少有一个单词字符，@，\w+至少出现一次单词字符，\.表示'.'本身
# 注意此时无法匹配到'，'
print(re.findall(r"\w+@\w+\.\w+",s1))
print(re.findall(r"\w+@\w+\.\w+",s1, re.ASCII)) # 不匹配其他语言字符

s2 = "现在的时间是2026-08-03 17:56:29，今天天气还可以，气温28度"
print(re.findall(r"\d{4}-\d{2}-\d{2}",s2))
print(re.findall(r"(\d{4})-(\d{2})-(\d{2})",s2))