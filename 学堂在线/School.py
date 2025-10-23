import requests
from time import sleep
import pandas as pd
import os


BASE_URL = "https://www.xuetangx.com/api/v1/lms/get_product_list/"
PAGE_RANGE = range(1, 10)          # 爬取页码 1~9
DELAY = 1                          # 每次请求延迟 1 秒
OUTPUT_FILE = "courses.xlsx"       # 输出文件名

HEADERS = {
    "accept": "application/json",
    "app-name": "xtzx",
    "content-type": "application/json",
    "django-language": "zh",
    "origin": "https://www.xuetangx.com",
    "referer": "https://www.xuetangx.com/search",
    "terminal-type": "web",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
    "x-client": "web",
    "xtbz": "xt"
}

DATA = {
    "query": "",
    "chief_org": [],
    "classify": [],
    "selling_type": [],
    "status": [],
    "appid": 10000
}

# ================== 开始爬取 ==================
session = requests.Session()
session.headers.update(HEADERS)

all_courses = []

try:
    for page in PAGE_RANGE:
        print(f"\n{'='*80}")
        print(f"正在获取第 {page} 页...")
        print("=" * 80)

        params = {"page": page}
        try:
            response = session.post(BASE_URL, json=DATA, params=params, timeout=10)
            response.raise_for_status()

            result = response.json()

            if result.get("success") is not True:
                print(f"请求失败: {result.get('msg', '未知错误')}")
                continue

            product_list = result.get("data", {}).get("product_list", [])
            if not product_list:
                print("当前页无课程数据，可能已到底。")
                break

            for course in product_list:
                # 提取课程信息
                name = course.get("name", "无") # 课程名称
                cover = course.get("cover", "无")
                short_intro = course.get("short_intro", "无")
                tag_titles = " | ".join(course.get("tag_titles", [])) or "无"
                classify_name = course.get("classify_name", ["无"])[0]
                enroll_play_num = course.get("enroll_play_num", 0)

                # 学校
                org = course.get("org", {})
                university_name = org.get("name", "未知学校")

                # 教师
                teachers = course.get("teacher", [])
                teacher_names = [t.get("name", "") for t in teachers if t.get("name")]
                teacher_names_str = "、".join(teacher_names) if teacher_names else "无"

                # 开课时间
                start_time = "未知"
                sku_class_time = course.get("sku_class_time", [])
                if sku_class_time and isinstance(sku_class_time[0], list) and len(sku_class_time[0]) > 0:
                    start_time = sku_class_time[0][0]

                # 打印到控制台（使用 = 分隔）
                print("=" * 80)
                print(f"   课程名称：{name}")
                print(f"   封面图：{cover}")
                print(f"   学校：{university_name}")
                print(f"   主讲教师：{teacher_names_str}")
                print(f"   分类：{classify_name}")
                print(f"   标签：{tag_titles}")
                print(f"   观看次数：{enroll_play_num}")
                print(f"   开课时间：{start_time}")
                print(f"   简介：{short_intro}")

                # 添加到列表用于保存
                all_courses.append({
                    "课程名称": name,
                    "学校": university_name,
                    "主讲教师": teacher_names_str,
                    "分类": classify_name,
                    "标签": tag_titles,
                    "观看次数": enroll_play_num,
                    "开课时间": start_time,
                    "简介": short_intro,
                    "封面图链接": cover
                })

            sleep(DELAY)  # 延迟 1 秒

        except requests.RequestException as e:
            print(f"网络请求错误: {e}")
        except Exception as e:
            print(f"解析课程数据时出错: {e}")

except KeyboardInterrupt:
    print(f"\n\n用户中断抓取。正在保存已获取的 {len(all_courses)} 门课程...")

finally:
    session.close()

# ================== 保存为 Excel ==================
print(f"\n{'='*80}")
print(f"共获取 {len(all_courses)} 门课程，正在保存为 '{OUTPUT_FILE}'...")
print("=" * 80)

if all_courses:
    df = pd.DataFrame(all_courses)
    try:
        # 如果文件已存在，先删除
        if os.path.exists(OUTPUT_FILE):
            os.remove(OUTPUT_FILE)
        df.to_excel(OUTPUT_FILE, index=False)
        print(f"数据已成功保存至: '{OUTPUT_FILE}'")
    except Exception as e:
        print(f"保存 Excel 失败: {e}")
else:
    print("没有获取到任何课程数据。")

print("=" * 80)