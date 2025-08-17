import requests
from lxml import etree

ulr = 'https://bbs.pku.edu.cn/v2/post-read-single.php?bid=351&type=2&postid=27779468'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/94.0.4606.81 Safari/537.36'
}
response = requests.get(url=ulr, headers=headers)
html = etree.HTML(response.text)
data_list = html.xpath('//div[@class="body file-read image-click-view"]/p/text()')
print(data_list)

with open('招聘帖子.txt', 'w', encoding='utf-8') as f:
    f.write(str(data_list))

