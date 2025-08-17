import requests

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.71 Safari/537.36"
}
urls = [
    'https://email.163.com/',
    'https://www.bing.com/',
    'https://mail.google.com/mail/u/0/#inbox'
]

def get_content(url):
    print('正在爬取：',url)
    response = requests.get(url=url,headers=headers)
    if response.status_code == 200 :
        return response.content

def parse_content(content):
    print('响应数据的长度为：',len(content))

for url in urls:
    content = get_content(url)
    parse_content(content)