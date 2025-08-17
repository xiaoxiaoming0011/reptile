import requests
import pandas as pd
import time
import re

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
}


def clean_excel_text(text):
    """清理Excel中不允许的特殊字符"""
    if not isinstance(text, str):
        return text
    # 移除控制字符和非法Unicode字符
    text = re.sub(r'[\x00-\x1F\x7F-\x9F]', '', text)
    # 替换不匹配的引号
    text = text.replace('“', '"').replace('”', '"')
    return text.strip()


for i in range(2, 7):
    url = f"https://weread.qq.com/web/bookListInCategory/{i}00000"
    datas = []  # 每个类别初始化空列表

    for page in range(1, 200, 20):
        print(f'正在爬取类别{i}的第{page}页数据...')
        params = {
            "maxIndex": page
        }

        try:
            response = requests.get(url, headers=headers, params=params, timeout=10)
            response.raise_for_status()
            json_books = response.json().get("books", [])

            if not json_books:
                print(f'类别{i}的第{page}页没有数据，可能已到末尾')
                break

            for book in json_books:
                book_info = book.get("bookInfo", {})
                dic = {
                    '书名': clean_excel_text(book_info.get('title', '未知')),
                    '作者': clean_excel_text(book_info.get('author', '未知')),
                    '书封面地址': clean_excel_text(book_info.get('cover', '')),
                    '介绍': clean_excel_text(book_info.get('intro', '')),
                    '发布时间': clean_excel_text(book_info.get('publishTime', '')),
                    '类别': clean_excel_text(book_info.get('category', '')),
                    '评价': clean_excel_text(book_info.get('lPushName', '无评价')),
                    '价格': clean_excel_text(book_info.get('price', '未知')),
                    '今日阅读量': book.get('readingCount', 0),
                    '书籍类别ID': i
                }
                datas.append(dic)
                print(f"已获取: {dic['书名']}")

            time.sleep(1)  # 增加延迟防止被封

        except requests.exceptions.RequestException as e:
            print(f"请求失败：{e}")
            time.sleep(5)  # 出错时增加等待时间
            continue

    # 每个类别保存一个文件
    if datas:
        df = pd.DataFrame(datas)
        try:
            # 使用xlsxwriter引擎，兼容性更好
            df.to_excel(f'微信读书_类别{i}_书籍信息.xlsx',
                        index=False,
                        engine='xlsxwriter',
                        encoding='utf-8')
            print(f"类别{i}数据保存成功，共{len(datas)}条记录")
        except Exception as e:
            print(f"保存Excel文件时出错: {e}")
            # 如果Excel保存失败，尝试保存为CSV
            df.to_csv(f'微信读书_类别{i}_书籍信息.csv',
                      index=False,
                      encoding='utf-8-sig')
            print(f"已转为CSV格式保存")
    else:
        print(f"类别{i}没有获取到任何数据")

print("所有类别爬取完成！")