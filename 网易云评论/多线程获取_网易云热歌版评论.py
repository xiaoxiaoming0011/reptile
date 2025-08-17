import time
from datetime import datetime
import requests
import execjs
import pandas as pd

# 用于存储所有采集到的评论数据
data = []

def GetContent(pageNo, cursor):
    '''获取指定页码的评论内容，并返回下一页的cursor和本页评论数据'''
    # 读取本地JS加密代码
    js_file = open('code_c.js', encoding='utf-8').read()
    # 编译JS代码，便于后续调用加密函数
    js_code = execjs.compile(js_file)

    # 调用JS函数，生成请求所需的加密参数
    result = js_code.call('GetData', pageNo, cursor)

    # 评论接口URL
    url = "https://music.163.com/weapi/comment/resource/comments/get"
    # 请求头，模拟浏览器访问
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
    }
    # 请求参数
    params = {
        "csrf_token": ""
    }
    # POST数据，包含加密参数
    data_post = {
        "params": result['encText'],
        "encSecKey": result['encSecKey']
    }
    # 发送POST请求获取评论数据
    response = requests.post(url, headers=headers, params=params, data=data_post)
    json_data = response.json()
    # 提取评论列表
    comments = json_data["data"]["comments"]
    page_comments = []
    for index in comments:
        # 格式化评论时间
        date = datetime.fromtimestamp(index["time"] / 1000).strftime("%Y-%m-%d %H:%M:%S")
        # 整理每条评论的数据
        dit = {
            "用户": index["user"]["nickname"],
            "用户ID": index["user"]["userId"],
            "用户头像": index["user"]["avatarUrl"],
            "位置": index["ipLocation"]["location"],
            "评论时间": date,
            "评论内容": index["content"],
            "点赞数": index["likedCount"],
            "回复数": index["replyCount"]
        }
        page_comments.append(dit)
        print(dit)  # 打印每条评论

    # 获取下一页的cursor，用于翻页
    cursor = json_data["data"]["cursor"]
    return cursor, page_comments

# 初始cursor，可根据实际情况调整
cursor = 1750227106965

# 循环采集前20页评论
for pageNo in range(1, 21):
    print(f'------------正在采集{pageNo}页的数据内容...------------')
    cursor, page_comments = GetContent(pageNo, cursor)
    data.extend(page_comments)  # 累加每页评论数据

# 保存所有评论数据到Excel文件
df = pd.DataFrame(data)
df.to_excel('网易云热歌评论.xlsx', index=False)