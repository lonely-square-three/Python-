# 文件操作入门：打开、读/写、关闭，文件编码通常采用utf-8
# 打开文件
f = open("file_test.txt","r",encoding="utf-8")
# 读取文件内容
content = f.read() # 读取所有内容
print(content)
# 关闭文件
f.close()

# 方法2
f = open("file_test.txt","r",encoding="utf-8")
content_list = f.readlines()
for line in content_list:
    print(line.strip())
    # 需要去除多余字符
f.close()

# 写模块
f = open("file_test1.txt","w",encoding="utf-8")
content_write = '''哈哈，好呀！那我给你讲一个关于一只特别的小海鸥的故事吧——

从前有只叫羽毛的小海鸥，它特别特别想飞上云霄，可是每次拍打几下翅膀就觉得累，总想着：“哎呀，好难啊，我是不是天生飞不高？”

有一天，老海鸥爷爷对它说：“你知道吗？在我们海鸥的世界里，飞得最高的鸟儿并不是翅膀最有力的那只，而是最懂得利用风向的那只。”

羽毛好奇地问：“风向？那是什么呀？”

老海鸥笑了笑：“生活里的困难就像逆风，看上去挡住你了，其实是帮你飞更高的机会呀——只要你稍微调整角度。”

羽毛半信半疑，但还是试着在风最大的那天迎着风展开翅膀。奇妙的是，当它不再拼命对抗风，而是借风滑翔的时候，竟然越飞越高，最后穿过了云层，看见了一望无际的金色阳光～

从那以后，羽毛再也不怕困难了，它知道：有时候，那些让你觉得费力的东西，反而能带你看到更远的风景。
'''
f.write(content_write)
f.close()

# 如果文件出现了异常，资源无法进行释放
# try...finally...
# 引入with资源释放方案
# 打开文件
with open("file_test1.txt","w",encoding="utf-8") as f:
    # 写入文件内容
    f.write(content_write)
    f.flush()

# 读写json格式文件
# 需要序列化、反序列化，序列化为保存为json文件，反序列化就是加载json格式的文件
