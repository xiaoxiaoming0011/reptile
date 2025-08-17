import time
from datetime import datetime
import requests
import execjs
import pandas as pd

'''
window.asrsea(JSON.stringify(i5n), bve0x(["流泪", "强"]), bve0x(BS1x.md), bve0x(["爱心", "女孩", "惊恐", "大笑"]));

rid: 'A_PL_0_19723756', threadId: 'A_PL_0_19723756', pageNo: '2', pageSize: '20', cursor: '1750175536435',}
i5n = {
    rid: 'A_PL_0_19723756',
    threadId: 'A_PL_0_19723756',
    pageNo: '2',
    pageSize: '20',
    cursor: '1750175536435',
}

i5n = {
    rid: 'A_PL_0_19723756',
    threadId: 'A_PL_0_19723756',
    pageNo: '3',
    pageSize: '20',
    cursor: '1749867801618',
    …
}

bve0x(["流泪", "强"])
'010001'

bve0x(["流泪", "强"])
'010001'

bve0x(BS1x.md)
'00e0b509f6259df8642dbc35662901477df22677ec152b5ff68ace615bb7b725152b3ab17a876aea8a5aa76d2e417629ec4ee341f56135fccf695280104e0312ecbda92557c93870114af6c9d05c4f7f0c3685b7a46bee255932575cce10b424d813cfe4875d3e82047b97ddef52741d546b8e289dc6935b3ece0462db0a22b8e7'
bve0x(BS1x.md)
'00e0b509f6259df8642dbc35662901477df22677ec152b5ff68ace615bb7b725152b3ab17a876aea8a5aa76d2e417629ec4ee341f56135fccf695280104e0312ecbda92557c93870114af6c9d05c4f7f0c3685b7a46bee255932575cce10b424d813cfe4875d3e82047b97ddef52741d546b8e289dc6935b3ece0462db0a22b8e7'
bve0x(["爱心", "女孩", "惊恐", "大笑"])
'0CoJUm6Qyw8W8jud'
bve0x(["爱心", "女孩", "惊恐", "大笑"])
'0CoJUm6Qyw8W8jud'
!function() {
    function a(a) {
        var d, e, b = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", c = "";
        for (d = 0; a > d; d += 1)
            e = Math.random() * b.length,
            e = Math.floor(e),
            c += b.charAt(e);
        return c
    }
    function b(a, b) {
        var c = CryptoJS.enc.Utf8.parse(b)
          , d = CryptoJS.enc.Utf8.parse("0102030405060708")
          , e = CryptoJS.enc.Utf8.parse(a)
          , f = CryptoJS.AES.encrypt(e, c, {
            iv: d,
            mode: CryptoJS.mode.CBC
        });
        return f.toString()
    }
    function c(a, b, c) {
        var d, e;
        return setMaxDigits(131),
        d = new RSAKeyPair(b,"",c),
        e = encryptedString(d, a)
    }
    function d(d, e, f, g) {
        var h = {}
          , i = a(16);
        return h.encText = b(d, g),
        h.encText = b(h.encText, i),
        h.encSecKey = c(i, e, f),
        h
    }
    function e(a, b, d, e) {
        var f = {};
        return f.encText = c(a + e, b, d),
        f
    }
    window.asrsea = d,
    window.ecnonasr = e
}();
'''

data = []


# cookies = {
#     "NMTID": "00OMmF2zZTc9ljDKEgqt96Sueh3jGEAAAGVDK940w",
#     "_iuqxldmzr_": "32",
#     "WEVNSM": "1.0.0",
#     "WNMCID": "jsngbg.1739674613034.01.0",
#     "sDeviceId": "YD-nIAdiN5CE1JBUwABFVOHJxXh3PrBlQOQ",
#     "ntes_utid": "tid._.ebQDtrCurntEVkFRURKXZwT03LrRwQI%252F._.0",
#     "WM_TID": "Lc4PV%2BxgbTpEUAFEAAPWNlSwia6VX8wl",
#     "__snaker__id": "lxmJjlOEhO7VSImj",
#     "NTES_P_UTID": "Jp7FMIs50LfuUr4L1tegMFMq5xw8M6z1|1750391874",
#     "P_INFO": "xiaoxiaoming752@163.com|1750391874|0|mail163|00&99|guz&1747658415&mail163#guz&520100#10#0#0|&0||xiaoxiaoming752@163.com",
#     "WM_NI": "xjQUoiMKX5ODvxyuKyrWYQSAAZ3pmSJIFpMfchsiVRAG1GYg9Xk%2FDi5xQsL2EwlzODqd3sJyzKDWFPWz53f2xhZqDKa2gyy%2BMFfxcCGTUVAcLGjPn7lNVFFBwOO%2FDD%2FzQ28%3D",
#     "WM_NIKE": "9ca17ae2e6ffcda170e2e6ee85d0618faf8bd9e143a59a8ab3c85a829b8bb0d66bb193ac99b8608b97a3aab12af0fea7c3b92abcb69fb6ee638f9598d6ce50b6a8b796ca73b28997b2d24b8386fd91f0598a978a91d06ea1b8bd8ad55a8399ffa8dc6dfb88a5d0c763f7a89f94cf3a87a9a49bce50b3bcfd94c973ba958cb8c55c95a6fbd4e53abcb89692c741a3eea99afc218f9aaa99e249858c9bb7c4699099a6b1ed3db0929aa7c54ab59181d0c750eda69fd3bb37e2a3",
#     "JSESSIONID-WYYY": "bV3Cji%2Bqx%2BlM5aKtuSP40z%2FbFKaq8a%2F5k5%2FUEIsaU%2FNBMix5Q8gFh3IDTPjAuzS0QcOiE4EqG6z3SaoNZRpikCD6%2B%2BY82HMhTy973dCZbPfcmc9nPX0Gc5hTzWFC%2FQpwpgpSUGhJcjRCuTn8lANp0x%2Bk3mHBKTOUq9dHSU9%5CWAl%5CKyh0%3A1750514709253"
# }
# times = int((time.time())*1000)
# print(times)
# 1750175536435
# 1750598296856
def GetContent(pageNo, cursor):
    '''获取加密参数'''
    # 读取js代码
    js_file = open('code_c.js', encoding='utf-8').read()
    # 编译js代码文件
    js_code = execjs.compile(js_file)

    # 调用js函数获取加密参数
    # pageNo = 2  #页码
    # cursor = int(time.time()*1000)  # 获取当前时间戳，单位为毫秒
    result = js_code.call('GetData', pageNo, cursor)
    # print(result)
    # exit()
    # https://music.163.com/weapi/comment/resource/comments/get?csrf_token=
    url = "https://music.163.com/weapi/comment/resource/comments/get"
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
    }
    params = {
        "csrf_token": ""
    }
    data = {
        "params": result['encText'],
        "encSecKey": result['encSecKey']
    }
    response = requests.post(url, headers=headers, params=params, data=data)
    json_data = response.json()
    comments = json_data["data"]["comments"]
    page_comments = []
    for index in comments:
        date = datetime.fromtimestamp(index["time"] / 1000).strftime("%Y-%m-%d %H:%M:%S")
        dit = {
            "用户": index["user"]["nickname"],
            "用户ID": index["user"]["userId"],
            "用户头像": index["user"]["avatarUrl"],
            "位置": index["ipLocation"]["location"],
            "评论时间": date,
            "评论内容": index["content"],
            "点赞数": index["likedCount"],
            "回复数": index["replyCount"]
        }
        page_comments.append(dit)
        print(dit)

    # 获取下一页的cursor
    cursor = json_data["data"]["cursor"]
    return cursor, page_comments


cursor = 1750227106965

for pageNo in range(1, 21):
    print(f'------------正在采集{pageNo}页的数据内容...------------')
    cursor, page_comments = GetContent(pageNo, cursor)
    data.extend(page_comments)

# 保存数据到Excel文件
df = pd.DataFrame(data)
df.to_excel('网易云热歌评论.xlsx', index=False)