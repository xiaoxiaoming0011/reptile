import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from math import pi

# 设置中文显示
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False

# 读取Excel文件
try:
    df = pd.read_excel('人气创作_20250624_223922.xlsx')
except FileNotFoundError:
    raise FileNotFoundError("未找到Excel文件，请确认文件路径和名称是否正确")

# 数据预处理 - 从点赞回复列提取数据
# 示例格式："128赞 · 15回复"
df[['点赞数', '回复数']] = df['点赞回复'].str.extract(r'(\d+)赞 · (\d+)回复').astype(int)

# 添加小时列（如果时间列存在）
if '时间' in df.columns:
    df['发布时间'] = pd.to_datetime(df['时间'])
    df['小时'] = df['发布时间'].dt.hour + df['发布时间'].dt.minute / 60

# 创建简短标题
df['简短标题'] = df['内容标题'].str.slice(0, 10) + '...'

# 可视化：热力图
plt.figure(figsize=(10, 6))
try:
    heatmap_data = df[['简短标题', '点赞数', '回复数']].groupby('简短标题').sum()
    sns.heatmap(heatmap_data, annot=True, fmt="d", cmap="YlGnBu")
    plt.title('帖子互动数据热力图')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.show()
except Exception as e:
    print(f"热力图生成失败: {str(e)}")

# 可视化：雷达图
if all(col in df.columns for col in ['点赞数', '回复数', '小时']):
    plt.figure(figsize=(8, 8))
    ax = plt.subplot(111, polar=True)
    ax.set_theta_offset(pi / 2)
    ax.set_theta_direction(-1)

    categories = ['点赞数', '回复数', '小时']
    N = len(categories)
    angles = [n / float(N) * 2 * pi for n in range(N)]
    angles += angles[:1]

    for i, row in df.iterrows():
        values = row[['点赞数', '回复数', '小时']].tolist()
        values += values[:1]
        ax.plot(angles, values, linewidth=1, linestyle='solid', label=row['简短标题'])
        ax.fill(angles, values, alpha=0.1)

    plt.xticks(angles[:-1], categories)
    plt.yticks(color="grey", size=8)
    plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
    plt.title('帖子多维数据雷达图', size=11)
    plt.show()
else:
    print("缺少必要列，跳过雷达图生成")

# 可视化：气泡图
if all(col in df.columns for col in ['小时', '点赞数', '回复数']):
    plt.figure(figsize=(12, 8))
    scatter = plt.scatter(
        x=df['小时'],
        y=df['点赞数'],
        s=df['回复数'] * 10,
        c=df.index,
        alpha=0.6,
        cmap='viridis'
    )

    for i, row in df.iterrows():
        plt.annotate(row['简短标题'],
                     (row['小时'], row['点赞数']),
                     textcoords="offset points",
                     xytext=(0, 10),
                     ha='center')

    plt.colorbar(scatter, label='帖子索引')
    plt.xlabel('发布时间（24小时制）')
    plt.ylabel('点赞数')
    plt.title('动态气泡图（大小=回复数）')
    plt.grid(True)
    plt.show()
else:
    print("缺少必要列，跳过气泡图生成")

print("可视化处理完成")