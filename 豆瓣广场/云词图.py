import pandas as pd
import matplotlib.pyplot as plt
import jieba
from wordcloud import WordCloud

plt.rcParams['font.family'] = 'SimHei'

# 读取数据
df = pd.read_excel('人气创作_20250624_223922.xlsx')

# 合并所有评论内容
text = ' '.join(df['内容标题'].dropna().astype(str))

# 使用jieba分词
word_list = jieba.cut(text)
word_text = ' '.join(word_list)

wordcloud = WordCloud(
    font_path='simhei.ttf',
    width=800,
    height=600,
    background_color='white',
    max_words=100
).generate(word_text)

# 显示词云
plt.figure(figsize=(12, 8))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('评论内容词云')
plt.tight_layout()
plt.savefig('人气创作评论分析.png', dpi=300, bbox_inches='tight')
plt.show()

