import requests
from lxml import etree

# 对验证码图片进行捕获和识别
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
}
url = 'http://www.renren.com/login?to=http%3A%2F%2Fwww.renren.com%2FSysHome.do'
page_text = requests.get(url=url, headers=headers).text
tree = etree.HTML(page_text)
print(tree)
code_img_src = 'http://www.renren.com' + tree.xpath('//*[@id="app"]/div[3]/div/div[2]/div[1]/a[1]/div[1]/img/@src')[0]
# http://www.renren.com/static/img/party.798b5bb3.png
code_img_data = requests.get(url=code_img_src, headers=headers).content
# print(code_img_data)
with open('./code01.png', 'wb') as fp:
    fp.write(code_img_data)
    # print('下载成功')
# 使用云打码平台提供的示例代码进行验证码的识别
