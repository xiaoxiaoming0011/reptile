'''有道翻译爬虫'''
import requests
import json
import hashlib
import random
import time


def youdao_translate(word):
    '''有道翻译'''
    url = 'http://fanyi.youdao.com/translate_o?smartresult=dict&smartresult=rule'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.149 Safari/537.36',
        'Referer': 'http://fanyi.youdao.com/',
        'Cookie': 'OUTFOX_SEARCH_USER_ID_NCOO=896570932.69376; OUTFOX_SEARCH_USER_ID="896570932@10.108.160.18"; JSESSIONID=aaaj3xZwXN2rL5g4w4h2w; ___rl__test__cookies=1589299795326',
    }
    # 生成salt
    salt = str(int(time.time() * 1000)) + str(random.randint(0, 9))
    # print(salt)
    # 生成sign
    sign = 'fanyideskweb' + word + salt + 'Y2FYu%TNSbMCxc3t2u^XT'
    sign = hashlib.md5(sign.encode()).hexdigest()
    # print(sign)
    # 生成formdata
    formdata = {
        'from': 'AUTO',
        'to': 'AUTO',
        'smartresult': 'dict',
        'client': 'fanyideskweb',
        'salt': salt,
        'sign': sign,
        'doctype': 'json',
        'version': '2.1',
        'keyfrom': 'fanyi.web',
        'action': 'FY_BY_REALTlME',
        'i': word,
    }

    # 发送请求
    response = requests.post(url, headers=headers, data=formdata)
    # 解析响应
    result = json.loads(response.text)['translateResult'][0][0]['tgt']
    print(json.loads(response.text))
    return result


if __name__ == '__main__':
    word = input('请输入要翻译的单词：')
    print(youdao_translate(word))
    print('翻译完成！')
