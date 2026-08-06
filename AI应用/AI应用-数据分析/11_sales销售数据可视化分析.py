# 销售数据可视化分析

import pandas as pd
import matplotlib.pyplot as plt


def init_matplotlib():
    """初始化 matplotlib 配置"""
    plt.rcParams['font.sans-serif'] = ['SimHei']
    plt.rcParams['axes.unicode_minus'] = False


def load_data(filepath: str) -> pd.DataFrame:
    """加载并预处理数据"""
    data = pd.read_csv(filepath, usecols=["商品类别", "销售日期", "销售数量", "销售金额", "销售区域", "客户群体"])
    data["销售日期"] = pd.to_datetime(data["销售日期"]).dt.month
    return data


def plot_monthly_sales(axes, data: pd.DataFrame):
    """需求1：统计每月销售金额的变化趋势（折线图）"""
    values = data.groupby("销售日期")["销售金额"].sum()
    x_dates = values.index.tolist()
    y_value = values.values.tolist()

    axes.plot(x_dates, y_value, color="green", marker="o")
    axes.set_title("每月销售金额", fontsize=18)
    axes.set_xlabel("销售日期", fontsize=16)
    axes.set_ylabel("销售金额", fontsize=16)
    axes.grid(linestyle="--", alpha=0.3)


def plot_category_sales(axes, data: pd.DataFrame):
    """需求2：统计不同商品类别的销售数量对比（柱状图）"""
    type_count = data.groupby("商品类别")["销售数量"].sum().to_dict()
    x_types = list(type_count.keys())
    y_value_types = list(type_count.values())

    bar = axes.bar(x_types, y_value_types, color="green")
    axes.set_title("不同商品类别销售数量", fontsize=18)
    axes.set_xlabel("商品类别", fontsize=16)
    axes.set_ylabel("销售数量", fontsize=16)
    axes.grid(linestyle="--", alpha=0.5)
    axes.tick_params(axis='x', rotation=45)
    axes.bar_label(bar)


def plot_region_sales(axes, data: pd.DataFrame):
    """需求3：统计不同销售区域的销售金额对比（柱状图）"""
    locations = data.groupby("销售区域")["销售金额"].sum().to_dict()
    x_loc = list(locations.keys())
    y_loc = list(locations.values())

    bar = axes.bar(x_loc, y_loc, color="green")
    axes.set_title("不同销售区域的销售金额", fontsize=18)
    axes.set_xlabel("销售区域", fontsize=16)
    axes.set_ylabel("销售金额", fontsize=16)
    axes.grid(linestyle="--", alpha=0.5)
    axes.tick_params(axis='x', rotation=45)
    axes.bar_label(bar)


def plot_customer_pie(axes, data: pd.DataFrame):
    """需求4：统计不同客户群体的销售金额占比（饼状图）"""
    human_types = data.groupby("客户群体")["销售金额"].sum().to_dict()
    x_type = list(human_types.keys())
    y_value = list(human_types.values())

    axes.pie(y_value, labels=x_type, autopct="%1.1f%%", startangle=90)
    axes.set_title("不同客户群体的销售金额占比", fontsize=18)
    axes.legend(loc="lower center", ncol=6)


def main():
    init_matplotlib()

    # 创建子图
    fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(20, 12), dpi=100)
    fig.suptitle("Sales 销售数据可视化分析", fontsize=24, x=0.5, y=0.95)
    fig.subplots_adjust(hspace=0.4, wspace=0.2)

    # 加载数据
    data = load_data("data/sales.csv")

    # 绘制四个图表
    plot_monthly_sales(axes[0][0], data)
    plot_category_sales(axes[0][1], data)
    plot_region_sales(axes[1][0], data)
    plot_customer_pie(axes[1][1], data)

    # 保存并显示
    plt.savefig("data/Sales.png")
    plt.show()


if __name__ == "__main__":
    main()
