import requests
import re
from lxml import etree
from bs4 import BeautifulSoup
if __name__ == '__main__':
    # 爬取的url
    url = 'https://www.gzeic.com/index/xywh.htm'
    # UA伪装
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    page_url = 'https://www.gzeic.com/info/1156/5539.htm'
    response = requests.get(url=page_url, headers=headers)
    response.encoding = 'utf-8'  # 指定编码为 UTF-8
    html_text = response.text
    cleaned_text = re.sub(r'<script.*?</script>', '', html_text, flags=re.DOTALL)
    tree = etree.HTML(cleaned_text)
    form = tree.xpath('//div[@class="col-l"]/form/div[1]| //div[@class="col-l"]/form/div[2]')
    for tit in form:
        xyw_ti=tit.xpath('.//text()')
        xy = ''.join(xyw_ti).replace('\r\n', '')
        print(xyw_ti)
