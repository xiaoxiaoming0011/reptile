import pandas as pd
import requests
import os
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor
import time
import matplotlib.pyplot as plt
# 设置中文字体（仅用于控制台显示，不影响下载）
plt.rcParams['font.family'] = 'SimHei'


def download_avatar(url, save_path, index):
    """下载单个头像"""
    try:
        response = requests.get(url, stream=True, timeout=10)
        if response.status_code == 200:
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            print(f"成功下载第 {index + 1} 个头像: {url}")
        else:
            print(f"下载失败(HTTP {response.status_code}): {url}")
    except Exception as e:
        print(f"下载出错({str(e)}): {url}")


def main():
    # 读取Excel文件
    try:
        df = pd.read_excel('人气创作_20250624_223922.xlsx')
    except FileNotFoundError:
        print("错误：未找到Excel文件，请确认文件路径和名称是否正确")
        return

    # 提取头像链接列
    avatar_links = df['用户头像链接'].dropna().tolist()

    # 限制下载数量为20个
    avatar_links = avatar_links[:20]

    # 创建保存目录
    save_dir = "douban_avatars"
    os.makedirs(save_dir, exist_ok=True)

    # 下载头像（使用多线程加速）
    start_time = time.time()
    print(f"开始下载 {len(avatar_links)} 个头像...")

    with ThreadPoolExecutor(max_workers=5) as executor:
        for i, url in enumerate(avatar_links):
            # 从URL提取文件名
            parsed = urlparse(url)
            filename = os.path.basename(parsed.path)
            if not filename:  # 如果无法从URL提取文件名
                filename = f"avatar_{i}.jpg"

            save_path = os.path.join(save_dir, filename)
            executor.submit(download_avatar, url, save_path, i)

    # 计算耗时
    elapsed = time.time() - start_time
    print(f"\n下载完成！共下载 {len(avatar_links)} 个头像，耗时 {elapsed:.2f} 秒")
    print(f"头像已保存到: {os.path.abspath(save_dir)}")


if __name__ == "__main__":
    main()