import pandas as pd

# 读取 Excel 文件
df = pd.read_excel('E:\\desktop\\z\\国家级奖项.xlsx')

# 获取第一列数据
first_column = df.iloc[:, 0]

# 打印第一列数据
for value in first_column:
    print(value)