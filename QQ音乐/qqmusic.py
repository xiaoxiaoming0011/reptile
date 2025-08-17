import requests

url = "https://y.qq.com/n/ryqq/toplist/26"

headers = {
  'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
  'Accept': "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
  'Accept-Encoding': "gzip, deflate, br, zstd",
  'cache-control': "max-age=0",
  'sec-ch-ua': "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
  'sec-ch-ua-mobile': "?0",
  'sec-ch-ua-platform': "\"Windows\"",
  'upgrade-insecure-requests': "1",
  'sec-fetch-site': "same-origin",
  'sec-fetch-mode': "navigate",
  'sec-fetch-user': "?1",
  'sec-fetch-dest': "document",
  'referer': "https://y.qq.com/n/ryqq/toplist/62",
  'accept-language': "zh-CN,zh;q=0.9",
  'priority': "u=0, i",
  'Cookie': "qq_domain_video_guid_verify=b6922e9b1285d74c; pgv_pvid=9788711145; _qimei_uuid42=18b150c1607100b2a324c2ab0ef688a8aad69cd30d; _qimei_fingerprint=d86231b47f4270da8b21e2081f0a524a; _qimei_q36=; _qimei_h38=8f953ef9a324c2ab0ef688a802000006d18b15; RK=nXnJqvunHj; ptcz=93a75d5227c64590f73f38617c3e649a07ac8a8a6b764852a084ef7b0707e107; pac_uid=0_mW3QDkrZ55t1r; tvfe_boss_uuid=50264773617b5708; eas_sid=n1t7H3d7B7s8m5G1P8v4c016J8; LW_uid=g187C3m7n7F859j5J1R4H5U2Q6; LW_sid=l1r7L3w8y0y6E3J7f4F584p0n1; livelink_pvid=9950282752; suid=user_0_mW3QDkrZ55t1r; fqm_pvqid=bec19c6e-cc56-40fd-aeb1-e142ee167fcc; ts_uid=511663412; fqm_sessionid=51d9570f-1548-4caa-bc28-bcfa37cac60d; pgv_info=ssid=s3028476375; ts_refer=cn.bing.com/; _qpsvr_localtk=0.08134740719446909; login_type=1; wxrefresh_token=; wxopenid=; tmeLoginType=2; music_ignore_pskey=202306271436Hn@vBj; qm_keyst=Q_H_L_63k3NUxh6QkklMg5mNjq9RfnnJH2ptk_lcBgmqtBpXyKRDoxewmkvipKoUoTU00MI5TU8ovplf4gvgjFUP6nMzw; uin=647829379; psrf_musickey_createtime=1751033491; euin=7wvlNe-qoiSq; psrf_access_token_expiresAt=1756217491; psrf_qqopenid=A95A61C75F378BB9FFC572268412B6C0; qqmusic_key=Q_H_L_63k3NUxh6QkklMg5mNjq9RfnnJH2ptk_lcBgmqtBpXyKRDoxewmkvipKoUoTU00MI5TU8ovplf4gvgjFUP6nMzw; wxunionid=; psrf_qqrefresh_token=50BCC1F83BD7F6E50C9B9BBAB0DF53DD; psrf_qqunionid=7C9248235C8F92B7792067187553F865; psrf_qqaccess_token=D18A676061C041812632FDBE2EC0AF66; ts_last=y.qq.com/n/ryqq/songDetail/000DOpDe2GfLaq"
}

response = requests.get(url, headers=headers)

print(response.text)