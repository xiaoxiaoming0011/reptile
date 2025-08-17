import requests
from lxml import etree
import os
import pandas as pd

# 获取音乐信息
url = 'https://music.163.com/discover/toplist?id=3778678'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}
response = requests.get(url, headers=headers)
html = etree.HTML(response.text)
music_list = html.xpath('//ul[@class="f-hide"]/li')



# 过滤非法字符函数
def sanitize_filename(filename):
    return "".join(c for c in filename if c.isalnum() or c in (' ', '.', '_')).rstrip()


# 遍历音乐列表
music_info = []
for music in music_list:
    music_name = music.xpath('./a/text()')[0]
    music_urls = music.xpath('./a/@href')[0]
    # 提取音乐ID
    ID = music_urls.split('=')[1]
    # 音乐链接
    music_url = f'https://music.163.com/#/song?id={ID}'
    # 构建下载地址
    download_url = f'https://music.163.com/song/media/outer/url?id={ID}.mp3'
    print(f'音乐名称：{music_name}，music_ID：{ID}，音乐链接：{music_url},下载地址：{download_url}')


    # 下载音乐
    music_response = requests.get(download_url)
    if music_response.status_code == 200:
        sanitized_name = sanitize_filename(music_name)
        with open(os.path.join('music_热歌榜', f"{sanitized_name}.mp3"), 'wb') as f:
            f.write(music_response.content)
        print(f"下载成功: {sanitized_name}.mp3")
    else:
        print(f"下载失败: {music_name}.mp3")

    music_info.append({'music_name': music_name, 'music_ID':ID,'music_url':music_url,'download_url': download_url})
print('长度：', len(music_list))

# 保存音乐信息到Excel文件
file_path = os.path.join('music_热歌榜', 'music_url_热歌榜.xlsx')
df = pd.DataFrame(music_info)
df.to_excel(file_path, index=False)
print(f"保存成功")
