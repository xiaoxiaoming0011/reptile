import requests
from fontTools.ttLib import TTFont
import html
import re
import os
import warnings

warnings.filterwarnings("ignore", message="2 extra bytes in post.stringData array")


def fetch_json_data(showDate_):
    """
    发送请求获取猫眼实时票房的JSON数据。
    参数:
        showDate_ (str): 查询日期，格式为YYYYMMDD。 比如 showDate="20250312"
    返回:
        dict: 返回的JSON数据。
    """
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7",
        "Cache-Control": "no-cache",
        "Connection": "keep-alive",
        "Referer": "https://piaofang.maoyan.com/dashboard",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36",
    }
    url = "https://piaofang.maoyan.com/dashboard-ajax"
    params = {
        "showDate": showDate_,
        "orderType": "0",
        "uuid": "191a1418cebc8-099b06863d1e18-26001151-144000-191a1418cebc8",
        "timeStamp": "1741682694759",
        "User-Agent": "TW9aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzEzMy4wLjAuMCBTYWZhcmkvNTM3LjM2",
        "index": "23",
        "channelId": "40009",
        "sVersion": "2",
        "signKey": "d001a3899eccaa8ef3ae0f123c074516",
        "WuKongReady": "h5"
    }
    response = requests.get(url, headers=headers, params=params)
    json_data = response.json()
    return json_data


def decode_data(font_url, encoded_box_office, save_path="font.woff"):
    """
    破解加密字体函数
    参数:
        font_url (str): 字体文件的URL。
        encoded_box_office (str): 加密的字体
        save_path (str): 字体文件保存路径，默认为当前目录下的font.woff。
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(font_url, headers=headers, stream=True)
    with open(save_path, 'wb') as f:
        f.write(response.content)

    '''字体解密'''
    base_font = TTFont(save_path)  # 读取字体文件
    map_list = base_font.getBestCmap()  # 字体文件映射规则

    # 手动构建规则
    glyph_to_number = {
        'uniF726': '0', 'uniF66D': '0', 'uniF7B3': '0', 'uniEBA2': '0', 'uniEA6F': '0',
        'uniF85E': '1', 'uniE6D5': '1', 'uniEDBA': '1', 'uniED8F': '1', 'uniED30': '1',
        'uniE99C': '2', 'uniEC68': '2', 'uniF0F0': '2', 'uniE886': '2', 'uniE3EC': '2',
        'uniE8D7': '3', 'uniF615': '3', 'uniE85F': '3', 'uniE583': '3', 'uniF11C': '3',
        'uniE8EE': '4', 'uniEAB3': '4', 'uniEFE9': '4', 'uniF16B': '4', 'uniF7D2': '4',
        'uniECDC': '5', 'uniEF74': '5', 'uniED4F': '5', 'uniE83D': '5', 'uniF3E8': '5',
        'uniF7FF': '6', 'uniE5AC': '6', 'uniF70E': '6', 'uniF23F': '6', 'uniEA60': '6',
        'uniEB92': '7', 'uniE317': '7', 'uniE916': '7', 'uniE132': '7', 'uniE3DF': '7',
        'uniF1FC': '8', 'uniE1B7': '8', 'uniE83F': '8', 'uniF05A': '8', 'uniEF28': '8',
        'uniE9EA': '9', 'uniE274': '9', 'uniED98': '9', 'uniEC4B': '9', 'uniEB19': '9',
    }

    unicode_string = html.unescape(encoded_box_office)  # 转unicode
    decoded_box_office = ''
    for char in unicode_string:
        uni_num = ord(char)
        decoded_box_office += glyph_to_number.get(map_list.get(uni_num), char)

    return decoded_box_office


def parsel_data(showDate_):
    """
    解析猫眼票房数据，并使用字体映射规则解码加密的数字。

    参数:
        showDate_ (str): 查询日期，格式为YYYYMMDD。 比如 showDate="20250312"
    """
    json_data = fetch_json_data(showDate_)

    '''提取字体链接'''
    fontStyle = json_data['fontStyle']
    pattern = r'embedded-opentype.*url\(\"(.*?)\.woff\"\)'
    match = re.search(pattern, fontStyle)
    result = match.group(1) + ".woff"
    font_url = 'https:' + result

    for data in json_data['movieList']['data']['list']:
        movie_name = data['movieInfo']['movieName']  # 影片名称
        encoded_box_office = data['boxSplitUnit']['num']  # 加密的票房数字

        decoded_box_office = decode_data(font_url, encoded_box_office)  # 解码票房数字

        box_office = decoded_box_office + data['boxSplitUnit']['unit']  # 综合票房
        box_office_rate = data['boxRate']  # 票房占比
        show_count = data['showCount']  # 排片场次
        show_count_rate = data['showCountRate']  # 排片占比
        avg_show_view = data['avgShowView']  # 场均人次
        avg_seat_view = data['avgSeatView']  # 上座率

        movie_data = {
            '影片': movie_name,
            '综合票房': box_office,
            '票房占比': box_office_rate,
            '排片场次': show_count,
            '排片占比': show_count_rate,
            '场均人次': avg_show_view,
            '上座率': avg_seat_view,
        }
        print(movie_data)


if __name__ == '__main__':
    parsel_data(showDate_='20250312')