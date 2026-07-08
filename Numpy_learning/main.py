import numpy as np

# numpy库当中的多维数组
# 要求每一维分量的长度必须相同
a = np.array([[1,2,3,0],[1,2,3,4],[0,1,2,0 ]],ndmin=3)
print(a)

b = np.array([1,1,1,1,1],dtype=str)

# dtype=list 不是NumPy支持的标量类型，数组会被转为object类型，元素仍为原始整数而非列表
c = np.array([1,1,1,1,1],dtype=list)
print(b)
print(c)

for i in c:
    print(type(i))

