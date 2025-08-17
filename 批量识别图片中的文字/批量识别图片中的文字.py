import os
from PIL import Image
import pytesseract

# 如果 Tesseract 没有被添加到环境变量中，你需要指定其可执行文件的完整路径
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def batch_recognize_images(image_folder):
    for image_file in os.listdir(image_folder):
        if image_file.lower().endswith(('.png', '.jpg', '.jpeg')):
            image_path = os.path.join(image_folder, image_file)
            # 打开图片并进行 OCR 识别
            try:
                with Image.open(image_path) as img:
                    text = pytesseract.image_to_string(img)
                    print(f"识别图片：{image_path}")
                    print("识别结果：")
                    print(text)
                    print("识别完成。\n")
            except Exception as e:
                print(f"无法打开或处理图片 {image_path}，错误信息: {e}")

# 使用函数，传入包含图片的文件夹路径
batch_recognize_images('D:\\tu')