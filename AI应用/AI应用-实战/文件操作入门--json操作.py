import json

user = {
    "name" : "都文欣",
    "age" : "20",
    "gender" : "女",
    "hobbies" : "吃粑粑"
}

with open("user.json", "w", encoding="utf-8") as f:
    json.dump(user,f,ensure_ascii=False, indent=2)
    # 表示将user写入f这个文件
    # 此时对中文字符处理存在问题，要将ensure_ascii改为false，原始所有非acsii数据都会进行转换,indent表示缩进

with open("user.json", "r", encoding="utf-8") as f:
    user = json.load(f)
    print(user)
    print(type(user))