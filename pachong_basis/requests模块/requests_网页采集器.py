import requests
#UA伪装：User-Agent
#要模拟浏览器进行访问，否则就是会被服务器端发现为爬虫，将会拒绝访问
#UA伪装:让爬虫对应的请求载体身份标识伪装成某一款浏览器
if __name__ == '__main__':
    url = 'https://sogou.com/web'
    # url = 'https://www.gzeic.com/index/'
#    url= 'https://www.gzeic.com/index/xywh.htm'
    #伪装成浏览器
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    #处理ulr携带的参数进行封装到字典
    kw = input('enter a word(输入一个词)：')
    param = {
        'query':kw
    }

    #对指定的url发起的请求对应的url是携带的参数，并且请求过程中处理了参数
    response =  requests.get(url=url,headers=headers,params=param)
    page_text = response.text
    fileName = kw+'.html'

    #保存
    with open(fileName,'w',encoding='utf-8') as fp:
        fp.write(page_text)

    print(fileName,'保存成功！！！！')