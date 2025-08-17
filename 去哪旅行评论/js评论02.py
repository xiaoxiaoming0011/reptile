import requests
from lxml import etree
import time

headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
}

base_url = 'https://travel.qunar.com/place/api/html/comments/poi/709275'
params = {
    'poiList': 'true',
    'sortField': '1',
    'img': 'true',
    'rank': '0',
    'pageSize': '20'
}

# 打开文件，用于保存评论数据
with open('东方明珠景点评论.txt', 'w', encoding='utf-8') as file:
    print('-------------------开始爬取---------------------')

    # 遍历页数页
    for page in range(1, 21):
        print(f"Fetching page {page}...")
        params['page'] = str(page)
        response = requests.get(url=base_url, headers=headers, params=params)

        # 获取返回的json数据
        result = response.json()

        # 解析HTML字符串
        html_content = result['data']
        tree = etree.HTML(html_content)

        # 获取所有评论项
        li_list = tree.xpath('//ul[@id="comment_box"]/li')

        for li in li_list:
            # 初始化一个字典用于存储评论信息
            comment_info = {}

            # 获取评论用户名称
            user_names = li.xpath('.//div[@class="e_comment_usr_name"]/a/text()')
            if user_names:
                clean_user_name = user_names[0].replace('\n', '').replace('\t', '').replace('\r', '').strip()
                comment_info['用户名称'] = clean_user_name

            # 获取评论标题
            comment_titles = li.xpath('.//div[@class="e_comment_title"]/a/text()')
            if comment_titles:
                clean_comment_title = comment_titles[0].replace('\n', '').replace('\t', '').replace('\r', '').strip()
                comment_info['评论标题'] = clean_comment_title

            # 获取评论的具体内容
            comment_pois = li.xpath('.//div[@class="e_comment_content"]/p/text()')
            if comment_pois:
                clean_comment_poi = comment_pois[0].replace('\n', '').replace('\t', '').replace('\r', '').strip()
                comment_info['具体内容'] = clean_comment_poi

            # 获取评论日期
            comment_dates = li.xpath('.//div[@class="e_comment_add_info"]/ul/li[1]/text()')
            if comment_dates:
                clean_comment_date = comment_dates[0].replace('\n', '').replace('\t', '').replace('\r', '').strip()
                comment_info['评论日期'] = clean_comment_date

            # 将评论信息写入文件
            for key, value in comment_info.items():
                file.write(f"{key}: {value}\n")
            file.write("-------------------------\n")

        time.sleep(2)  # 等待2秒

    print("---------------爬取成功-----------------")
