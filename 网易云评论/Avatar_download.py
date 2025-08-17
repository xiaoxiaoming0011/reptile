import pandas as pd
import requests
import os
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor
import time


headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# 创建保存头像图片的文件夹（如果不存在则自动创建）
save_dir = 'user_avatars'
os.makedirs(save_dir, exist_ok=True)


def download_avatar(url, index):
    """
    下载单个用户头像图片
    :param url: 头像图片的URL
    :param index: 当前下载的序号，用于命名
    :return: 下载成功返回True，否则返回False
    """
    try:
        # 从URL中提取文件名
        parsed = urlparse(url)
        filename = os.path.basename(parsed.path)
        if not filename:
            filename = f'avatar_{index}.jpg'  # 如果URL没有文件名则自定义

        # 拼接完整的保存路径
        save_path = os.path.join(save_dir, filename)

        # 发送GET请求下载图片
        response = requests.get(url, headers=headers, stream=True, timeout=10)
        response.raise_for_status()  # 检查请求是否成功

        # 将图片内容写入本地文件
        with open(save_path, 'wb') as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f'成功下载: {url} -> {save_path}')
        return True

    except Exception as e:
        print(f'下载失败[{url}]: {str(e)}')
        return False


def main():
    # 1. 读取Excel文件，获取评论数据
    df = pd.read_excel('网易云热歌评论.xlsx')

    # 2. 获取前20条用户头像链接
    avatar_urls = df['用户头像'].head(20).tolist()
    print(f'获取到 {len(avatar_urls)} 条头像链接')

    # 3. 使用多线程方式下载头像，提高下载速度
    start_time = time.time()
    success_count = 0

    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = []
        for idx, url in enumerate(avatar_urls, 1):
            # 检查URL有效性
            if pd.notna(url) and str(url).startswith('http'):
                futures.append(executor.submit(download_avatar, url, idx))

        # 统计下载成功的数量
        for future in futures:
            if future.result():
                success_count += 1

    # 4. 输出下载结果和耗时
    elapsed = time.time() - start_time
    print(f'\n下载完成! 成功: {success_count}/{len(avatar_urls)} 耗时: {elapsed:.2f}秒')
    print(f'头像已保存到: {os.path.abspath(save_dir)}')


if __name__ == '__main__':
    main()
