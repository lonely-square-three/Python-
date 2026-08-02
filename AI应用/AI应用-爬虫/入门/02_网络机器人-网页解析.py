from lxml import html

# 读取html文件
with open("resources/sample_page.html","r",encoding="utf-8") as f:
    html_text = f.read()

    # 解析html文本，转换为一个文档对象
    document = html.fromstring(html_text)

    # text()用于获取文本

    # 解析表头 - xpath语法
    th_list = document.xpath("//table/thead/tr/th/text()")
    print(th_list)

    # 解析表格中的数据 - xpath语法
    td_list = document.xpath("//table/tbody/tr/td/text()")
    print(td_list)

    # 获取所有行数据
    tr_list = document.xpath("//table/tbody/tr")
    for tr in tr_list:
        td_list = tr.xpath("./td/text()")
        print(td_list)
