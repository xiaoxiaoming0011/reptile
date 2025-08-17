from wordcloud import WordCloud
from stylecloud import gen_stylecloud
from IPython.display import Image  # 如果你在使用 Jupyter Notebook 或者 IPython

# 读取文本文件中的内容
file_path = '/python_crawler/scrape/movieinfo/东方明珠景点评论.txt'

with open(file_path, 'r', encoding='utf-8') as file:
    content = file.read()

# 提取评论内容
start_index = content.find('具体内容:') + len('具体内容:')
end_index = content.find('评论日期:')
comments = content[start_index:end_index].strip()

# 使用 WordCloud 生成词云
wordcloud = WordCloud(font_path='simhei.ttf', width=1000, height=800, max_words=500, max_font_size=80, background_color='white')
wordcloud.generate(comments)

# 将生成的词云图像保存为图片文件
wordcloud.to_file('wordcloud.png')

# 使用 stylecloud 生成风格化的词云图像
gen_stylecloud(
    text=comments, size=(1000, 800), max_words=500, max_font_size=80, font_path='simhei.ttf',
    icon_name='fas fa-smile', output_name='stylecloud.png',
)

# 显示生成的词云图像（如果你在使用 IPython）
Image(filename='stylecloud.png')
