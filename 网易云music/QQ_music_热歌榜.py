import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


def get_music():
    # 设置 ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get('https://y.qq.com/n/ryqq/toplist/4')

    # 等待页面加载完成
    time.sleep(5)

    # 获取歌曲列表
    qq_music = driver.find_elements(By.XPATH, '//ul[@class="songlist__list"]/li')
    music_data = []

    for qq_music_list in qq_music:
        # 获取歌曲名称
        qq_music_name = qq_music_list.find_element(By.XPATH, './/div[3]/span/a[2]').get_attribute('title')

        # 获取歌曲图片
        qq_music_img_element = qq_music_list.find_element(By.XPATH, './/div[3]/span/a/img')
        qq_music_img = qq_music_img_element.get_attribute('src')
        if qq_music_img.startswith('data:'):
            qq_music_img = "No Image"
        else:
            qq_music_img = qq_music_img

        # 获取歌曲链接
        qq_music_url = 'https://y.qq.com' + qq_music_list.find_element(By.XPATH, './/div[3]/span/a[2]').get_attribute(
            'href')

        # 获取歌手名称
        qq_music_title_elements = qq_music_list.find_elements(By.XPATH, './/div[4]/a')
        qq_music_title = qq_music_title_elements[0].text if qq_music_title_elements else "No Artist"

        # 添加到数据列表
        music_data.append({
            '歌曲名称': qq_music_name,
            '歌曲图片': qq_music_img,
            '歌曲链接': qq_music_url,
            '歌手': qq_music_title
        })

    # 关闭浏览器
    driver.quit()

    # 创建 DataFrame 并保存到 Excel 文件
    df = pd.DataFrame(music_data)
    df.to_excel('music_data/QQ_music_data.xlsx', index=False, engine='openpyxl')


if __name__ == '__main__':
    get_music()



