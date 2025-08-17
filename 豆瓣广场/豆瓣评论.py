import time
import requests
import pandas as pd
import json
from datetime import datetime


def save_progress(data, filename='progress.json'):
    """保存进度到文件"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_progress(filename='progress.json'):
    """从文件加载进度"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def main():
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
    }

    cookies = {
        "bid": "ZsduvvoyKL8",
        "push_noty_num": "0",
        "push_doumail_num": "0",
        "ll": "\"118347\"",
        "dbcl2": "\"241506399:vCs/O2pna5g\"",
        "ap_v": "0,6.0",
        "ck": "itDC",
        "frodotk_db": "\"0e6fd48a8ed78f1f2b4f7d9fac86ad5d\""
    }

    # 加载已保存的进度
    data = load_progress()
    start_page = len(data) // 20 + 1  # 每页20个项目

    print(f"从第 {start_page} 页开始爬取...")

    session = requests.Session()
    session.headers.update(headers)
    session.cookies.update(cookies)

    url = "https://m.douban.com/rexxar/api/v2/gallery/hot_items"

    try:
        for page in range(start_page, 501):
            print(f"正在爬取第 {page} 页...")

            params = {
                "start": page,
                "count": "20",
                "ck": "itDC"
            }

            try:
                response = session.get(url, params=params, timeout=10)
                response.raise_for_status()  # 检查HTTP错误
                response_data = response.json()

                # 检查响应是否包含预期的数据结构
                if 'items' not in response_data:
                    print(f"第 {page} 页响应格式异常: {response_data}")
                    continue

                items = response_data['items']

                # 如果没有更多数据，退出循环
                if not items:
                    print(f"第 {page} 页没有更多数据，停止爬取")
                    break

                page_data = []
                for item in items:
                    try:
                        owner = item['target']['owner']
                        name = owner['name']  # 用户名
                        avatar = owner['avatar']  # 用户头像
                        title = item['target']['title']  # 内容标题
                        abstract = item['target']['abstract'] #评论内容
                        label = item['target']['gallery_topic']['name']  # 标签
                        create_time = item['target']['create_time']  # 时间
                        card_subtitle = item['target']['card_subtitle']  # 点赞回复

                        dic = {
                            '用户名': name,
                            '用户头像链接': avatar,
                            '内容标题': title,
                            '评论内容':abstract,
                            '标签': label,
                            '时间': create_time,
                            '点赞回复': card_subtitle
                        }
                        page_data.append(dic)
                        data.append(dic)
                        print(f"第 {page} 页 - {len(page_data)}/20: {name} - {title}")

                    except KeyError as e:
                        print(f"数据结构解析错误: {e}")
                        print(f"问题项目: {item}")
                        continue

                # 每页保存一次进度
                save_progress(data)
                print(f"第 {page} 页完成，已保存 {len(data)} 条数据")

                # 添加随机延时，避免请求过快
                time.sleep(2 + (page % 3))  # 2-4秒随机延时

            except requests.exceptions.RequestException as e:
                print(f"第 {page} 页请求失败: {e}")
                print("等待10秒后重试...")
                time.sleep(10)
                continue

            except json.JSONDecodeError as e:
                print(f"第 {page} 页JSON解析失败: {e}")
                continue

    except KeyboardInterrupt:
        print("\n用户中断爬取，正在保存当前数据...")

    except Exception as e:
        print(f"发生未预期错误: {e}")

    finally:
        # 保存到Excel文件
        if data:
            df = pd.DataFrame(data)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f'人气创作_{timestamp}.xlsx'
            df.to_excel(filename, index=False)
            print(f"数据已保存到 {filename}，共 {len(data)} 条记录")
        else:
            print("没有数据需要保存")


if __name__ == "__main__":
    main()