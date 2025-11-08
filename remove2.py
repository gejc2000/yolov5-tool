# 导入Pillow库，用于图像处理  
from PIL import Image  
  
# 导入imagehash库，用于生成图像哈希  
import imagehash  
  
# 导入os库，用于操作系统功能，如文件路径操作和删除文件  
import os  
  
# 定义一个函数，用于计算文件夹中所有图片的哈希值，并返回一个字典  
# 字典的键是哈希值，值是具有相同哈希值的图片路径列表  
def image_hash_dict(folder_path, hash_size=8):  
    hash_dict = {}  # 初始化一个空字典来存储哈希值和图片路径的映射  
    for root, dirs, files in os.walk(folder_path):  # 遍历指定文件夹及其子文件夹  
        for file in files:  # 遍历当前文件夹中的文件  
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):  # 检查文件是否是图片文件  
                img_path = os.path.join(root, file)  # 构建图片的完整路径  
                try:  
                    with Image.open(img_path) as img:  # 使用Pillow打开图片  
                        img_hash = imagehash.average_hash(img, hash_size=hash_size)  # 计算图片的哈希值  
                        if img_hash in hash_dict:  # 如果哈希值已经在字典中  
                            hash_dict[img_hash].append(img_path)  # 将图片路径添加到对应的哈希值列表中  
                        else:  
                            hash_dict[img_hash] = [img_path]  # 如果哈希值不在字典中，则创建一个新条目  
                except Exception as e:  # 如果在打开或处理图片时发生错误  
                    print(f"Error processing {img_path}: {e}")  # 打印错误信息  
    return hash_dict  # 返回包含哈希值和图片路径的字典  
  
# 调用image_hash_dict函数，并传入图片文件夹的路径  
folder_path = '/home/ubuntu/liuting/data/Detection/top'  
hash_dict = image_hash_dict(folder_path)  
  
# 定义一个函数，用于删除具有相同哈希值的图片中的重复项  
# 参数keep_first决定是否保留每组相似图片中的第一张（True）或最后一张（False）  
def delete_similar_images(hash_dict, keep_first=True):  
    for hash_value, paths in hash_dict.items():  # 遍历哈希字典  
        if len(paths) > 1:  # 如果某个哈希值对应多个图片路径（即存在相似图片）  
            to_delete = paths[1:] if keep_first else paths[:-1]  # 确定要删除的图片路径列表  
            for path in to_delete:  # 遍历要删除的图片路径  
                try:  
                    os.remove(path)  # 删除文件  
                    print(f"Deleted: {path}")  # 打印已删除的文件路径  
                except Exception as e:  # 如果删除时发生错误  
                    print(f"Failed to delete {path}: {e}")  # 打印错误信息  
  
# 调用delete_similar_images函数，并传入之前计算得到的哈希字典  
# 这里选择保留每组相似图片中的第一张  
delete_similar_images(hash_dict)
