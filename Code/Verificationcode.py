# 将验证码下载到本地
import requests
from lxml import etree
from CodeClass import YDMHttp


# 封装识别验证码图片的函数
def getCodeText(imgPath, codeType):
    username = 'bobo328410948'  # 用户名

    password = 'bobo328410948'  # 密码

    appid = 6003  # appid

    appkey = '1f4b564483ae5c907a1d34f8e2f2776c'  # appkey

    filename = imgPath  # 文件位置

    codetype = codeType  # 验证码类型

    # 超时
    timeout = 20

    result = None
    if (username == 'username'):
        print('请设置好相关参数再测试')
    else:
        # 初始化
        yundama = YDMHttp(username, password, appid, appkey)

        # 登陆云打码
        uid = yundama.login()
        print('uid: %s' % uid)

        # 查询余额
        balance = yundama.balance()
        print('balance: %s' % balance)

        # 开始识别，图片路径，验证码类型ID，超时时间（秒），识别结果
        cid, result = yundama.decode(filename, codetype, timeout)
        print('cid: %s, result: %s' % (cid, result))
    return result


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
}
url = 'https://so.gushiwen.cn/user/login.aspx?from=http://so.gushiwen.cn/user/collect.aspx'
page_text = requests.get(url=url, headers=headers).text
# print(page_text)
# 解析验证码图片img中的src属性值
tree = etree.HTML(page_text)
code_img_src = 'https://so.gushiwen.cn' + tree.xpath('//*[@id="imgCode"]/@src')[0]
img_data = requests.get(url=code_img_src, headers=headers).content
# 将验证码图片保存了到本地
with open('./code.jpg', 'wb') as fp:
    fp.write(img_data)

# 调用打码平台的示例程序进行验证码图片数据的识别
code_text = getCodeText('code.jpg', 1004)
print('识别结果为', code_text)
