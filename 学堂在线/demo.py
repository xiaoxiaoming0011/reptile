import requests
import json


headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh",
    "app-name": "xtzx",
    "content-type": "application/json",
    "django-language": "zh",
    "origin": "https://www.xuetangx.com",
    "priority": "u=1, i",
    "referer": "https://www.xuetangx.com/search?query=&org=&classify=&type=&status=&page=1",
    "sec-ch-ua": "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "terminal-type": "web",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
    "x-client": "web",
    "xtbz": "xt"
}

url = "https://www.xuetangx.com/api/v1/lms/get_product_list/"
params = {
    "page": "1"
}
data = {
    "query": "",
    "chief_org": [],
    "classify": [],
    "selling_type": [],
    "status": [],
    "appid": 10000
}
data = json.dumps(data, separators=(',', ':'))
response = requests.post(url, headers=headers, params=params, data=data)

result = response.json()
print(result)

#保存
with open('data.json', 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=4)