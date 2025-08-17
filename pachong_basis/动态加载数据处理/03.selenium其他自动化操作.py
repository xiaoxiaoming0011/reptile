from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from time import sleep

# 指定chromedriver的路径
service = Service('chromedriver.exe')
bro = webdriver.Chrome(service=service)

try:
    bro.get('https://www.taobao.com/')

    # 标签定位
    search_input = bro.find_element(By.ID, 'q')
    # 标签的交互
    search_input.send_keys('Iphone')

    # 执行一组JS程序
    bro.execute_script('window.scrollTo(0, document.body.scrollHeight)')
    sleep(2)

    # 点击搜索按钮
    btn = bro.find_element(By.CSS_SELECTOR, '.btn-search')
    btn.click()

    bro.get('https://www.baidu.com')
    sleep(2)

    # 退回
    bro.back()
    sleep(2)

    # 前进
    bro.forward()

    # 设置时间5秒
    sleep(5)
finally:
    pass
    # 退出
    # bro.quit()
