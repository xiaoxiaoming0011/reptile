from selenium import webdriver
from time import sleep
from PIL import Image
from lxml import etree
bor = webdriver.Chrome(executable_path='./chromedriver')
bor.get('https://qzone.qq.com/')

bor.switch_to.frame('login_frame')
a_tag = bor.find_element_by_id('switcher_plogin')
a_tag.click()

uesr_Name_tag = bor.find_element_by_id('u')
password_tag = bor.find_element_by_id('p')
sleep(1)
uesr_Name_tag.send_keys('647829379')
password_tag.send_keys('tf4895163276yxm@')
sleep(1)
btn = bor.find_element_by_id('login_button')
btn.click()
sleep(5)

# #save_screenshot就是对整张页面进行一个截图且保存
# bor.save_screenshot('./aa.png')
#
# sleep(5)
# #确定验证码图片对应的左上角和右上角的坐标（裁剪的区域就确定）
# code_img_ele = bor.find_element_by_xpath('//*[@id="hex_408656673_311_0_1714313822_0_1"]/div/div[1]/div[2]/a[1]/img')
#
# location = code_img_ele.location    #坐标（x，y）验证码左上角的坐标
# print('location:',location)
# size = code_img_ele.size    #宽度 验证码标签对应的长和宽
# print('size:',size)
# #左上角和右下角坐标
# rangle = (
#     int(location['x']),
#     int(location['y']),
#     int(location['x'] + size['width']),
#     int(location['y'] + size['height'])
# )
# #至此验证码图片区域就是正确了
#
# i = Image.open('./aa.png')
# code_img_name = './code.png'
# # crop根据指定的区域进行图片裁剪
# frame = i.crop(rangle)
# frame.save(code_img_name)

# bor.quit()
#获取浏览器当前页面的页面源码数据
page_text = bor.page_source

#解析名称

tree = etree.HTML(page_text)
tr_list = tree.xpath('//*[@id="QM_OwnerInfo_Icon"]/@src')
print(tr_list)
