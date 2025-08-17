import requests
from lxml import etree
import os
if __name__ == '__main__':
    url = 'https://pic.netbian.com/4kdongwu/'
    #UA:伪装
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    response = requests.get(url=url,headers=headers)
    # response.encoding='utf-8'
    pata_text =response.text
#数据解析src的属性值  alt的属性值
    tree = etree.HTML(pata_text)
    # print(tree)
    li_list = tree.xpath('//div[@class="slist"]/ul/li')
    # print(li_list)
    #创建一个文件夹
    if not os.path.exists('./picLibs'):
        os.mkdir('./picLibs')
    for li in li_list:
        img_src = 'http://pic.netbian.com'+li.xpath('./a/img/@src')[0]
        img_name = li.xpath('./a/img/@alt')[0]+'.jpg'
        #通用处理中文乱码的解决方法
        img_name= img_name.encode('iso-8859-1').decode('gbk')
        # print(img_src,img_name)
    #请求图片进行持久化储存
        imgdata = requests.get(url=img_src,headers=headers).content
        img_path = 'picLibs'+img_name
        with open(img_path,'wb')as fp:
            fp.write(imgdata)
            print(img_name,'下载成功')
