# import openpyxlg
import requests
from lxml import etree
if __name__ == '__main__':
    url = 'http://117.187.138.176:8888/hbd/#/completeManagePlan'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"
    }
    repeon = requests.get(url=url,headers=headers).text
    terr = etree.HTML(repeon)
    print(terr)

    # f = openpyxl.load_workbook("E://xiazai//云岩区xlsx.xlsx")  # 指定完整路径
    # print(f)
    # wen = str(input('请输入汉字:'))
    # # print(wen)
    # if wen == '通过':
    #     print('通过')
    # elif wen == '不通过':
    #     print('不通过')
    # elif wen == '审核中' or wen  == '暂无数据' :
    #     print('未提交')
    # else:
    #     print('请输入正确的内容')