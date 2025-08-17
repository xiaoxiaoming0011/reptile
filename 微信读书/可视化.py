import pandas as pd
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 1. 数据准备
df = pd.read_excel('微信读书书籍信息.xlsx')


plt.figure(figsize=(10, 5))
df_sorted = df.sort_values('今日阅读量', ascending=True)
colors = ['#4B8BBE' if x != df_sorted['今日阅读量'].max() else '#FF6B6B' for x in df_sorted['今日阅读量']]

plt.barh(df_sorted['书名'], df_sorted['今日阅读量'], color=colors)
plt.title('书籍今日阅读量排行', fontsize=14, pad=20)
plt.xlabel('阅读量', fontsize=12)
plt.grid(axis='x', linestyle='--', alpha=0.5)

# 仅标注最高值
max_idx = df_sorted['今日阅读量'].idxmax()
plt.text(df_sorted.loc[max_idx, '今日阅读量']*0.95,
         df_sorted.index.get_loc(max_idx),
         f"{df_sorted.loc[max_idx, '今日阅读量']:,}",
         ha='right', va='center', color='white', fontweight='bold')

plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 6))
sizes = df['今日阅读量']/100  # 按比例缩放气泡大小

scatter = plt.scatter(df['价格'], df['今日阅读量'],
                     s=sizes, alpha=0.7, color='#4B8BBE')

plt.title('价格与阅读量关系', fontsize=14)
plt.xlabel('价格 (元)', fontsize=12)
plt.ylabel('阅读量', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.3)

# 仅用图例表示大小关系
handles, _ = scatter.legend_elements(prop="sizes", alpha=0.6)
labels = [f"{int(size*100):,}" for size in [min(sizes), max(sizes)]]
plt.legend(handles, labels, title="阅读量", bbox_to_anchor=(1.05, 1))

plt.tight_layout()
plt.show()

author_reads = df.groupby('作者')['今日阅读量'].sum()

plt.figure(figsize=(6, 6))
plt.pie(author_reads, labels=author_reads.index,
        autopct='%1.1f%%', startangle=90,
        colors=['#4B8BBE', '#FF6B6B'],
        wedgeprops={'linewidth': 1, 'edgecolor': 'white'})

plt.title('作者作品阅读量占比', fontsize=14, pad=20)
plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 2))
plt.boxplot(df['价格'], vert=False, widths=0.6, patch_artist=True,
            boxprops=dict(facecolor='#4B8BBE', alpha=0.7))

plt.title('书籍价格分布', fontsize=14, pad=20)
plt.xlabel('价格 (元)', fontsize=12)
plt.yticks([])
plt.grid(axis='x', linestyle='--', alpha=0.5)

# 标记中位数
median = df['价格'].median()
plt.scatter(median, 1, color='red', s=50, zorder=3)
plt.text(median+0.5, 1, f'中位数:{median:.1f}元',
         va='center', fontsize=10)

plt.tight_layout()
plt.show()
