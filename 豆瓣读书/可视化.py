import pandas as pd
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.family'] = 'SimHei'

# 读取数据
df = pd.read_excel('豆瓣读书评论.csv')

# 1. 推荐度分布（使用计数柱状图）
plt.figure(figsize=(8, 5))
df['用户推荐度'].value_counts().plot(kind='bar', color='skyblue')
plt.title('用户推荐度分布')
plt.xlabel('推荐等级')
plt.ylabel('评论数量')
plt.xticks(rotation=0)
plt.show()

# 2. 评论时间线
plt.figure(figsize=(10, 5))
df['评论时间'] = pd.to_datetime(df['评论时间'])
df.set_index('评论时间').resample('ME').size().plot(kind='line', marker='o')
plt.title('评论发布时间分布')
plt.ylabel('评论数量')
plt.grid(True)
plt.show()
