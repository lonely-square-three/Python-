import requests
from lxml import html

# 写入表格
def write_to_csv(data):
    try : 
        with open("resources/TIOBE.csv","a",encoding="utf-8") as f:
            f.write(data)
    except Exception as e:
        print(f"errer:{e}")
    finally:
        pass

# 定义url
target_url = "https://www.tiobe.com/tiobe-index/"

# 发送请求，获取数据
response = requests.get(target_url)

# 解析数据
document = html.fromstring(response.text)

index = 0
# 获取表头
th_list = document.xpath("//table[@id='top20']/thead/tr/th/text()")
for i in th_list:
    if i == "Change" and index == 0:
        index += 1
        continue
    write_to_csv(i)
    write_to_csv(",")
write_to_csv("\n")
print(th_list)

# 获取表格中的数据,逐行打印
td_list = document.xpath("//table[@id='top20']/tbody/tr")
for td in td_list:
    td_list_row = td.xpath("./td/text()")
    for i in td_list_row:
        write_to_csv(i)
        write_to_csv(",")
    write_to_csv("\n")
    print(td_list_row)

# 输出数据到控制台
# 响应的是前段页面的代码
# print(response.text)