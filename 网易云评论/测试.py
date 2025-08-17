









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


import requests


headers = {
    "accept": "*/*",
    "accept-language": "zh-CN,zh;q=0.9",
    "content-type": "application/x-www-form-urlencoded",
    "nm-gcore-status": "1",
    "origin": "https://music.163.com",
    "priority": "u=1, i",
    "referer": "https://music.163.com/discover/toplist?id=19723756",
    "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
}
cookies = {
    "NMTID": "00OMmF2zZTc9ljDKEgqt96Sueh3jGEAAAGVDK940w",
    "_iuqxldmzr_": "32",
    "WEVNSM": "1.0.0",
    "WNMCID": "jsngbg.1739674613034.01.0",
    "sDeviceId": "YD-nIAdiN5CE1JBUwABFVOHJxXh3PrBlQOQ",
    "ntes_utid": "tid._.ebQDtrCurntEVkFRURKXZwT03LrRwQI%252F._.0",
    "WM_TID": "Lc4PV%2BxgbTpEUAFEAAPWNlSwia6VX8wl",
    "__snaker__id": "lxmJjlOEhO7VSImj",
    "NTES_P_UTID": "Jp7FMIs50LfuUr4L1tegMFMq5xw8M6z1|1750391874",
    "P_INFO": "xiaoxiaoming752@163.com|1750391874|0|mail163|00&99|guz&1747658415&mail163#guz&520100#10#0#0|&0||xiaoxiaoming752@163.com",
    "WM_NI": "koro4bm8XSZHXuQDNT4vjCoVqeMrC3YLUja6Giifv2mE%2FlEfMbQuLHC9JvnhAoKEDEfXn2kj0lz0J3vCzf7Pz0dPZLRFcUisNn0pzESsn7fZZ7opfiD%2FwuTDOmrMG1E2bFU%3D",
    "WM_NIKE": "9ca17ae2e6ffcda170e2e6ee91c65badba9796ee638a868fa7c15a928f8b82d26ff8bde58cf85eb89e848fcf2af0fea7c3b92aa9b1be90b76aafe898b4d9449cab9fa5cd60f8aaa6a4ee5eb3bb8393c2399b949b8be43e85b7a787f53aaf9be18dc86e8fbe9f96cf4481e78697ed6483b185a6c74fa688a2d3ea62f4b4b6d1c939b69db687b65cbaf0acb1d948929aadb6ec798eb20091f94f91ada2d8e5529ae9a191e56388f1b996d7508db3beaec63b87eeaea7d837e2a3",
    "JSESSIONID-WYYY": "sinw7kTUqmk0nm0UhUBhQW5m6TXo%2BCKeUvchCEsUM0J9AJ5YhnyHUy4SFRjf8NeOnMslstoUg%2F9o7pXtkhJllN21M1O%2FbTiFgwutE%5CTM2iJB7wq0rFfxzQowaD24ypel%2BYwCYQykVb55236niNkE6Pn%2BAPikyiZSmgp0lDiZ5bmazCOJ%3A1750600864482"
}
url = "https://music.163.com/weapi/comment/resource/comments/get"
params = {
    "csrf_token": ""
}
data = {
    "params": "x+f+8t65A9vx/XOtp+dvbVUl8uE3b95Q1kNiDCXr4vs/JxhWE2jAzuj6n1A7liuj6hO1WvUU1nLj8fxw4oFeXxwtMZh2PZF3FyBHfZBgqqIxmEPGfk6UTaGceffx6m09ke24ofUx+Z2cjIcd9iWrnQusLaKDz3Ie4pi1X3o6UVAd8x31jnO3jNugCaSfgOHRTGbVyOmQ0PrjhaW6WcLMY2LNV37eAly6WDGxj/NSH1pNRcIV2xNYoRkRUz76iKN2glqtu+2uYV/eTAjWF8pEpPU09soIe5ke8K8qnGf+71o=",
    "encSecKey": "8d8706bb9d433d05606360c88ae04e5ca63993523c428a585fed657c1c4a2da50030db2dac39cd0fbef9db3cb9cebd3cd54bd6fb5f3c2d9cc9aafa4b6e58ffabc8d9decd335a12bbce21975ae1888b1110b11b4c0c7064d817597ef5e7e53fbe60805937eff70e1ddf2d207a5311935ce03ce046524b023dfa786010ff292f9a"
}
response = requests.post(url, headers=headers,  params=params, data=data)

print(response.json())
# print(response)
with open('comments.json', 'w', encoding='utf-8') as f:
    f.write(response.text)