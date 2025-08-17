from selenium import webdriver

from  time import sleep
#导入无可视化的类
from selenium.webdriver.chrome.options import Options
#用来实现规避检测
from selenium.webdriver import ChromeOptions

#创建一个参数对象，用来控制chrome以无界面模式打开
chrome_options = Options()
chrome_options.add_argument('--headless')
chrome_options.add_argument('--disable-gpu')

#
option = ChromeOptions()
option.add_experimental_option('excludeSwitches',['enable-automation'])
# driver =
#如何实现让selenium规避被检测到的风险
bro = webdriver.Chrome(executable_path='chromedriver.exe',chrome_options=chrome_options,options=option)

#无可视化界面（无头浏览器） phantomJs
bro.get('https://www.baidu.com/')

print(bro.page_source)
sleep(2)
bro.quit()