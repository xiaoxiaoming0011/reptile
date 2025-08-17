import pandas as pd
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 1. 数据准备
df = pd.read_excel('网易云热歌评论.xlsx')
df['评论时间'] = pd.to_datetime(df['评论时间'])
df['小时'] = df['评论时间'].dt.hour
df['星期'] = df['评论时间'].dt.day_name()

# 2. 创建画布
plt.figure(figsize=(18, 24))

# ================== 3. 24小时评论分布 - 折线面积图 ==================
plt.subplot(4, 2, 1)
hourly_counts = df['小时'].value_counts().sort_index()
plt.plot(hourly_counts.index, hourly_counts.values, marker='o', color='#1f77b4', linewidth=2)
plt.fill_between(hourly_counts.index, hourly_counts.values, color='#1f77b4', alpha=0.2)
plt.title('24小时内评论数量变化趋势', fontsize=12, pad=10)
plt.xlabel('小时')
plt.ylabel('评论数量')
plt.xticks(range(0, 24, 2))
plt.grid(True, linestyle='--', alpha=0.6)

# ================== 4. 地区分布 - 水平条形图 ==================
plt.subplot(4, 2, 2)
location_counts = df['位置'].value_counts().head(10)
location_counts.sort_values().plot(kind='barh', color='#ff7f0e')
plt.title('评论数量最多的前10个地区', fontsize=12, pad=10)
plt.xlabel('评论数量')
plt.ylabel('地区')
plt.grid(axis='x', linestyle='--', alpha=0.6)

# ================== 5. 点赞数分布 - 箱线图 ==================
plt.subplot(4, 2, 3)
plt.boxplot(df['点赞数'], vert=False, patch_artist=True,
           boxprops=dict(facecolor='#2ca02c', color='darkgreen'),
           whiskerprops=dict(color='darkgreen'),
           capprops=dict(color='darkgreen'),
           medianprops=dict(color='white'))
plt.title('点赞数分布箱线图', fontsize=12, pad=10)
plt.xlabel('点赞数')
plt.yticks([])
plt.grid(axis='x', linestyle='--', alpha=0.6)

# ================== 6. 点赞数与回复数关系 - 散点图 ==================
plt.subplot(4, 2, 4)
plt.scatter(df['点赞数'], df['回复数'], alpha=0.5, color='#9467bd')
plt.title('点赞数与回复数关系', fontsize=12, pad=10)
plt.xlabel('点赞数')
plt.ylabel('回复数')
plt.grid(True, linestyle='--', alpha=0.6)

# ================== 7. 评论时间热力图 ==================
plt.subplot(4, 2, 5)
heatmap_data = pd.crosstab(df['小时'], df['星期'])
plt.imshow(heatmap_data, cmap='YlOrRd', aspect='auto')
plt.colorbar(label='评论数量')
plt.title('评论时间热力图(小时×星期)', fontsize=12, pad=10)
plt.xlabel('星期')
plt.ylabel('小时')
plt.xticks(range(7), ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
plt.yticks(range(0, 24, 2))

# ================== 8. 点赞数TOP10气泡图 ==================
plt.subplot(4, 2, 6)
top_likes = df.nlargest(10, '点赞数')
scatter = plt.scatter(top_likes['位置'], top_likes['点赞数'],
                     s=top_likes['点赞数']*0.5,
                     c=top_likes['回复数'],
                     cmap='viridis', alpha=0.7)
plt.colorbar(scatter, label='回复数')
plt.title('点赞数TOP10评论(气泡大小=点赞数)', fontsize=12, pad=10)
plt.xlabel('地区')
plt.ylabel('点赞数')
plt.xticks(rotation=45)
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('网易云热歌评论可视化.png', dpi=300, bbox_inches='tight')
plt.show()

# 9. 输出点赞数最高的评论
print("\n点赞数最高的前10条评论:")
print(df.nlargest(10, '点赞数')[['评论内容', '点赞数', '位置']].to_string(index=False))