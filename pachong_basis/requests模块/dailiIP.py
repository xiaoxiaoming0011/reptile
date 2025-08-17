import requests
if __name__ == '__main__':
    url = 'https://www.baidu.com/s?wd=ip'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    }
    page_text = requests.get(url=url,headers=headers,proxies={"https":'114.231.8.62:8089'}).text

    with open('ip.html','w',encoding='utf-8') as fp:
        fp.write(page_text)
