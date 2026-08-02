from lxml import html

# 读取目标文件
with open("resources/sample_page.html","r",encoding="utf-8") as f:
    html_text = f.read()

    # 解析html文本，将其转换为一个文档对象
    document = html.fromstring(html_text)

    # 解析表头
    # 此处不能将//改为/，/表示从根节点开始匹配，而根节点不是table
    # //表示从任意位置开始匹配
    # th_list = document.xpath("//table/thead/tr/th/text()")
    th_list = document.xpath("//thead/tr/th/text()")
    print(th_list)

    # tr[2]：表示匹配第二个tr标签
    td_list = document.xpath("//tbody/tr[2]/td/text()")
    print(td_list)

    # last()表示匹配最后一个
    td_list = document.xpath("//tbody/tr[last()-1]/td/text()")
    print(td_list)

    # a[@class]
    a_list = document.xpath("//a[@class]/text()")
    print(a_list)

    # a[@class='news-title']
    a_list = document.xpath("//a[@data-id='1004']/text()")
    print(a_list)

    # *：表示匹配任意标签
    th_list = document.xpath("//tbody/tr/*/text()")
    print(th_list)

    # @*：表示元素的任何属性
    th_list = document.xpath("//table/tbody/@*")
    print(th_list)