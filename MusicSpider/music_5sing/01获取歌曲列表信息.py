import requests
from lxml import etree

header = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
}
for pages in range(1, 51):
    base_url = 'https://5sing.kugou.com/yc/list?t=2&l=&s=&p={}'.format(pages)
    print(base_url)

    response = requests.get(url=base_url, headers=header)
    # 提取歌曲基本信息
    page = response.text
    html = etree.HTML(page)
    dl_list = html.xpath('//div[@class="lists"]/dl')
    # print(htmls)
    for dl in dl_list:
        # 歌曲名字
        music_title = dl.xpath('.//h3/a/text()')[0]
        # 歌曲id
        music_id = dl.xpath('.//a/@argid')[0]
        # 歌曲首页链接  https://5sing.kugou.com/yc/4372795.html
        music_url = 'https://5sing.kugou.com' + dl.xpath('.//h3/a/@href')[0]
        print('歌曲名称：{}，链接：{}，ID：{}'.format(music_title, music_url, music_id))


