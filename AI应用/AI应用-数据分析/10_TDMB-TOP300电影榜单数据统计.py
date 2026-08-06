# 导包
import re
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from pandas import Series


def setup_chinese_display():
    """配置 matplotlib 显示中文"""
    plt.rcParams['font.sans-serif'] = ['SimHei']


def load_data(file_path: str) -> pd.DataFrame:
    """
    加载并预处理电影数据

    Args:
        file_path: CSV 文件路径

    Returns:
        处理后的 DataFrame
    """
    # int64 : 整型数字(不支持空值)
    # Int64 : 整型数字(支持空值)
    # float64 : 浮点型数字(支持空值)
    data = pd.read_csv(
        file_path,
        usecols=["电影名称", "电影年份", "上映日期", "电影标签", "电影时长", "电影语言", "电影评分"],
        dtype={"电影年份": "Int64"}
    )

    # 处理缺失值：用上映日期的年份填充电影年份的空值
    data["电影年份"] = data['电影年份'].fillna(data["上映日期"].str[:4])

    # 使用正则表达式解决语言出现问题的情况
    try:
        idx = []
        language = data["电影语言"]
        for i in language.index:
            if re.search(r"\w+语$", str(language[i])) is None:
                idx.append(i)
        data.loc[idx, "电影语言"] = ""
    except Exception as e:
        print(f"处理语言数据时出错: {e}")

    return data


def plot_yearly_count(axes: Axes, data: pd.DataFrame):
    """
    需求1：统计TOP300的电影中，每一年上映的电影数量的变化（折线图）

    Args:
        axes: 子图对象
        data: 电影数据
    """
    # 分组统计
    year_count = data.groupby("电影年份")["电影年份"].count()

    # 生成连续的年份序列作为 x 轴
    min_year = year_count.index.min()
    max_year = year_count.index.max()
    x = list(range(min_year, max_year + 1))

    # y 轴数据：没有数据的年份用 0 填充
    y = [year_count.get(i, 0) for i in x]

    # 绘制折线图
    axes.plot(x, y, color='black')
    axes.set_title("每年电影数量变化折线图", fontsize=18)
    axes.set_xlabel("电影年份", fontsize=16)
    axes.set_ylabel("电影数量", fontsize=16)

    axes.set_xticks(x[::8])
    axes.set_yticks(range(0, 31, 3))

    # 网格线
    axes.grid(linestyle="--", alpha=0.3)


def plot_language_count(axes: Axes, data: pd.DataFrame):
    """
    需求2：统计对比不同语言电影的数量（柱状图）

    Args:
        axes: 子图对象
        data: 电影数据
    """
    # 获取不同语言对应的电影数量，倒序排序
    language = data.groupby("电影语言")["电影语言"].count().sort_values(ascending=False)
    x_language = language.index.tolist()
    y_language_count = language.values.tolist()

    # 绘制柱状图
    axes.bar(x_language, y_language_count, color="grey", width=0.7)
    axes.set_title("不同语言电影数量柱状图", fontsize=18)
    axes.set_xlabel("语言", fontsize=16)
    axes.set_ylabel("电影数量", fontsize=16)
    axes.grid(linestyle="--", alpha=0.5)
    axes.tick_params(axis='x', rotation=45)


def plot_type_count(axes: Axes, data: pd.DataFrame):
    """
    需求3：统计对比不同类型的电影数量（柱状图）

    Args:
        axes: 子图对象
        data: 电影数据
    """
    # 统计不同类型电影的数量（一个电影可能有多个类型）
    type_count = {}
    for types in data["电影标签"].dropna().str.split(","):
        for t in types:
            type_count[t] = type_count.get(t, 0) + 1

    x_types = list(type_count.keys())
    y_values = list(type_count.values())

    # 绘制柱状图
    axes.bar(x_types, y_values, color="grey", width=0.7)
    axes.set_title("不同类型电影数量柱状图", fontsize=18)
    axes.set_xlabel("类型", fontsize=16)
    axes.set_ylabel("电影数量", fontsize=16)
    axes.grid(linestyle="--", alpha=0.5)
    axes.tick_params(axis='x', rotation=45)


def plot_score_ratio(axes: Axes, data: pd.DataFrame, gap: float = 0.05):
    """
    需求4：统计对比各个电影评分的比例（饼状图）

    Args:
        axes: 子图对象
        data: 电影数据
        gap: 合并小数据的阈值比例，默认 5%
    """
    score_count = data.groupby("电影评分")["电影评分"].count()

    total = score_count.sum()
    # 区分大数据和小数据
    large_scores: Series = score_count.loc[score_count >= total * gap]
    small_scores: Series = score_count.loc[score_count < total * gap]

    # 将小比例数据合并为"其他"
    if small_scores.shape[0] > 0:
        large_scores["其他"] = small_scores.sum()

    scores = large_scores.index.tolist()
    scores_values = large_scores.values.tolist()

    # 绘制饼状图
    axes.pie(scores_values, labels=scores, autopct="%1.1f%%", startangle=0)
    axes.set_title("不同评分电影数量占比", fontsize=18)
    axes.legend(loc="lower center", ncol=6 , bbox_to_anchor=(0.5,-0.1))


def main():
    """主函数：协调整个数据统计和可视化流程"""
    # 配置中文显示
    setup_chinese_display()

    # 创建子图布局
    fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(20, 12), dpi=100)
    fig.suptitle("TMDB-TOP300电影榜单数据统计", fontsize=24, x=0.5, y=0.95)
    fig.subplots_adjust(hspace=0.4, wspace=0.2)

    # 获取四个子图
    axes1: Axes = axes[0][0]
    axes2: Axes = axes[0][1]
    axes3: Axes = axes[1][0]
    axes4: Axes = axes[1][1]

    # 加载数据
    data = load_data('data/movies.csv')

    # 绘制四个图表
    plot_yearly_count(axes1, data)
    plot_language_count(axes2, data)
    plot_type_count(axes3, data)
    plot_score_ratio(axes4, data)

    # 保存并展示图片
    plt.savefig("data/TMDB-TOP300.png")
    plt.show()


if __name__ == "__main__":
    main()
