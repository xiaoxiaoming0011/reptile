import requests
from lxml import etree
from openpyxl import Workbook

if __name__ == '__main__':
    url = 'https://wjw.guizhou.gov.cn/zwgk/gzhgfxwjsjk/gfxwjsjk/index.html'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/77.0.3865.90 Safari/537.36"
    }
    page_text = requests.get(url=url, headers=headers)
    page_text.encoding = 'utf-8'
    pade=page_text.text
    tree = etree.HTML(pade)
    print(tree)
    src_a = tree.xpath('//div[@class="TableList Box MT15"]/table/tbody/tr')
    print(src_a)
    # 创建 Excel 文件
    wb = Workbook()
    ws = wb.active
    ws.append(['标题', '链接'])
    for li in src_a:
        img_alt = li.xpath('./td/a/@title')[0]
        herf = li.xpath('./td/a/@href')[0]

        print(img_alt,herf)
        # 将数据写入 Excel 文件
        ws.append([img_alt,herf])

    wb.save("E:/pycharm-professional-2022.2.3/xiangmu/text/食品安全data.xlsx")
    print('数据保存到文件中')