#破解百度翻译
# -post请求(携带了参数)
# -响应数据是一组json数据
import json

import requests
if __name__ == '__main__':
    #1确定url
    post_url = 'https://fanyi.baidu.com/sug'
    #2进行UA伪装
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    #3post请求参数处理(同get请求一致)
    word = input('enter a word:')
    data ={
        'kw':word
    }
    #4请求发送
    response = requests.post(url=post_url,data=data,headers=headers)
    #5获取响应数据,json()方法返回的是obj (如果确认响应数据是json类型的，才可以使用json()
    dic_obj =response.json()
    # print(dic_obj)
    for item in dic_obj['data']:
        print(item['k'],':',item['v'])

    # #持久化储存
    # fileName = word+'.json'
    # fp = open(fileName,'w',encoding='utf-8')
    # json.dump(dic_obj,fp=fp,ensure_ascii=False)
    # print('over!!!')
