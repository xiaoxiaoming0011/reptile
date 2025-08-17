# 导包 数据可视化

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import jieba

plt.rcParams['font.family'] = 'SimHei'
# 读取数据
df = pd.read_excel("腾讯招聘信息100_cleaned.xlsx")
# 显示前几行数据
print(df.head())

# 查看位置名称在深圳，的数据
df_shenzhen = df[df['位置名称'].str.contains('深圳', na=False)]
# 显示前几行数据
print(df_shenzhen.head())

# 1: 岗位地理分布 (中国境内的主要位置)
plt.figure(figsize=(10, 6))
location_counts = df['位置名称'].value_counts().head(10)
sns.barplot(x=location_counts.index, y=location_counts.values)
plt.title('按位置划分的岗位数量 (前10)', fontsize=16)
plt.xlabel('位置名称', fontsize=12)
plt.ylabel('岗位数量', fontsize=12)
plt.xticks(rotation=45, ha='right')  # 旋转X轴标签，防止重叠
plt.tight_layout()  # 自动调整布局，防止标签被截断
plt.show()

# 2: 岗位类别分布
plt.figure(figsize=(8, 8))
category_counts = df['类别名称'].value_counts()
# 如果清洗后出现NaN/空类别，将其过滤掉
category_counts = category_counts[category_counts.index.notna()]
plt.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%', startangle=140, pctdistance=0.85,
        wedgeprops={'edgecolor': 'black'})
plt.title('岗位类别分布', fontsize=16)
plt.axis('equal')  # 确保饼图是圆形
plt.tight_layout()
plt.show()

# 3: 岗位经验分布
plt.figure(figsize=(9, 5))
sns.countplot(x='经验条件', data=df, hue='经验条件', palette='magma', legend=False)
plt.title('岗位经验条件分布', fontsize=16)
plt.xlabel('经验条件', fontsize=12)
plt.ylabel('岗位数量', fontsize=12)
plt.tight_layout()
plt.show()

# 4: 按产品划分的岗位数量 (前10个产品，排除Null)
plt.rcParams['font.family'] = 'SimHei'
plt.figure(figsize=(12, 6))
# 从产品名称中删除Null值再进行计数
product_counts = df['产品名称'].dropna().value_counts().head(10).sort_values(ascending=False)
sns.barplot(x=product_counts.index, y=product_counts.values, hue=product_counts.index, palette='coolwarm', legend=False)
plt.title('按产品划分的岗位数量 (前10)', fontsize=16)
plt.xlabel('产品名称', fontsize=12)
plt.ylabel('岗位数量', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# 5: 类别与位置热力图 (前5个类别，前5个位置)
# 筛选出前N个类别和位置，以便热力图更具可读性
top_categories = df['类别名称'].value_counts().head(5).index
top_locations = df['位置名称'].value_counts().head(5).index

df_filtered_heatmap = df[df['类别名称'].isin(top_categories) & df['位置名称'].isin(top_locations)]

# 创建用于热力图的透视表
# 使用 'size' 来计算每个交叉点的出现次数
heatmap_data = df_filtered_heatmap.pivot_table(index='类别名称', columns='位置名称', aggfunc='size', fill_value=0)
plt.figure(figsize=(10, 7))
sns.heatmap(heatmap_data, annot=True, fmt='d', cmap='Blues', linewidths=.5)
plt.title('岗位类别与位置分布热力图 (前5类别与位置)', fontsize=16)
plt.xlabel('位置名称', fontsize=12)
plt.ylabel('类别名称', fontsize=12)
plt.tight_layout()
plt.show()

# 1. 文本处理和词频统计 ---
# 将所有责任描述合并成一个字符串
text = ' '.join(df['责任'].astype(str).tolist())

# 2. 使用 jieba 进行中文分词
words = jieba.cut(text, cut_all=False)
word_list = ' '.join(words)

# 3. 计算词频
from collections import Counter

word_counts = Counter(word_list.split())

# 3. 生成词云
font_path = 'simhei.ttf'
wc = WordCloud(
    font_path=font_path,
    background_color='white',
    width=800,
    height=400,
    max_words=100,  # 可以调整最大显示的词语数量
    relative_scaling=0.5,  # 调整词语大小的相对比例
    random_state=1,
    collocations=False  # 避免将两个词作为一个词显示
).generate_from_frequencies(word_counts)

# 4. 显示词云
plt.figure(figsize=(10, 5))
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
plt.tight_layout(pad=0)
plt.show()
print("代码执行完毕，词云已显示。")
