import requests
import json

datas = []
headers = {
    "accept": "*/*",
    "accept-language": "zh-CN,zh;q=0.9",
    "referer": "https://s.taobao.com/search?commend=all&ie=utf8&initiative_id=tbindexz_20170306&page=1&preLoadOrigin=https%3A%2F%2Fwww.taobao.com&q=iphone%2015%20pro%20max&search_type=item&sourceId=tb.index&spm=0.0.search_manual.0&ssid=s5-e&tab=all",
    "sec-ch-ua": "\"Chromium\";v=\"136\", \"Google Chrome\";v=\"136\", \"Not.A/Brand\";v=\"99\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "script",
    "sec-fetch-mode": "no-cors",
    "sec-fetch-site": "same-site",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36"
}
cookies = {
    "cna": "wmrxH7OP2loBASQJimpRHkBV",
    "t": "bfdd1522842760ac5785ff8c907404f0",
    "tracknick": "tb28337433",
    "tfstk": "fovSgSgCNz45KQcr1knVl-r-11XQVeMaPkspjHezvTBRJItMRaonZTRfRELfy8ooZ6QBrTCHaw7PR9tH5muZQA-kq9Xx7VkZiHIeGTIR2_I-vSI1vYgqgr-kq9XL0yhwM34BPxdyJMQKctICYWBdw_IvDZjUwwLdysUAfGXdp9LLDoI1xgI8pwnXDZjdp8HAXlsINaxS0G2LSZNtJYbYpJpRK___z9scqKMlwNK8TquqDg15W3QxS-sQusKhOpq3da-Jsej9yz3NZHdXlg6I37B9cBL1mLHaPiAyDh7vfk2H2T9XhGpxvRQeFI-OlOZKen65P1pPwAi6Wntp_s9qXAX5eadFEHrszn9Wz3vXYkFAFTRf1L6tIzQegh9CAp0nhFtMnEsvWvgR4o2N5aAzOo1gdi_ZcmN3tn7nCp7YAlg5wij5gmibyBfRmi_ZcmN3t_IcVZojczdh.",
    "lgc": "tb28337433",
    "dnk": "tb28337433",
    "_hvn_lgc_": "0",
    "wk_cookie2": "17b8d252425a44eeb556413fc258cf10",
    "wk_unb": "UNiDQogF5U5a8g%3D%3D",
    "useNativeIM": "false",
    "wwUserTip": "false",
    "sn": "",
    "cancelledSubSites": "empty",
    "cookie2": "1a78ad9a7b85c386087e88cb29dcddfd",
    "_tb_token_": "5f56b39bbe578",
    "3PcFlag": "1747191071202",
    "unb": "3871571293",
    "uc1": "cookie14=UoYajLScQlqWBg%3D%3D&cookie15=VT5L2FSpMGV7TQ%3D%3D&cookie21=U%2BGCWk%2F7pY%2FF&existShop=false&pas=0&cookie16=Vq8l%2BKCLySLZMFWHxqs8fwqnEw%3D%3D",
    "uc3": "nk2=F5RHqQS7nIi1KA%3D%3D&lg2=VT5L2FSpMGV7TQ%3D%3D&id2=UNiDQogF5U5a8g%3D%3D&vt3=F8dD2EXfIUV%2F36PX1vc%3D",
    "csg": "3311e042",
    "cookie17": "UNiDQogF5U5a8g%3D%3D",
    "skt": "99465dd2b6a5a7f0",
    "existShop": "MTc0NzE5MTA3Mw%3D%3D",
    "uc4": "nk4=0%40FY4MuxEwcxhu8yqqYhcw47SycycV&id4=0%40Ug%2Bci7jztTOFah2xKo8rdN2aNdMN",
    "_cc_": "V32FPkk%2Fhw%3D%3D",
    "_l_g_": "Ug%3D%3D",
    "sg": "336",
    "_nk_": "tb28337433",
    "cookie1": "BvaBDxNl%2FYj3Szjg3hQ9mO2LmIx5vMacRoM1ZbNGxcc%3D",
    "sgcookie": "E100yGvkVGKVUeWdnIGhDF0HaxFHkDKvM3lVXZSFVOK2Yu7HflQDooZ3u2VF4ZJW0PhTqKEZCT2VFTKdR%2FLcgF%2FDgKFX0XvzPp7C8ojOTuvYo7E%3D",
    "havana_lgc_exp": "1747222177967",
    "havana_lgc2_0": "eyJoaWQiOjM4NzE1NzEyOTMsInNnIjoiMjdjOTkwNzBiODkwZDc0ZjExMTM5Nzk0MDEyMzAyNzQiLCJzaXRlIjowLCJ0b2tlbiI6IjFhakdIdTNPd2dPSFRlbFpfU2JYVUJRIn0",
    "_samesite_flag_": "true",
    "sdkSilent": "1747277491910",
    "havana_sdkSilent": "1747277491910",
    "hng": "CN%7Czh-CN%7CCNY%7C156",
    "thw": "cn",
    "bxuab": "0",
    "mtop_partitioned_detect": "1",
    "_m_h5_tk": "d07e7e40dd45e2111f13bace00f6b152_1747234903460",
    "_m_h5_tk_enc": "49fed1bfb7486c8f5d7828f645c4f24e",
    "isg": "BKqqfSJktkHETzVjGBvEslN_-xBMGy51hYYh8DRAbP5DZ00hHa78he_R9pP786YN"
}
url = "https://h5api.m.taobao.com/h5/mtop.relationrecommend.wirelessrecommend.recommend/2.0/"
params = {
    "jsv": "2.7.4",
    "appKey": "12574478",
    "t": "1747227712248",
    "sign": "f307afc2e545c2855bcecda79db8dafd",
    "api": "mtop.relationrecommend.wirelessrecommend.recommend",
    "v": "2.0",
    "timeout": "10000",
    "type": "json",
    "dataType": "json",

    "data": "{\"appId\":\"34385\",\"params\":\"{\\\"device\\\":\\\"HMA-AL00\\\",\\\"isBeta\\\":\\\"false\\\",\\\"grayHair\\\":\\\"false\\\",\\\"from\\\":\\\"nt_history\\\",\\\"brand\\\":\\\"HUAWEI\\\",\\\"info\\\":\\\"wifi\\\",\\\"index\\\":\\\"4\\\",\\\"rainbow\\\":\\\"\\\",\\\"schemaType\\\":\\\"auction\\\",\\\"elderHome\\\":\\\"false\\\",\\\"isEnterSrpSearch\\\":\\\"true\\\",\\\"newSearch\\\":\\\"false\\\",\\\"network\\\":\\\"wifi\\\",\\\"subtype\\\":\\\"\\\",\\\"hasPreposeFilter\\\":\\\"false\\\",\\\"prepositionVersion\\\":\\\"v2\\\",\\\"client_os\\\":\\\"Android\\\",\\\"gpsEnabled\\\":\\\"false\\\",\\\"searchDoorFrom\\\":\\\"srp\\\",\\\"debug_rerankNewOpenCard\\\":\\\"false\\\",\\\"homePageVersion\\\":\\\"v7\\\",\\\"searchElderHomeOpen\\\":\\\"false\\\",\\\"search_action\\\":\\\"initiative\\\",\\\"sugg\\\":\\\"_4_1\\\",\\\"sversion\\\":\\\"13.6\\\",\\\"style\\\":\\\"list\\\",\\\"ttid\\\":\\\"600000@taobao_pc_10.7.0\\\",\\\"needTabs\\\":\\\"true\\\",\\\"areaCode\\\":\\\"CN\\\",\\\"vm\\\":\\\"nw\\\",\\\"countryNum\\\":\\\"156\\\",\\\"m\\\":\\\"pc\\\",\\\"page\\\":1,\\\"n\\\":48,\\\"q\\\":\\\"iphone%2015%20pro%20max\\\",\\\"qSource\\\":\\\"manual\\\",\\\"pageSource\\\":\\\"0.0.search_manual.0\\\",\\\"channelSrp\\\":\\\"\\\",\\\"tab\\\":\\\"all\\\",\\\"pageSize\\\":\\\"48\\\",\\\"totalPage\\\":\\\"100\\\",\\\"totalResults\\\":\\\"5000\\\",\\\"sourceS\\\":\\\"0\\\",\\\"sort\\\":\\\"_coefp\\\",\\\"bcoffset\\\":\\\"\\\",\\\"ntoffset\\\":\\\"\\\",\\\"filterTag\\\":\\\"\\\",\\\"service\\\":\\\"\\\",\\\"prop\\\":\\\"\\\",\\\"loc\\\":\\\"\\\",\\\"start_price\\\":null,\\\"end_price\\\":null,\\\"startPrice\\\":null,\\\"endPrice\\\":null,\\\"itemIds\\\":null,\\\"p4pIds\\\":null,\\\"p4pS\\\":null,\\\"categoryp\\\":\\\"\\\",\\\"ha3Kvpairs\\\":null,\\\"myCNA\\\":\\\"wmrxH7OP2loBASQJimpRHkBV\\\",\\\"screenResolution\\\":\\\"1920x1080\\\",\\\"userAgent\\\":\\\"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36\\\",\\\"couponUnikey\\\":\\\"\\\"}\"}",
    "bx-ua": "231\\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",
    "bx-umidtoken": "T2gAsCS6V8QNRlZqDiP32ivcZiNPMLrEbr840nbexbMtEOy_r_cKEY0rAoqxmTI7saA=",
    "bx_et": "default_not_fun"
}
response = requests.get(url, headers=headers, cookies=cookies, params=params)
# print(response.text)
# 获取数据
json_data = response.json()
# 解析数据
items = json_data['data']['itemsArray']
for item in items:
    try:
        title = item.get('title', '无标题')  # 使用get方法避免KeyError
        price = item.get('price', '无价格')
        shopInfo_title = item.get('shopInfo', {}).get('title', '无店铺信息')
        auction_url = item.get('auctionURL', '')
        if auction_url.startswith('//'):
            auction_url = 'https:' + auction_url
        elif not auction_url.startswith('http'):
            auction_url = 'https://' + auction_url.lstrip('/')
        pic_path = item.get('pic_path', '无图片路径')
        procity = item.get('procity', '无地区')
        nick = item.get('nick', '无店铺名')
        print(title, price, shopInfo_title, auction_url, pic_path, procity, nick)
    except Exception as e:
        print(f"解析数据时发生错误: {e}")
    dit = {
        "标题": title,
        "价格": price,
        "店铺信息": shopInfo_title,
        "链接": auction_url,
        "图片路径": pic_path,
        "地区": procity,
        "店铺昵称": nick
    }
    datas.append(dit)

with open('iphone15promax  .json', 'w', encoding='utf-8') as fp:
    json.dump(datas, fp, ensure_ascii=False, indent=2)
