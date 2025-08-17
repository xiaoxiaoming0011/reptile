import requests
from hashlib import md5

headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Connection": "keep-alive",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": "https://bbs.pku.edu.cn",
    "Referer": "https://bbs.pku.edu.cn/v2/home.php",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": "\"Not/A)Brand\";v=\"8\", \"Chromium\";v=\"126\", \"Google Chrome\";v=\"126\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
cookies = {
    "skey": "4009db9d3563b5ff",
    "uid": "15265"
}
url = "https://bbs.pku.edu.cn/v2/ajax/login.php"

import time

time_str = str(int(time.time() * 1000))

username = 'maset'
password = '123456'
or_data = password + username + time_str+password
md = md5()
md.update(or_data.encode())
t = md.hexdigest()
print(t)

data = {
    "username": username,
    "password": password,
    "keepalive": "1",
    "time": time_str,
    "t": t
}
response = requests.post(url, headers=headers, cookies=cookies, data=data)

print(response.json())
print(response)
