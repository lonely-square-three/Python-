from traceback import print_tb

import numpy as np
# 数据类型对象dtype
'''
数据的类型
数据的大小
数据的字节顺序（大端或者小端法）
numpy.dtype(object, align, copy)
object表示要转换为的数据类型的对象
align如果为true，填充字段使其类似C的结构体
copy复制dtype对象，如果为false，则是对内置数据对象的引用
'''

data = np.dtype(np.int32)
print(data)

# i4对应int32
data1 = np.dtype('i4')
print(data1)

# 结构化数据类型的使用
data2 = np.dtype([('age',np.int8)])
print(data2)

# 将数据类型应用到ndarray对象
a = np.array([(10,),(20,),(30,)],dtype=data2)
print(a)

print(a['age'])