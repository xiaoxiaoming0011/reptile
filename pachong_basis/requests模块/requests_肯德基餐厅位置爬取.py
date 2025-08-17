#http://www.kfc.com.cn/kfccda/index.aspx
import requests
if __name__ == '__main__':
    #1确定url  ?op=keyword
    post_url = 'http://www.kfc.com.cn/kfccda/ashx/GetStoreList.ashx?op=keyword'
    #2进行UA伪装
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    keyword = input('enter a word:')
    data = {
        'cname':'',
        'pid':'',
        'keyword': keyword,
        'pageIndex': '1',
        'pageSize': '10'
    }

    response = requests.post(url=post_url,data=data,headers=headers)
    page_text = response.text
    # print(page_text)

    fileName = keyword + '.html'

    # 保存
    with open(fileName, 'w', encoding='utf-8') as fp:
        fp.write(page_text)

    print(fileName, '保存成功！！！！')