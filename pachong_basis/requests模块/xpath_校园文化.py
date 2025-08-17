import requests
from lxml import etree
import re
from urllib.parse import urljoin, urlparse

if __name__ == '__main__':
    # 爬取的url
    url = 'https://www.gzeic.com/index/xywh.htm'
    # UA伪装
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }

    count = 3
    city_list = []  # 校园网的网页
    data_list = []  # 使用data_list代替list，避免覆盖内置函数list

    # 循环访问页面并解析数据
    while count > -1:
        if count == 0:
            url = 'https://www.gzeic.com/index/xywh.htm'
        else:
            url = 'https://www.gzeic.com/index/xywh/' + str(count) + '.htm'
        # 发送requests请求
        vus = requests.get(url=url, headers=headers)
        vus.encoding = 'utf-8'
        response= vus.text
        # 数据解析
        tree = etree.HTML(response)
        href = tree.xpath('//ul[@class="ul-listh2 wow fadeInDown"]/li')
        for htm in href:
            href_value = 'https://www.gzeic.com' + htm.xpath('./a/@href')[0]  # 提取列表中的元素并与字符串连接
            city_list.append(href_value)
        count -= 1
    # 把url处理后存进city_list = []
    city_list_cleaned = [url.replace('..', '') for url in city_list]
    print(city_list_cleaned, len(city_list_cleaned))

    #便利获取的网页
    for get_url in city_list_cleaned:
        #发送请求
        ss = requests.get(url=get_url,headers=headers)
        # 指定编码为 UTF-8
        ss.encoding = 'utf-8'
        responses = ss.text
        #正则筛选
        cleaned_text = re.sub(r'<script.*?</script>', '', responses, flags=re.DOTALL)
        #转换为html的格式
        tree = etree.HTML(cleaned_text)
        #xpath定位
        form = tree.xpath('//div[@class="col-l"]/form/div[1]| //div[@class="col-l"]/form/div[2]')
        for tit in form:
            xyw_ti = tit.xpath('.//text()')
            xy = ''.join(xyw_ti).replace('\r\n', '')
            data_list.append(xy)
        # 将数据写入CSV文件
    print(data_list)
    with open('gzeic_yxwh_data.csv', 'w', encoding='utf-8-sig') as file:
        for data in data_list:
            file.write(data + '\n')
    print("Good bye!")







