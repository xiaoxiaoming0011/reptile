import re
import pandas as pd
# 读取数据
df = pd.read_excel("腾讯招聘信息100.xlsx")
print(df.head())
# 数据大小
print(df.shape)
# 查看索引 数据类型 内存信息
print(df.info())
# 统计空值数据
print(df.isnull().sum())
# 输出包含空值的行
print(df[df.isnull().any(axis=1)])

# 用null字符串填充空值
df.fillna("null", inplace=True)
print(df.isnull().sum())

# 删除重复行
df.drop_duplicates(inplace=True)
#查看
print(df.head(10))
# 重置索引
def clean_experience(experience):
    # 使用正则表达式删除“工作经验”字样
    return re.sub(r'工作经验', '', experience)
# 应用清洗函数
df['经验条件'] = df['经验条件'].apply(clean_experience)
# 查看清洗后的数据
print(df['经验条件'].head(10))

#保存
# df.to_excel("腾讯招聘信息100_cleaned.xlsx", index=False)
