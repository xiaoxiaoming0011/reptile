import requests
from lxml import etree
if __name__ == '__main__':
    header={
        "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    url = 'https://book.douban.com/top250?start=25'

    response = requests.get(url=url,headers=header)
    response.encoding = 'utf-8'
    responses = response.text
    tree = etree.HTML(responses)
    print(tree)
    # res_tr = tree.xpath('//div[@class="grid-16-8 clearfix"]/div/div/table')
    # print(res_tr)