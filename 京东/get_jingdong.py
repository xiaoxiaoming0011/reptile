import json
import time
from DrissionPage.common import Keys

from DrissionPage import Chromium
from xml import etree

all_items = []
tab = Chromium().latest_tab
tab.get('https://www.jd.com/')

tab.ele('#key').input("iphone 15 pro max")
tab.ele('#key').input(Keys.ENTER)
lis = tab.eles('xpath://li[@class="gl-item"]')

for li in lis:
    title = li.ele('xpath://div[@class="p-name p-name-type-2"]').text
    href = 'https:' + li.ele('xpath://div[@class="p-name p-name-type-2"]/a/@href')
    Price = li.ele('xpath://div[@class="p-price"]/strong/i').text
    # https: // item.jd.com / 100157510161.html
    # https:// item.jd.com / 100171215111.html
    dit = {
        '标题': title,
        '链接': href,
        '价格': Price,
    
    }
    all_items.append(dit)
    print(dit)
print(len(lis))


#保存
with open('京东iphone15信息.json', 'w', encoding='utf-8') as fp:
    json.dump(all_items, fp, ensure_ascii=False, indent=2)
# with open('京东手机信息.txt', 'wb') as fp:
#     fp.write(dit)

# tab.ele('xpath://button[@class="button"]').click()


# 监听数据
# time.sleep(1)

# li = tab.ele('xpath://li[@class="more2_item more2_item_good more2_item_free_card hover-on"]')
# print(li)
# eles = tab('xpath://li[@class="more2_item more2_item_good more2_item_free_card hover-on"]').eles('t:a')  # 获取左上角导航栏内所有<a>元素
# for ele in eles.filter.displayed():  # 筛选出显示的元素列表并逐个打印文本
#     print(ele.text, end=' ')

