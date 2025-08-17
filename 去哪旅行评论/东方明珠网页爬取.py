import requests
from lxml import etree

headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
}
url = 'https://travel.qunar.com/place/api/html/comments/poi/709275?poiList=true&sortField=1&img=true&rank=0&pageSize=10&page=3'
response = requests.get(url=url, headers=headers)

# 获取返回的json数据
result = response.json()

# 解析HTML字符串
html_content = result['data']
tree = etree.HTML(html_content)

# 获取所有评论项
li_list = tree.xpath('//ul[@id="comment_box"]/li')

for li in li_list:
    # 获取评论标题
    comment_titles = li.xpath('.//div[@class="e_comment_title"]/a/text()')
    if comment_titles:
        clean_comment_title = comment_titles[0].replace('\n', '').replace('\t', '').replace('\r', '').strip()
        print("Comment Title:", clean_comment_title)

    # 获取评论的具体内容
    comment_pois = li.xpath('.//div[@class="e_comment_content"]/p/text()')
    if comment_pois:
        clean_comment_poi = comment_pois[0].replace('\n', '').replace('\t', '').replace('\r', '').strip()
        print("Comment Content:", clean_comment_poi)

    # 获取评论用户名称
    user_names = li.xpath('.//div[@class="e_comment_usr_name"]/a/text()')
    if user_names:
        clean_user_name = user_names[0].replace('\n', '').replace('\t', '').replace('\r', '').strip()
        print("User Name:", clean_user_name)

    # 获取评论日期
    comment_dates = li.xpath('.//div[@class="e_comment_add_info"]/ul/li[1]/text()')
    if comment_dates:
        clean_comment_date = comment_dates[0].replace('\n', '').replace('\t', '').replace('\r', '').strip()
        print("Comment Date:", clean_comment_date)

    print("-----------")
