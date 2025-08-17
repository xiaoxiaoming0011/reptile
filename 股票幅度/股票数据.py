import requests

cookies = {
    'wzws_sessionid': 'oGb+uZ6BMTY0NTNkgDExNy4xODkuOC45NoJmYWI4NWY=',
}

headers = {
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    # 'Cookie': 'wzws_sessionid=oGb+uZ6BMTY0NTNkgDExNy4xODkuOC45NoJmYWI4NWY=',
    'Pragma': 'no-cache',
    'Referer': 'https://flk.npc.gov.cn/fl.html',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'sec-ch-ua': '"Google Chrome";v="129", "Not=A?Brand";v="8", "Chromium";v="129"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
}

params = {
    'page': '2',
    'type': 'flfg',
    'searchType': 'title;vague',
    'sortTr': 'f_bbrq_s;desc',
    'gbrqStart': '',
    'gbrqEnd': '',
    'sxrqStart': '',
    'sxrqEnd': '',
    'sort': 'true',
    'size': '10',
    '_': '1727969736982',
}

response = requests.get('https://flk.npc.gov.cn/api/', params=params, cookies=cookies, headers=headers)
print(response.text)