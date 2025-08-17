import requests
import json
if __name__ == '__main__':
    url = 'https://movie.douban.com/j/chart/top_list'
    param = {
       'type': '24',
        'interval_id': '100:90',
        'action':'',
        'start': '0',#从这个库中的第几部电影去取
        'limit': '20'#一次取出来的个数
    }
    #UA的伪装
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    response = requests.get(url=url,headers=headers,params=param)
    list_data = response.json()
    #存储
    fp = open('./douban.json','w',encoding='utf-8')
    json.dump(list_data,fp=fp,ensure_ascii=False)
    print('over!!!')

