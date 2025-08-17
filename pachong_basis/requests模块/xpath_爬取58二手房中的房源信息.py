#需求：爬取58二手房中的房源信息
import requests
from lxml import etree
if __name__ == '__main__':
    #爬取到页面源码数据
    url = 'https://bj.58.com/ershoufang/'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    page_text = requests.get(url=url,headers=headers).text

    #数据解析
    tree = etree.HTML(page_text)
    # 存储的就是div【2】的对象
    div_list = tree.xpath('//section[@class="list"]/div')
    print(div_list)
    fp = open('58.txt','w',encoding='utf-8')
    for div in div_list:
        title = div.xpath('./a/div[2]//h3/text()')[0]
        print(title)
        fp.write(title+'\n')


    # response