import pandas as pd
import requests
import os
from concurrent.futures import ThreadPoolExecutor
import time

# 1. 读取Excel数据
try:
    df = pd.read_excel('微信读书书籍信息.xlsx')
    # 获取前10条封面地址
    cover_urls = df['书封面地址'].head(10).tolist()
    print(f"成功读取Excel，找到{len(cover_urls)}个封面地址")
except Exception as e:
    print(f"读取Excel文件出错: {str(e)}")
    exit()

# 2. 创建保存目录
save_dir = 'book_covers'
if not os.path.exists(save_dir):
    os.makedirs(save_dir)
    print(f"已创建保存目录: {save_dir}")


# 3. 下载函数
def download_image(url, index):
    try:
        if not isinstance(url, str) or not url.startswith('http'):
            print(f"无效的URL(第{index + 1}条): {url}")
            return

        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Referer': 'https://weread.qq.com/'
        }

        # 获取书名用于文件名
        book_name = df.iloc[index]['书名'] if index < len(df) else f"book_{index + 1}"
        safe_name = "".join([c for c in book_name if c.isalpha() or c.isdigit() or c in (' ', '_')]).rstrip()

        response = requests.get(url, headers=headers, stream=True, timeout=15)
        if response.status_code == 200:
            # 确定文件扩展名
            content_type = response.headers.get('content-type', '')
            ext = '.jpg' if 'jpeg' in content_type.lower() else '.png' if 'png' in content_type.lower() else '.jpg'

            filename = f"{safe_name[:50]}{ext}" if safe_name else f"cover_{index + 1}{ext}"
            save_path = os.path.join(save_dir, filename)

            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(2048):
                    f.write(chunk)

            print(f"下载成功: {filename}")
            return True
        else:
            print(f"下载失败(HTTP {response.status_code}): {url}")
    except Exception as e:
        print(f"下载出错({url}): {str(e)}")
    return False


# 4. 多线程下载
print("\n开始下载封面图片...")
start_time = time.time()

success_count = 0
with ThreadPoolExecutor(max_workers=5) as executor:
    results = executor.map(download_image, cover_urls, range(len(cover_urls)))
    success_count = sum(result is True for result in results)

print(f"\n下载完成！成功下载 {success_count}/{len(cover_urls)} 个封面")
print(f"总耗时: {time.time() - start_time:.2f}秒")
print(f"图片保存路径: {os.path.abspath(save_dir)}")