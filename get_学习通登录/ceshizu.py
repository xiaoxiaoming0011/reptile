from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
username = "18288540974"  # 自己超星账号
password = "yxm04262713@"

driver.get("http://gzeic.fanya.chaoxing.com/portal")

# 定位到登录元素  #跳转到登录界面
login_element = driver.find_element(by=By.XPATH, value='/html/body/div[2]/div/div[2]/input').click()

# 输入用户名和密码
driver.find_element_by_xpath('//*[@id="phone"]').send_keys(username)
driver.find_element_by_xpath('//*[@id="pwd"]').send_keys(password)
driver.implicitly_wait(1)

# 登录系统
login_element = driver.find_element(by=By.XPATH, value='//*[@id="phoneLoginBtn"]').click()
