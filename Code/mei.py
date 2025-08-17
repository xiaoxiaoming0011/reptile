import requests
from lxml import etree

if __name__ == '__main__':
    url = 'https://huaban.com/topics/topic-zhiwuhuahuiniankouxilie/6012816'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    page_text = requests.get(url=url, headers=headers).text
    tree = etree.HTML(page_text)
    src_a = tree.xpath('//div[@class="Cndo32CN"]/div')
    for li in src_a:
        img_alt = li.xpath('a/img/@srcset')
        if img_alt:  # 检查img_alt是否为空
            img_name = img_alt[0].split(' ')[0]  # 使用空格分割并取第一个部分，即删除了结尾的 "2x"
            print(img_name)
        else:
            print("No image found.")
