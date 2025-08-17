import requests
from lxml import etree

if __name__ == '__main__':
    # 设置请求头信息
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }

    count = 3
    data_list = []  # 使用data_list代替list，避免覆盖内置函数list

    # 循环访问页面并解析数据
    while count > -1:
        if count == 0:
            url = 'https://www.gzeic.com/index/xywh.htm'
        else:
            url = 'https://www.gzeic.com/index/xywh/' + str(count) + '.htm'

        # 发送请求获取页面内容
        response = requests.get(url=url, headers=headers)
        # 设置编码格式为utf-8
        response.encoding = 'utf-8'
        page_text = response.text

        # 数据解析
        tree = etree.HTML(page_text)
        tata = tree.xpath('//ul[@class="ul-listh2 wow fadeInDown"]/li')
        print(tata)

        # 提取信息并清洗时间数据
        for gz in tata:
            title = gz.xpath('./a/div/h3/text()')[0]
            time = gz.xpath('./a/div/div/text()')[0]
            # 清洗时间信息，去除换行符
            time1 = time.replace('\r\n', '')
            # 将标题和清洗后的时间信息组合并添加到data_list中
            data_list.append(title + "," + time1)
            print(title + time)

        count -= 1

    # 将数据写入CSV文件
    with open('gzeic.csv', 'w', encoding='utf-8-sig') as file:
        for data in data_list:
            file.write(data + '\n')

    print("Good bye!")
