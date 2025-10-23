import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import jieba
import re
import os
from datetime import datetime
from collections import Counter


INPUT_FILE = "courses.xlsx"
STOPWORDS = {'课程', '学习', '介绍', '内容', '包括', '通过', '了解', '掌握', '学生', '可以', '进行', '分析', '方法', '理论'}

# 检查文件是否存在
if not os.path.exists(INPUT_FILE):
    print(f"文件 '{INPUT_FILE}' 不存在，请先运行爬虫脚本生成数据。")
    exit()

try:
    df = pd.read_excel(INPUT_FILE)
except Exception as e:
    print(f"读取 Excel 文件失败: {e}")
    exit()

if df.empty:
    print(" Excel 文件为空，无法进行可视化。")
    exit()

print(f"成功加载 {len(df)} 条课程数据，开始可视化...")

# 数据清洗
df['观看次数'] = pd.to_numeric(df['观看次数'], errors='coerce').fillna(0).astype(int)
df['开课时间'] = pd.to_datetime(df['开课时间'], errors='coerce')

# 设置中文字体（matplotlib 显示中文）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False


# ========================================
# 分类统计图：各类别课程数量（柱状图）
# ========================================
plt.figure(figsize=(10, 6))
category_count = df['分类'].value_counts().head(10)  # Top 10
category_count.plot(kind='bar', color='skyblue', edgecolor='navy')
plt.title(' 各类别课程数量统计（Top 10）', fontsize=16)
plt.xlabel('课程分类', fontsize=12)
plt.ylabel('课程数量', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()


# ========================================
# 观看次数分布图（直方图）
# ========================================
plt.figure(figsize=(10, 6))
plt.hist(df['观看次数'], bins=30, color='lightcoral', alpha=0.7, edgecolor='darkred')
mean_views = df['观看次数'].mean()
plt.axvline(mean_views, color='red', linestyle='--', label=f'平均观看次数: {int(mean_views):,}')
plt.title(' 课程观看次数分布', fontsize=16)
plt.xlabel('观看次数', fontsize=12)
plt.ylabel('频次（课程数）', fontsize=12)
plt.legend()
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()


# ========================================
#  开课时间趋势图（按月统计）
# ========================================
df_valid_date = df.dropna(subset=['开课时间']).copy()
df_valid_date['开课月份'] = df_valid_date['开课时间'].dt.to_period('M')
monthly_trend = df_valid_date['开课月份'].value_counts().sort_index()

# 转为字符串索引
monthly_trend.index = monthly_trend.index.astype(str)

plt.figure(figsize=(12, 6))
monthly_trend.plot(kind='bar', color='seagreen', alpha=0.8, edgecolor='darkgreen')
plt.title(' 按月开课数量趋势', fontsize=16)
plt.xlabel('开课月份', fontsize=12)
plt.ylabel('开课数量', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ========================================
text = ' '.join(df['简介'].astype(str).tolist())

# 中文分词
words = jieba.cut(text)
words_clean = [
    w.strip() for w in words
    if len(w.strip()) > 1
    and re.match(r'^[\u4e00-\u9fa5a-zA-Z]+$', w)
    and w not in STOPWORDS
]
text_clean = ' '.join(words_clean)

if not text_clean.strip():
    print(" 简介文本为空，无法生成词云。")
else:
    # 查找或指定中文字体路径
    def get_chinese_font_path():
        """获取一个可用的中文字体路径"""
        if os.name == 'nt':  # Windows
            fonts = [
                "C:/Windows/Fonts/simhei.ttf",      # 黑体
                "C:/Windows/Fonts/msyh.ttc",        # 微软雅黑
                "C:/Windows/Fonts/simsun.ttc",      # 宋体
            ]
            for f in fonts:
                if os.path.exists(f):
                    return f
        elif os.name == 'posix':
            if os.path.exists("/System/Library/Fonts/PingFang.ttc"):
                return "/System/Library/Fonts/PingFang.ttc"
            if os.path.exists("/usr/share/fonts/truetype/wqy/wqy-zenhei.ttf"):
                return "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttf"
        return None  # 让 WordCloud 尝试默认字体

    font_path = get_chinese_font_path()
    if font_path:
        print(f" 使用字体: {font_path}")
    else:
        print(" 未找到明确的中文字体，将尝试系统默认字体...")

    try:
        wc = WordCloud(
            font_path=font_path,
            width=800,
            height=400,
            background_color='white',
            max_words=150,
            colormap='viridis',
            collocations=False,
            random_state=42,
            contour_width=0.5,
            contour_color='steelblue'
        ).generate(text_clean)

        plt.figure(figsize=(15, 8))
        plt.imshow(wc, interpolation='bilinear')
        plt.axis('off')
        plt.title('课程简介关键词词云', fontsize=20)
        plt.tight_layout()
        plt.show()

        print(" 所有可视化已完成！")

    except Exception as e:
        print(f" 词云图生成失败: {e}")
        print(" 建议安装 pyecharts 版本避免字体问题（见下方提示）")