# Python进阶学习
## Matplotlib库
+ 使用范围:提供图像绘制功能
+ pyplot子库
  + plot:绘制线图和散点图
  + scatter:绘制散点图
  + bar:绘制水平或者垂直条形图
  + imshow:用于绘制图像
  + subplots:用于直接创建子图
+ 基本用法
  + 导入：`import matplotlib.pyplot as plt`
  + 绘图：`plt.plot(x, y)` 等接口绘图
  + 展示：`plt.show()` 弹出窗口渲染图像
  + 保存：`plt.savefig("文件名.png")` 输出到文件
+ 常用设置
  + `plt.title`：标题
  + `plt.xlabel` / `plt.ylabel`：坐标轴标签
  + `plt.legend`：图例
  + `plt.grid`：网格线 