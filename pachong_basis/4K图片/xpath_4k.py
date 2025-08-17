import requests
from lxml import etree
import os
if __name__ == '__main__':
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    for pag in range(11):
        # print(url)
        pag= str(pag)
        if pag == '0':
            url = 'https://pic.netbian.com/'
        else:
            url = 'https://pic.netbian.com/index_'+pag+'.html'
        print(url)
        # get请求
        vs = requests.get(url=url, headers=headers)
        # vs.encoding='utf-8'
        # 通用处理中文乱码的解决方法
        response = vs.text
        # 解析数据
        tree = etree.HTML(response)
        # xpath定位
        img_list = tree.xpath('//div[@class="slist"]/ul/li')
        # print(img_list)
        # 创建一个文件夹
        if not os.path.exists('./biantupian'):
            os.mkdir('./biantupian')
        for li in img_list:
            img_li = 'https://pic.netbian.com' + li.xpath('./a//img/@src')[0]
            img_alt = li.xpath('./a//img/@alt')[0] + '.jpg'
            # print(img_li,img_alt)
            # 通用处理中文乱码的解决方法
            img_name = img_alt.encode('iso-8859-1').decode('gbk')
            # 请求图片进行持久化储存
            img_data = requests.get(url=img_li, headers=headers).content
            img_path = 'biantupian' + img_name
            with open(img_path, 'wb') as fp:
                fp.write(img_data)
                print(img_name, '下载成功')
