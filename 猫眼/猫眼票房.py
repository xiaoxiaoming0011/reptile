import requests
import re

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
}
cookies = {
    "_lxsdk_cuid": "195cc7b8388c8-06756dd7d6bebc-26011d51-1fa400-195cc7b8388c8",
    "uuid": "195cc7b8388c8-06756dd7d6bebc-26011d51-1fa400-195cc7b8388c8",
    "_lxsdk": "195cc7b8388c8-06756dd7d6bebc-26011d51-1fa400-195cc7b8388c8",
    "_lx_utm": "utm_source%3Dbing%26utm_medium%3Dorganic",
    "_lxsdk_s": "197a114bf84-031-55a-6bf%7C%7C1199"
}
url = "https://piaofang.maoyan.com/dashboard-ajax/movie"
params = {
    "movieId": "1486817",
    "orderType": "0",
    "uuid": "195cc7b8388c8-06756dd7d6bebc-26011d51-1fa400-195cc7b8388c8",
    "timeStamp": "1750755362059",
    "User-Agent": "TW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzEzNy4wLjAuMCBTYWZhcmkvNTM3LjM2",
    "index": "226",
    "channelId": "40009",
    "sVersion": "2",
    "signKey": "482908b52ba1eeb3972ece1bb5e33231",
    "WuKongReady": "h5"
}
response = requests.get(url, headers=headers, cookies=cookies, params=params)

# print(response.text)
# print(response.json())

# 解析JSON数据
json_data = response.json()
fontStyle = json_data['fontStyle']  # 字体样式

font_url = 'https:' + re.findall(r'url\("(.*?)"\)', fontStyle)[-1]  # 正则表达式提取url
print(font_url)
# 下载字体文件
font_response = requests.get(font_url).content
# 保存字体文件
with open('font.woff', 'wb') as f:
    f.write(font_response)


movieList = json_data['movieList']['list']
# print(movieList)
for list in movieList:
    movieName = list['movieInfo']['movieName']  # 获取电影名称
    releaseInfo = list['movieInfo']['releaseInfo']  # 上映时间
    boxRate = list['boxRate']  # 票房占比
    avgShowView = list['avgShowView']  # 平均人均场次
    avgSeatView = list['avgSeatView']  # 上座率
    showCountRate = list['showCountRate']  # 排片占比
    splitBoxRate = list['splitBoxRate']  # 分账票房占比
    sumBoxDesc = list['sumBoxDesc']  # 总票房
    sumSplitBoxDesc = list['sumSplitBoxDesc']  # 当天票房
    showCount = list['showCount']  # 当天排片场次
    splitBoxSplitUnit = list['splitBoxSplitUnit']  # 分账票房占比单位
