import requests
from lxml import etree
#需求：爬取梨视频的视频数据
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.71 Safari/537.36"
}
#基本原则：线程池处理的是阻塞且耗时的操作
#对下述的url发起请求解析出视频详情页的url和视频的名称
url = 'https://www.pearvideo.com/video_1792594'
# https://www.pearvideo.com/video_1792594
page_tet = requests.get(url=url,headers=headers).text
tree = etree.HTML(page_tet)
print(tree)
video = tree.xpath('//*[@id="JprismPlayer"]/video/@src/text()')
print(video)
# with open('pearvideo.html', 'w', encoding='utf-8') as fp:
#     fp.write(page_tet)