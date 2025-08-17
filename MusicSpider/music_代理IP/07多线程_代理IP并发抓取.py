import re
import time
from random import choice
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
    ip_url1 = 'http://api.tianqiip.com/getip?secret=qyb2nhsd4oqpppq3&num=10&type=json&port=1&time=5&mr=1&sign=5fdfe76d5659ffd93a7210ed9b956cb5'
    ip_url = 'http://api.tianqiip.com/getip?secret=qyb2nhsd4oqpppq3&num=1&type=json&port=1&time=3&mr=1&sign=5fdfe76d5659ffd93a7210ed9b956cb5'
    cookie_list = [
        {'Cookie':'bd_vid=; __root_domain_v=.tianqiip.com; _qddaz=QD.725018764699705; lastSE=baidu; area=; default=10; timeType=0; TQ-TOKEN=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ1c2VyTmFtZSI6IjE1MTg1NzE4NDA0IiwiZXhwIjoxNzE4OTU4Mzc1LCJ1c2VySWQiOjM1NzM5MCwiYnJhbmQiOjIsInBsYXRmb3JtIjozMH0.qGT0LkAVj9BMBWZ11IvlyYRprW7tSRksMwWv8gVeo9I; USER={"id":357390,"balance":4950}; ipType=10; fixedSwitch='},
        {'Cookie':'SESSION_COOKIE=46'},
        {'Cookie':'PHPSESSID=ego3khfv55b7h4tmh1gl5cjsg0; https://cdn.wlcdn99.com:777/bf824fcb/index.m3u8=5128.500643;'}
    ]
    def __init__(self):
        '''初始方法'''
        # 构建代理IP
        self.proxies_list = []
        self.get_proxies_ip()

    def get_proxies_ip(self):
        '''发送请求获取代理IP'''
        response = requests.get(url=self.ip_url)
        response_data = response.json()
        print('代理IP响应数据:', response_data)  # 调试信息
        if response_data.get('code') == 1000:
            print('代理IP获取成功:', response_data)
            ips = response_data['data']
            for item in ips:
                proxies = {
                    "http": f"http://{item['ip']}:{item['port']}"
                }
                self.proxies_list.append(proxies)
        else:
            # 将当前公网IP加入白名单
            if 'msg' in response_data:
                ip = re.search(r'\((.+?)\)', response_data['msg']).group(1)
                url = 'http://api.tianqiip.com/white/add?key=15185718404&brand=2&sign=5fdfe76d5659ffd93a7210ed9b956cb5&ip={}'
                requests.get(url=url.format(ip))
                print('添加IP到白名单：', response_data)
                self.get_proxies_ip()
            else:
                print('获取代理IP失败，未找到msg信息：', response_data)

    def get_page_html(self, pages):
        '''获取歌曲列表单页的HTML，解析提取歌曲名称和ID'''
        # 随机获取一个代理
        proxies = choice(self.proxies_list)
        response = requests.get(self.base_url.format(pages), headers=self.header, proxies=proxies)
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
            self.get_music_download_url(music_id, proxies)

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

    def get_music_download_url(self, music_id, proxies):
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
        response = requests.get(url=self.get_download_music_url, params=params, proxies=proxies)
        # print(response.json())
        result = response.json()
        # 提取歌曲的下载地址
        download_url = jsonpath(result, '$..lqurl')[0]
        # 歌曲下载地址
        song_Name = jsonpath(result, '$..songName')[0]
        # 歌手名称
        naem = jsonpath(result, '$..NN')[0]
        print('歌曲名：{}，歌曲下载地址：{}'.format(song_Name,download_url))
        self.download_music(download_url, song_Name, naem, proxies)

    def download_music(self, download_url, song_Name, naem, proxies):
        '''下载歌曲'''
        response = requests.get(url=download_url, proxies=proxies)
        print(response.status_code)
        if response.status_code == 200:
            with open(f'./download/{song_Name}.mp3', 'wb') as f:
                f.write(response.content)
                print(f'{song_Name}下载成功')
        else:
            print(f'{song_Name}下载失败')

    def main(self, pagess, workers=1):
        '''爬虫程序入口'''
        # 通过线程池开启多线程爬取页面
        with ThreadPoolExecutor(max_workers=workers) as tp:
            for page in range(1, pagess + 1):
                tp.submit(self.get_page_html, page)


if __name__ == '__main__':
    ms = MusicSpider()
    ms.main(pagess=1, workers=1)
