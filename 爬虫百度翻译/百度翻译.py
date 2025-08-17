'''百度翻译'''
import requests

url = 'https://fanyi.baidu.com/sug'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 Edg/121.0.1631.0',
    'Referer': 'https://fanyi.baidu.com/',
}
datas = input('请输入要翻译的内容：')
data = {
'kw': datas
}

response = requests.post(url=url, headers=headers, data=data)
print(response.json())

