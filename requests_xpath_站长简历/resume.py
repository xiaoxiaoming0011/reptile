import requests
from lxml import etree
import os

if __name__ == '__main__':
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    url = 'https://sc.chinaz.com/jianli/'
    link_list = []
    city_list = []

    response = requests.get(url=url, headers=headers)
    response.encoding = 'utf-8'
    html_content = response.text
    tree = etree.HTML(html_content)

    links = tree.xpath('//div[@id="main"]//div/a/@href')
    link_list.extend(links)
    # print(link_list)

    for link_url in link_list:
        res_open = requests.get(url=link_url, headers=headers)
        res_open.encoding = 'utf-8'
        res_opens = res_open.text
        trees = etree.HTML(res_opens)
    #
        data_h1 = trees.xpath('//div[@class="ppt_left fl"]//div/h1/text()')[0]
        # print(data_h1)
        data_li = trees.xpath('//div[@class="down_wrap"]/div[2]/ul/li[2]')
        for li_element in data_li:
            lj = li_element.xpath('./a/@href')[0]
            print(lj)
            city_list.append(lj)
            # 将data_h1和lj拼接，并添加到city_list列表中
    #         city_list.append(f"{data_h1}, {lj}")
    #
    # # 打印提取的数据列表
    # print(len(city_list),city_list)
    # 设置要下载的RAR文件的链接列表和目标文件夹路径

    link_list1 = city_list
    target_folder = 'E:\\pycharm-professional-2022.2.3\\xiangmu\\requests_xpath_站长简历\\Resume_material\\output_data\\rar'

    # 创建目标文件夹（如果不存在）
    if not os.path.exists(target_folder):
        os.makedirs(target_folder)

        # 循环下载每个链接的文件并保存到目标文件夹
    for link in link_list1:
        response = requests.get(link, stream=True)

        # 检查下载是否成功
        if response.status_code == 200:
            temp_file = os.path.join(target_folder, os.path.basename(link))  # 使用链接的文件名作为临时文件名
            with open(temp_file, 'wb') as f:
                for chunk in response.iter_content(chunk_size=1024):
                    if chunk:
                        f.write(chunk)
            print(f'文件 {os.path.basename(link)} 已保存到目标文件夹。')
        else:
            print(f'下载失败，状态码：{response.status_code}')


