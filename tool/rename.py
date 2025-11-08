import os

# 指定文件夹路径
folder_path = '/home/ubuntu/liuting/data/val2017'

# 遍历文件夹中的所有文件
for filename in os.listdir(folder_path):
    # 构建完整的文件路径
    old_file = os.path.join(folder_path, filename)
    
    # 检查是否为文件（排除子文件夹）
    if os.path.isfile(old_file):
        # 构建新的文件名
        # 这里假设你想要在文件名前添加一个前缀
        new_file = os.path.join(folder_path, 'mask_' + filename)
        
        # 尝试重命名文件
        try:
            os.rename(old_file, new_file)
            print(f'文件已成功重命名为: {new_file}')
        except Exception as e:
            print(f'重命名文件时出错: {e}')

