from selenium import webdriver
from lxml import etree
from time import sleep
#实例化一个浏览器对象（传入浏览器的驱动）
bro =webdriver.Chrome(executable_path='chromedriver.exe')
#让浏览器发起一个指定的url对应的请求
bro.get('https://googlechromelabs-github-io.translate.goog/chrome-for-testing/?_x_tr_sl=en&_x_tr_tl=zh-CN&_x_tr_hl=zh-CN&_x_tr_pto=sc')

#获取浏览器当前页面的页面源码数据
page_text = bro.page_source

#解析名称

tree = etree.HTML(page_text)
tr_list = tree.xpath('//*[@id="beta"]/div/table/tbody/tr')
print(len(tr_list))
for tr in tr_list:
    name = tr.xpath('./th/code/text()')
    print(name)


sleep(5)
bro.quit()

