import os

def find_files(start_path):
    for root, dirs, files in os.walk(start_path):
        for file in files:
            file_path = os.path.join(root, file)
            print(file_path)
            # 在这里你可以添加更多的逻辑来处理每一个文件
            # 例如：检查文件类型、移动/复制文件等

# 调用函数并传入起始路径
try:
    find_files('D:\\')
except PermissionError as e:
    print(f"由于权限问题无法访问 {e.filename}.")
except Exception as e:
    print(f"发生了一个错误: {e}")