import requests


headers = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Connection": "keep-alive",
    "Referer": "https://ctbpsp.com/",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36",
    "sec-ch-ua": "\"Chromium\";v=\"136\", \"Google Chrome\";v=\"136\", \"Not.A/Brand\";v=\"99\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}
cookies = {
    "acw_tc": "1a0c66d517473217099014660e005db0faa32887c16316ed366424f4a425d4",
    "ssxmod_itna": "eqfx0DBGD=0=Tq7q0dGQDHQySeSDuWx=7DmTgvpW5DsPTDSxGKidDqxBneZ4+hph35YiGchWq3a2GLeQ5mjxdee/0f+cYdAj74GLDmKDy4chqGG0xBYDQxAYDGDDPCDj4ibDYS/ODjDytZBqtcDAQDQ4GyDitDKLiBDi3DA4DjGMqqtDUoxqt9DYQDGqDSbWW4xD3Df8tqDDNqm=Y4CuDDbxUlDk24kmnNRq3BD0tDIqGXYDOqGTnmH9GVRd7AUpPcbQrDtqD9Glt28l+g4CXuUc+PUfLsfDho38GNKDhbF0GNn8+NRne=rr3fGet2DzvoSi4VhxbPoKi5zBDeD=",
    "ssxmod_itna2": "eqfx0DBGD=0=Tq7q0dGQDHQySeSDuWx=7DmTgvpeikLp=KDlPZZxjRRbezTE2HQD6n0F03ajZOGimxdpWFuks+FCiRpHqz64442Y7P37kKbKoKbudDfzlU6wo8tWj4+Vl=XcER8etY4z+3MQ0jGl4L73xU5KT0+FDh2fDtpWj4Dyw03U2A0YmAhjo+pleWOY2f1YQAPb0K79OD8MbALQLG3U6jm8iYYqQ+vYEn7CAAxwSEG7=aDx=d6F7joq83GITr8MZwPjqELW4CkifUoMk2mmq53HXtSlpHvxIdb5BkUy+Y4EKrPZeSQaRbRUIKtiqCeB234SmhvUbeiDOQybAKyKymSeMfDc8P6Dpy3ysFbujKeKuFQiTtb3EPCerxP447K/bOelv=omO4HoIArj2DA5NOaosbICOUBHfQDciRrY0U9bE+WSKD49xk35xAbojT=LYqwqx/pBbRH0ag/x0+mduEgmhrecI+da341ORhfD1+dui5iDSctqT3HbIBaFGNdHpWy7vBTHwQzbe7aOX4eAubIWxKnyAK4eHFQ5pn+Bf+5TaigHO2x1mfB80IV0XY0I=Dr0yyWg80xxAPTjMc9q=Vcv8AdNp+te+L03D07BmR9gRBMo8pFD2UXe3yA4p7DwMbkv3yDP2iMrGt50K5BH+NZv=HiBlg4/g2QzglH9/LveMRUriHGqf46jDCp/r34B4iGcih7qobxBkjvy6DKnaDheGeFDYDDjKDYIxYDD"
}
url = "https://ctbpsp.com/cutominfoapi/recommand/type/5/pagesize/10/currentpage/2"
params = {
    "province": "",
    "industry": "",
    "type__1017": "n4+hDKAKD5YvPQqGKG=D/tF4BKgK4Yq24xYn2IID"
}
response = requests.get(url, headers=headers, cookies=cookies, params=params).json()


print(response)



# 搜索 decrypt(