import requests
import json
import pandas as pd
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",

}
cookies = {
    "UOR": "cn.bing.com,d.weibo.com,cn.bing.com",
    "SINAGLOBAL": "4054626409352.7197.1750834666822",
    "SCF": "AqFIFP638AH84DMhjla69yD3AQZ9Quc3uIKlg3dXjtmpI-hOL1XscOXRaP_FIpKkSV5EhkUf94x6zV0ktQoPfQ8.",
    "SUBP": "0033WrSXqPxfM72wWs9jqgMF55529P9D9W54oagQj1M596WzkjEKIHUe5JpVF02ReonRSKB71KMX",
    "SUB": "_2AkMfAru-dcPxrAVRnfoRz2ria4xH-jys19JIAn7uJhMyAxh87kpVqSVutBF-XG8i2nHDm87HXSwqxl5dnOLBFVtM",
    "WBPSESS": "Dt2hbAUaXfkVprjyrAZT_PsyVdGJOv1aNGD-XgI9iD4xQuoZW1aoLIot3Wmzrv4kS9uU-A6pnOxiUfAZwI8qdOnwwtB7Skc-2oSOyy5CEoh_xX8ZyOOBo7PK8XxHLqYbkQ57JT9T6_-TuYohEKgdEQ==",
    "_s_tentry": "-",
    "Apache": "3265180058127.4526.1751022060957",
    "ULV": "1751022061025:2:2:2:3265180058127.4526.1751022060957:1750834666848"
}
date = []

def GetContent(max_id_str):


    url = "https://weibo.com/ajax/feed/hottimeline"


    params = {
        "refresh": "2",
        "group_id": "102803600343",
        "containerid": "102803_ctg1_600343_-_ctg1_600343",
        "extparam": "discover|new_feed",
        "max_id": max_id_str,
        "count": "20"
    }
    # 5182223718028733_-__-__-_2
    # 5182223716193619_-__-__-_3
    # 5182223713307879_-__-__-_4

    '''获取数据'''
    response = requests.get(url, headers=headers, cookies=cookies, params=params)

    json_data = response.json()


    '''解析数据'''



    # 字典取值，提取评论信息所在列表
    data_list = json_data["statuses"]
    # print(data_list)

    #提取性别信息


    #for循环遍历，提取列表里的元素
    for index in data_list:
        sex = index.get('user', {}).get('gender')  # 如果缺少键，返回 None
        if sex == 'f':
            gender = '女'
        elif sex == 'm':
            gender = '男'
        else:
            gender = '未知'
        # print(index)
        #提取具体是的数据内容，保存字典中
        pic_ids = index.get('pic_ids', [])  # 安全获取，避免 KeyError

        # 生成完整图片 URL 列表
        image_urls = [
            f"https://wx4.sinaimg.cn/wap180/{pic_id}.jpg"
            # 格式如: https://wx1.sinaimg.cn/large/89680586gy1i2u53ln4ilj20u0192gy2.jpg

            for pic_id in pic_ids
        ]
        dit = {
            '昵称': index['user']['screen_name'],
            '头像':index['user']['profile_image_url'],
            '地区': index.get('region_name', '未知').replace('来自',''),
            '发布内容': index.get('text_raw', '没有内容'),
            #'性别': gender if gender else '未知',  # 假设gender是已定义的变量，检查是否为空
            '性别': gender ,
            '图片地址': image_urls,
            '评论数':index['user']['status_total_counter']['comment_cnt'],
            '转贴':index['user']['status_total_counter']['repost_cnt'],
            '喜欢':index['user']['status_total_counter']['like_cnt'],
            '总计CNT':index['user']['status_total_counter']['total_cnt']

        }
        date.append(dit)

        print(dit)

    #获取下一页参数
    max_id_str = json_data['max_id_str']
    return max_id_str
max_id_str = ''
for page in range(1, 11):
    print(f"正在采集{page}页")
    max_id_str = GetContent(max_id_str = max_id_str)




'''保存数据'''
df = pd.DataFrame(date)
df.to_excel('微博数据.xlsx',index=False)



