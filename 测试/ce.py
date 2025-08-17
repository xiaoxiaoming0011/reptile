import re

# 1. 正则表达式字符串a = 'Beautiful, is; beo12ktter*than\nugly'进行分割，
# 分割字符有（分号，逗号，\n，星号，12）

a = "Beautiful, is; beo12ktter*than\nugly"
split_chars = [",", ";", "\n", "*", "12"]  # 逗号，分号，换行符，星号，数字12
result = re.split("|".join(map(re.escape, split_chars)), a)  # 使用正则表达式分割字符串
print(result)

# 2. 字符串"123abwe789ghl34abweBYUE89"

s = "123abwe789ghl34abweBYUE89"

# (1) 字符串的长度
length = len(s)
print(f'字符串的长度为:{length}')

# (2) “we”出现的次数。
count_we = s.count("we")
print(count_we)

# (3) “ab”的在该字符串中的位置（下标5开始查找）。
index_ab = s.find("ab", 5)
print(f'“ab”的在该字符串中的位置:{index_ab}')

# (4) 切片索引出子串“789ghl34”。
substring_789ghl34 = s[6:14]
print(substring_789ghl34)

# (5) 字符串中的字母全部转换成大写。
uppercase_s = s.upper()
print(f'字母大写:{uppercase_s}')

# (6) 字符串中的字母全部转换成小写。
lowercase_s = s.lower()
print(f'字母小写:{lowercase_s}')



'''过滤空格'''
trs = 'ajh kajd jkkahj lsajdkadd h    haksd '
print(trs.replace(' ', '')) # 去掉所有空格

'''输入一行字符，统计出字符的个数'''
s = input('请输入一行字符：')
print('输入的字符个数为：', len(s))
'''输入一行字符，分别统计出其中英文字母、空格、数字和其它字符的个数'''
s = input('请输入一行字符：')
print('英文字母个数：', len(re.findall(r'[a-zA-Z]', s)))
print('空格个数：', len(re.findall(r' ', s)))
print('数字个数：', len(re.findall(r'\d', s)))