import requests
from lxml import etree
import os
import pandas as pd

def get_dd_sweatshirts(url):
    data_list = []
    response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}).text
    html = etree.HTML(response)
    li_list = html.xpath('//ul[@class="bigimg cloth_shoplist"]/li')

    if not li_list:
        print(f'页面 {url} 中未找到商品信息。')
        return data_list

    for li in li_list:
        li_src = 'https:' + li.xpath('./a/img/@src | ./a/img/@data-original')[0]
        li_alt = li.xpath('./a/@title')[0]
        li_href = 'https:' + li.xpath('./a/@href')[0]
        li_span = li.xpath('./p/span/text()')[0]

        data_list.append({'图片地址:': li_src, '商品名称:': li_alt, '商品价格:': li_span})

    print(f'页面 {url} 中找到 {len(li_list)} 条商品信息。')
    return data_list

def save_data(data_list):


    file_path = os.path.join('卫衣_data.xlsx')
    df = pd.DataFrame(data_list)
    df.to_excel(file_path, index=False)
    print(f'保存成功，文件路径为: {file_path}')

if __name__ == '__main__':
    base_url = 'https://search.dangdang.com/?key=%CE%C0%D2%C2&category_id=10010336&page_index='

    all_data = []
    for page in range(1, 20):
        url = base_url + str(page)
        data = get_dd_sweatshirts(url)
        all_data.extend(data)

    if all_data:
        save_data(all_data)
