import requests
import os
import pandas as pd


def get_baidu_gushi():
    cookies = {
        'BAIDUID_BFESS': 'F5F8F58D22AA6FA18E698C03AB5C46B4:FG=1',
        'newlogin': '1',
        'ab_sr': '1.0.1_NWI2MTQ1MzMwMTk1NDhhYjY1YTMwZGJiYzNmYTQ5YjI0Y2UwNzA4MjA4OTNlOTFmNjM1YWU3NmM4Y2FhNzcwMmVlZWRjYWQzNGE1YzcxN2NmNzcwZWZlZDQ3YmY3NTJiOGI2NzdjYzY0ZTBmZmQxYmQ1NTZjNDg1Y2ExZGJiMDk0YzcyODQ5ZjdiNjQ5YjkxYzZjZTM4ZTQwMzhiYjBmZA==',
    }

    headers = {
        'accept': 'application/vnd.finance-web.v1+json',
        'accept-language': 'zh-CN,zh;q=0.9',
        'acs-token': '1720537450332_1720599810580_JAzO+3tBVEw4LIYiiKZsfAV2JvAOOh5ihi/Pkw/exw7OKPdjeCOs0QMZ3L7CRFhAQxjXxP010F6sSWls0m0HDvu+Qr3KEFKecuhjlOrQR1BIFudwKCi1XgUWxn0Ncu/Nal6L/ME/4sSYwZq7HzZUJS3OGO6RY7LCztIoSfPcFYU6wjiZOyoVNsasLW92nimssrhR6l1mMgGlfx1cpjbXXIhbJX8EKQfWK8gBW9scv/U3LyH5iSPILoFvhh1bu9x+ZV9Vh4KmlG/BgS4Ekzt9+cE5zu2km8iQfXHZ+4JaH+5ZTJ+PH+lytXvgtMfciSXbDShQ6U4ebRB4Lbsx9v9d5H9LGnkLpU84U7f7j9/rZupZxsmVCacfTjC0/zG+/wbUC6ppdVPcsoIBUjrbd07jYPI1b1UDjqIApicVzGu4UeyIYerZ2zkmgxglbDrQ5LmE',
        'origin': 'https://gushitong.baidu.com',
        'priority': 'u=1, i',
        'referer': 'https://gushitong.baidu.com/',
        'sec-ch-ua': '"Not/A)Brand";v="8", "Chromium";v="126", "Google Chrome";v="126"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
    }

    params = {
        'tn': 'wisexmlnew',
        'dsp': 'iphone',
        'product': 'search',
        'day': '20240710',
        'hour': '16',
        'pn': '0',
        'rn': '100',
        'market': 'all',
        'type': 'hour',
        'finClientType': 'pc',
    }

    url = 'https://finance.pae.baidu.com/selfselect/listsugrecomm'
    response = requests.get(url, params=params, cookies=cookies, headers=headers)

    result = response.json()
    # print(result)
    '''获取字典里的内容'''
    data_list = []
    result_dict = result['Result']
    # print(result_dict)
    header = result_dict['header']
    print(header)
    body = result_dict['body']
    # print(body)
    for item in body:
        stock_name = item[0]
        quote_change = item[1]
        heat = item[2]
        stock = item[3]
        suname = item[4]
        scdm = item[5]
        bkdm = item[6]
        pmbh = item[7]

        data_list.append({
            '股票名称': stock_name,
            '涨跌幅': quote_change,
            '综合热度': heat,
            '所属板块名称': stock,
            '市场代码': suname,
            '所属板块代码': scdm,
            '排名变化': bkdm,
            '是否连续上榜': pmbh
        })
    print(data_list)
    return data_list


def save_data(data_list):
    file_path = os.path.join('data', '百度故事通.xlsx')
    df = pd.DataFrame(data_list)
    df.to_excel(file_path, index=False)
    print('保存成功')


if __name__ == '__main__':
    # get_baidu_gushi()
    save_data(get_baidu_gushi())

    # 检查是否有 'Result' 键并且它是一个字典
    # if 'Result' in result and isinstance(result['Result'], dict):
    #     header = result['Result'].get('header', [])
    #     body = result['Result'].get('body', [])
    #
    #     if header:
    #         print(header)
    #
    #     for item in body:
    #         if len(item) >= len(header):
    #             for i in range(len(header)):
    #                 print(f"{header[i]}: {item[i]}")
    #         print()
    # else:
    #     print(f"请求失败，状态码：{response.status_code}")
