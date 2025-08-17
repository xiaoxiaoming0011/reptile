import pandas as pd
import requests
import os
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor
import time
from PIL import Image
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.family'] = 'SimHei'

# 读取数据
df = pd.read_excel('豆瓣读书评论.csv')

# 创建保存头像的文件夹
os.makedirs('user_avatars', exist_ok=True)


def download_avatar(url, username, index):
    try:
        # 解析URL获取文件名
        parsed = urlparse(url)
        filename = os.path.basename(parsed.path)

        # 如果URL中没有文件名，使用用户名+序号作为文件名
        if not filename or filename == 'avatar':
            ext = 'jpg'  # 默认假设是jpg格式
            filename = f"{username}_{index}.{ext}"

        # 完整保存路径
        save_path = os.path.join('user_avatars', filename)

        # 添加请求头模拟浏览器访问
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        # 下载图片
        response = requests.get(url, headers=headers, stream=True, timeout=10)

        if response.status_code == 200:
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            print(f"成功下载 [{index}] {username} 的头像到 {save_path}")
            return (True, save_path)
        else:
            print(f"下载失败 [{index}] {username} 的头像，HTTP状态码: {response.status_code}")
            return (False, None)

    except Exception as e:
        print(f"下载 [{index}] {username} 的头像时出错: {str(e)}")
        return (False, None)


# 记录下载结果
success_count = 0
downloaded_files = []

# 开始下载
start_time = time.time()
max_download = 20  # 只下载前20个

print(f"开始下载前{max_download}个用户头像...")

for i, row in df.iterrows():
    if i >= max_download:
        break

    if pd.notna(row['用户头像图片']) and str(row['用户头像图片']).startswith('http'):
        success, filepath = download_avatar(row['用户头像图片'], row['用户名称'], i)
        if success:
            success_count += 1
            downloaded_files.append(filepath)

        # 添加短暂延迟避免被封
        time.sleep(0.5)

end_time = time.time()
print(f"\n下载完成，耗时: {end_time - start_time:.2f}秒")
print(f"成功下载 {success_count} 个头像，失败 {max_download - success_count} 个")

# 显示下载的头像缩略图
if success_count > 0:
    plt.figure(figsize=(15, 8))

    # 只显示最多12个头像（3行x4列）
    display_num = min(12, success_count)

    for i, img_path in enumerate(downloaded_files[:display_num]):
        try:
            img = Image.open(img_path)
            plt.subplot(3, 4, i + 1)
            plt.imshow(img)
            plt.axis('off')
            plt.title(os.path.basename(img_path)[:10] + "...", fontsize=8)
        except:
            continue

    plt.suptitle(f'下载的前{display_num}个用户头像预览', y=1.02)
    plt.tight_layout()
    plt.show()
else:
    print("没有成功下载任何头像，请检查网络连接或URL有效性")