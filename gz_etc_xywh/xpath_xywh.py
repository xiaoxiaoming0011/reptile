import requests
from lxml import etree

if __name__ == '__main__':
    list_data = []
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    url = 'https://www.gzeic.com/index/xywh.htm'
    bs = requests.get(url=url, headers=headers)
    bs.encoding = 'utf-8'
    response = bs.text
    tree = etree.HTML(response)

    li_data = tree.xpath('//div[@class ="wp"]/ul/li')

    for li in li_data:
        title = li.xpath('./a/div/h3/text()')[0] if li.xpath('./a/div/h3/text()') else ''
        time = li.xpath('./a/div/div/text()')
        # 清洗每个时间条目并将列表转换为字符串
        cleaned_times = [t.strip() for t in time if t.strip()]
        time_str = ', '.join(cleaned_times)
        # 将标题和时间作为字符串附加到 list_data 中
        list_data.append(f"{title}, {time_str}")
    print(list_data)
    # 将数据写入CSV文件
    # with open('gzeicxywh.csv', 'w', encoding='utf-8-sig') as file:
    #     for data in list_data:
    #         file.write(data + '\n')
    #
    # print("Good bye!")

