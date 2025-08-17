import time
import requests
import hashlib
import pandas as pd

'''MD5加密函数'''


def GetSign(page):
    d_token = '9dfd63bd273479246284c9096793e1de'
    j = int(time.time()*1000)
    h = '34839810'
    c_data = '{"pageNumber":%d,"keyword":"拉布布","fromFilter":false,"rowsPerPage":30,"sortValue":"","sortField":"","customDistance":"","gps":"","propValueStr":{},"customGps":"","searchReqFromPage":"pcSearch","extraFilterValue":"{}","userPositionJson":"{}"}' % page
    string = d_token + "&" + str(j) + "&" + h + "&" + c_data
    # MD5加密
    MD5 = hashlib.md5()
    # 传入参数
    MD5.update(string.encode('utf-8'))
    # 返回加密后的字符串
    sign = MD5.hexdigest()
    return sign, j, c_data

info = []
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}
cookies = {
    "tracknick": "xy466950859364",
    "t": "e2e96e9d3778f4279ae465bf703dda8d",
    "cookie2": "136bd15bd1b0174132dc826453a45e1f",
    "_samesite_flag_": "true",
    "_tb_token_": "733e63773efde",
    "unb": "2214383628461",
    "sdkSilent": "1753361724577",
    "sgcookie": "E100r0Yd%2F1nVSSVrStSLve4iyioAs14e7518DQk76odIC8POODvTn4qB3f4xxJrbXTFo9CHq%2Bg2Mnkb7oPmfKyHbGnrjcRMM89QO23fsSHb0y6Y%3D",
    "csg": "7806cb5a",
    "havana_lgc2_77": "eyJoaWQiOjIyMTQzODM2Mjg0NjEsInNnIjoiYzNlNDExYmNjY2NjMWRkYWQwMDQ1ODczMzM1NjIzYjkiLCJzaXRlIjo3NywidG9rZW4iOiIxWC1LdFVveF9KTDZoSFhseFB1RWFnZyJ9",
    "_hvn_lgc_": "77",
    "havana_lgc_exp": "1784380503976",
    "mtop_partitioned_detect": "1",
    "_m_h5_tk": "9dfd63bd273479246284c9096793e1de_1753288677536",
    "_m_h5_tk_enc": "d91bfcf1c2b421265fc5516a0346f96e"
}

for page in range(1, 21):  # 修改范围以获取更多页
    print("正在采集第 {} 页".format(page))
    sign, j, c_data = GetSign(page)


    url = "https://h5api.m.goofish.com/h5/mtop.taobao.idlemtopsearch.pc.search/1.0/"
    params = {
        "jsv": "2.7.2",
        "appKey": "34839810",
        "t": j,
        "sign": sign,
        "v": "1.0",
        "type": "originaljson",
        "accountSite": "xianyu",
        "dataType": "json",
        "timeout": "20000",
        "api": "mtop.taobao.idlemtopsearch.pc.search",
        "sessionOption": "AutoLoginOnly",
        "spm_cnt": "a21ybx.search.0.0"
    }
    data = {
        "data": c_data
    }
    response = requests.post(url, headers=headers, cookies=cookies, params=params, data=data)

    json_data = response.json()

    resultList = json_data['data']['resultList']
    # print(resultList)
    for item in resultList:
        try:
            data = item.get('data', {}).get('item', {}).get('main', {}).get('exContent', {})
            detail_params = data.get('detailParams', {})

            dit = {
                '用户名': detail_params.get('userNick', ''),
                '用户头像': data.get('userAvatarUrl', ''),
                '商品名称': detail_params.get('title', ''),
                '商品价格': detail_params.get('soldPrice', ''),
                '商品属地': data.get('area', ''),
                '商品图片链接': data.get('picUrl', ''),
            }
            info.append(dit)
            print(dit)
        except Exception as e:
            print(f"处理条目时出错: {e}")
            continue
# 将数据保存到Excel文件
df = pd.DataFrame(info)
df.to_excel('闲鱼商品信息.xlsx', index=False)


