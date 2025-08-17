import requests
import pandas as pd
from lxml import etree
headers = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
}
params = {
'Referer':'https://travel.qunar.com/p-oi709275-dongfangmingzhu'
}

url = 'https://travel.qunar.com/p-oi709275-dongfangmingzhu'
# for i in range(1, 11):
#     print(i)
#
#     url = 'https://travel.qunar.com/place/api/html/comments/poi/709275?poiList=true&sortField=1&rank=0&pageSize=10&page={}'.format(i)
#
response = requests.get(url=url,data=params,headers=headers).text
tree = etree.HTML(response)
data_list = {
    '用户名': [],
    '热评': [],
    '评论': [],
    '时间': [],

}
# print(tree)
li_list = tree.xpath('//ul[@id="comment_box"]/li')
# print(li_list)
for li in li_list:
    name = li.xpath('.//div[2]/a/text()')[0]
    data_list['用户名'].append(name)

    comment_titles = li.xpath('.//div/div[1]/a/text()')
    if comment_titles:
        clean_comment_title = comment_titles[0].replace('\n', '').replace('\t', '').replace('\r', '').strip()
        # print(clean_comment_title)
        data_list['热评'].append( clean_comment_title)

    comment_pois = li.xpath('.//div/div/div[3]/p/text()')
    if comment_pois:
        clean_comment_poi = comment_pois[0].replace('\n', '').replace('\t', '').replace('\r', '').strip()
        # print(clean_comment_poi)
        data_list['评论'].append(clean_comment_poi)

    times = li.xpath('.//div/div/div[5]/ul/li/text()')[0]
    # print(times)
    data_list['时间'].append(times)
print(data_list)

data = pd.DataFrame(data_list)

data.to_excel('../movieinfo/旅游评论.xlsx', index=False)
print('爬取成功')

