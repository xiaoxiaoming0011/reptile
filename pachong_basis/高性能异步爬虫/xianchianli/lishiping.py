import requests
from lxml import etree
import re
from multiprocessing.dummy import Pool
#需求：爬取梨视频的视频数据
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.71 Safari/537.36"
}
#基本原则：线程池处理的是阻塞且耗时的操作
#对下述的url发起请求解析出视频详情页的url和视频的名称
url = 'https://www.pearvideo.com/category_1'
# https://www.pearvideo.com/video_1792594
page_tet = requests.get(url=url,headers=headers).text

tree = etree.HTML(page_tet)
li_list = tree.xpath('//ul[@id="listvideoListUl"]/li')
urls= []#存储虽有视频的链接个和名字
uels1 = [
    'https://video.pearvideo.com/mp4/short/20240312/cont-1792594-16021704-hd.mp4',
    'https://video.pearvideo.com/mp4/short/20240312/cont-1792590-16021690-hd.mp4',
    'https://video.pearvideo.com/mp4/short/20240306/cont-1792483-16021289-hd.mp4',
    'https://video.pearvideo.com/mp4/adshort/20190326/cont-1534885-13736020_adpkg-ad_hd.mp4'
]

for li, url1 in zip(li_list, uels1):
    detail_url = 'https://www.pearvideo.com/' + li.xpath('./div/a/@href')[0]
    name = li.xpath('./div/a/div[2]/text()')[0] + '.mp4'
    print(detail_url,name)
    # detail_page_text = requests.get(url=detail_url, headers=headers).text
    # ex = 'srcUrl="(.*?)",vdoUrl'
    # video_url = re.findall(ex,detail_page_text)[0]
    # print(video_url)

    dic = {
        'name': name,
        'url': url1
    }
    urls.append(dic)
    # print(urls)
def get_video_data(dic):
    url = dic['url']
    print(dic['name'],'正在下载')
    data = requests.get(url=url,headers=headers).content
    #持久化存储操作
    with open(dic['name'],'wb') as fp:
        fp.write(data)
        print(dic["name"],'下载成功')
#使用线程池对视频数据进行请求（较为耗时的阻塞操作）

pool = Pool(4)
pool.map(get_video_data,urls)

pool.close()
pool.join()





