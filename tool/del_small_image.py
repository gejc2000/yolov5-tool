from PIL import Image
import os

def remove_small_images(directory, min_width=50, min_height=100):
    # 遍历指定目录中的所有文件
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)
        
        # 检查文件是否为图片
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff')):
            try:
                with Image.open(file_path) as img:
                    width, height = img.size
                    
                    # 如果图片的宽或高小于指定值，则删除图片
                    if width < min_width or height < min_height:
                        os.remove(file_path)
                        print(f"Deleted {file_path} (Width: {width}, Height: {height})")
            except Exception as e:
                print(f"Error processing {file_path}: {e}")

# 指定图片所在的目录
directory = '/home/ubuntu/liuting/data/badge_img'

# 调用函数
remove_small_images(directory)
