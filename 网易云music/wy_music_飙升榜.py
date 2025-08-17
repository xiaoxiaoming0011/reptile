import requests
from lxml import etree

import pandas as pd
import os
''''热歌榜'''
# 设置请求头
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Referer': 'https://music.163.com/',
    'Host': '网易云music.163.com'
}
mucsic_list = []
# 目标URL
url = 'https://music.163.com/discover/toplist?id=19723756'

# 发起请求
response = requests.get(url, headers=headers)
html_content = response.text

# 解析HTML
html = etree.HTML(html_content)
print(html_content)
song_list = html.xpath('//ul[@class="f-hide"]/li/a')

# 提取歌曲信息
for song in song_list:
    song_name = song.text
    song_link = song.get('href')
    ID = song_link.split('=')[1]
    music_url = f'https://music.163.com/#/song?id={ID}'
    download_url = f"http://music.163.com/song/media/outer/url?id={ID}.mp3"
    print(f"歌曲名: {song_name}, ID:{ID},链接: https://music.163.com{song_link}, 下载地址：http://music.163.com/song/media/outer/url?id={ID}.mp3",len(song_list))
    mucsic_list.append({'music_name': song_name, 'music_ID':ID,'music_url':music_url,'download_url': download_url})

    # 下载歌曲
    music_response = requests.get(download_url)
    if music_response.status_code == 200:
        with open(os.path.join("music_飙升榜", f"{song_name}.mp3"), 'wb') as f:
            f.write(music_response.content)
        print(f"下载成功: {song_name}.mp3")
    else:
        print(f"下载失败: {song_name}.mp3")

# 将歌曲信息保存到Excel文件
file_path = os.path.join("music_data", "music_url_飙升榜.xlsx")
df = pd.DataFrame(mucsic_list)
df.to_excel(file_path, index=False)










