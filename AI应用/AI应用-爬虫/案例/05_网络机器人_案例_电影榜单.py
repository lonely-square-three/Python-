import requests
import csv
from lxml import html

# 常量
MOVIE_LIST_FILE = "movie_list.csv"
TMDB_BASE_URL = "https://www.themoviedb.org"
TMDB_TOP_URL_1 = "https://www.themoviedb.org/movie/top-rated" # 当前代码只能获取第一页的数据吗，高分电影榜单数据
TMDB_TOP_URL_2 = "https://www.themoviedb.org/discover/movie/items" # 获取第二页之后的数据

# 点击载入更多后，浏览器地址并未发生改动
# 请求方式变为POST请求，每次请求的请求头相同，只有请求体不同，将page作为查找关键
def get_movie_info(movie_info_url):
    # 发送请求，获取电影详情数据
    movie_response = requests.get(movie_info_url,timeout=60)
    # 解析数据，获取电影详情
    movie_doc = html.fromstring(movie_response.text)
    # 电影名称
    movie_names = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/a/text()")
    movie_years = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/span/text()")
    moive_dates = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[2]/text()")
    moive_tags = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[3]/a/text()")
    movie_cost_times = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[4]/text()")
    movie_score = movie_doc.xpath("//*[@id='consensus_pill']/div/div[1]/div/div/@data-percent")
    movie_languages = movie_doc.xpath("//*[@id='media_v4']/div/div/div[2]/div/section/div[1]/div/section[1]/p[3]/text()")
    movie_directors = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/ol/li[1]/p[1]/a/text()")
    movie_authors = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/ol/li[2]/p[1]/a/text()")
    movie_slogans = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/h3[@class='tagline']/text()")
    movie_desriptions = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/div/p/text()")

    # 返回电影详情 - 字典
    movie_info = {
        "电影名称": movie_names[0].strip() if movie_names else '',
        "电影年份": movie_years[0].strip() if movie_years else '',
        "上映日期": moive_dates[0].strip() if moive_dates else '', 
        "电影标签": ",".join(moive_tags) if moive_tags else '',
        "电影时长": movie_cost_times[0].strip() if movie_cost_times else '',
        "电影评分": movie_score[0].strip() if movie_score else '',
        "电影语言": movie_languages[0].strip() if movie_languages else '',
        "电影导演": ",".join(movie_directors) if movie_directors else '',
        "电影作者": ",".join(movie_authors) if movie_authors else '',
        "电影标语": movie_slogans[0].strip() if movie_slogans else '',
        "电影描述": movie_desriptions[0].strip() if movie_desriptions else '',
    }

    return movie_info


def save_all_movies(all_movies):
    with open(f"csv_data/{MOVIE_LIST_FILE}","w",encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile,fieldnames=["电影名称","电影年份","上映日期","电影标签","电影时长","电影评分","电影语言","电影导演","电影作者","电影标语","电影描述"])
        writer.writeheader() # 写入表头
        writer.writerows(all_movies) # 写入数据

# 主函数，定义核心逻辑
def main():
    # 发送请求，获取榜单数据
    # timeout表示超时时间
    response = requests.get(TMDB_TOP_URL_1,timeout=60)
    print("发送请求获取电影榜单数据...")

    # 解析数据，获取电影列表
    document = html.fromstring(response.text)
    movie_list = document.xpath("//*[@id='page_1']/div/div/div[@class='w-full overflow-hidden rounded-xl border border-gray-200 bg-white shadow-sm transition-colors hover:border-gray-300']")

    all_movies = []
    # 遍历电影列表，获取电影详情
    for movie in movie_list:
        movie_urls = movie.xpath("./div/div/a/@href")
        if movie_urls:
            movie_info_urls = TMDB_BASE_URL + movie_urls[0]
            # 发送请求，获取电影详情数据
            movie_info = get_movie_info(movie_info_urls)
            all_movies.append(movie_info)
    # 保存数据，保存为csv文件
    print("获取到所有的电影数据详情，保存电影数据到csv文件...")
    save_all_movies(all_movies)

if __name__ == '__main__':
    main()
