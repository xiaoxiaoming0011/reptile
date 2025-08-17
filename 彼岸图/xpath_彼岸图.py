import requests
from lxml import etree
import os

url = 'https://pic.netbian.com/new/'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36 Edg/92.0.902.55'

}
response = requests.get(url, headers=headers)
html = response.text
tree = etree.HTML(html)
# 获取所有图片的url
urls = tree.xpath('//div[@class="slist"]/ul/li')
print(urls)
print(len(urls))
for url in urls:
    # 获取图片的url
    img_url = 'https://pic.netbian.com/'+url.xpath('./a/img/@src')[0]
    # 获取图片的名字
    img_name = url.xpath('./a/img/@alt')[0]
    print(img_url)
    print(img_name)
# 下载图片
    # img = requests.get(img_url, headers=headers).content
    # with open(f'./img/{img_name}.jpg', 'wb') as f:
    #     f.write(img)
    # print(f'{img_name}.jpg 下载完成')


