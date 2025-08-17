import time
import execjs
import requests
from lxml import etree
from jsonpath import jsonpath
from concurrent.futures.thread import ThreadPoolExecutor


class MusicSpider:
    header = {
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.11 (KHTML, like Gecko) Chrome/23.0.1271.64 Safari/537.11'
    }
    # 生成签名的key
    key = '5uytoxQewcvIc1gn1PlNF0T2jbbOzRl'
    # 歌曲的页码地址
    base_url = 'https://5sing.kugou.com/yc/list?t=2&l=&s=&p={}'
    # 获取歌曲的下载地址
    get_download_music_url = 'https://5sservice.kugou.com/song/getsongurl'

    def get_page_html(self, pages):
        '''获取歌曲列表单页的HTML，解析提取歌曲名称和ID'''
        response = requests.get(self.base_url.format(pages), self.header)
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
            self.get_music_download_url(music_id)

    def get_sign(self, params):
        '''生成签名的方法'''
        plist = [f'{k}={v}' for k, v in params.items()]
        plist.insert(0, self.key)
        plist.append(self.key)
        pstr = ''.join(plist)
        # print(pstr)
        # 执行js代码生成签名
        js_code = open('../music_js/sign.js', 'r', encoding='utf-8').read()
        JS = execjs.compile(js_code)
        sign = JS.call('get_sign', pstr)
        # print(sign)
        # 将生成的签名加入参数中
        # params['signature'] = sign
        return sign

    def get_music_download_url(self, music_id):
        '''获取歌曲的下载地址'''
        params = {
            'appid': 2918,
            'clienttime': int(time.time() * 1000),  # 1718862043314,
            'clientver': 1000,
            'dfid': '11RUnX3K5HCU0LEGQB4WkqTO',
            'mid': 'fff50598ce9d2f56826fa2f984bdf2ac',
            'songid': music_id,
            'songtype': 'yc',
            'uuid': 'fff50598ce9d2f56826fa2f984bdf2ac',
            'version': '6.6.72',

        }
        params['signature'] = self.get_sign(params)
        # 通过requests发送请求获取歌曲下载的url
        response = requests.get(url=self.get_download_music_url, params=params)
        # print(response.json())
        result = response.json()
        # 提取歌曲的下载地址
        download_url = jsonpath(result, '$..lqurl')[0]
        # 歌曲下载地址
        song_Name = jsonpath(result, '$..songName')[0]
        # 歌手名称
        naem = jsonpath(result, '$..NN')[0]
        print('歌曲名：{}，歌曲下载地址：{}'.format(song_Name,download_url))
        self.download_music(download_url, song_Name, naem)

    def download_music(self, download_url, song_Name, naem):
        '''下载歌曲'''
        response = requests.get(url=download_url)
        if response.status_code == 200:

            with open(f'./download/{song_Name}.mp3', 'wb', ) as f:
                f.write(response.content)
                print(f'{song_Name}下载成功')
        else:
            print(f'{song_Name}下载失败')

    def mian(self, pagess, workers=1):
        '''爬虫程序入口'''
        # 通过线程池开启多线程爬取页面
        with ThreadPoolExecutor(max_workers=workers) as tp:
            for page in range(1, pagess + 1):
                tp.submit(self.get_page_html, page)


if __name__ == '__main__':
    ms = MusicSpider()
    ms.mian(pagess=50,workers=10)
