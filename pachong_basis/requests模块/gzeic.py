import requests
from lxml import etree
if __name__ == '__main__':

    #获取网页
    url = 'https://www.gzeic.com/index/xywh.htm'
    #UA伪装
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    response = requests.get(url=url,headers=headers)
    response.encoding = 'utf-8'  # 设置编码格式为utf-8
    page_text = response.text
    # 数据解析
    tree = etree.HTML(page_text)
    tata = tree.xpath('//ul[@class="ul-listh2 wow fadeInDown"]/li/a')
    print(tata)
    # fp = open('gzeic.txt','w',encoding='utf-8')
    # for gz in tata:
    #     title = gz.xpath('./a/div/h3/text()')[0]
    #     time = gz.xpath('./a/div/div/text()')[0]
    #     print(title)
    #     fp.write(title+' '+time+'\n')
