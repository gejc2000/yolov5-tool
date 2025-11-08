

import os
import glob

def get_all_files(folder_path):
    all_files = []
    #os.walk()函数会遍历文件夹中的所有文件和子文件夹
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            all_files.append(os.path.join(root, file))
    return all_files

def save_to_txt(file_paths, txt_path):
    #with open(txt_path, 'w') as f:语句打开文件，确保文件在操作完成后正确关闭。
    with open(txt_path, 'w') as f:
        for file_path in file_paths:
            f.write(file_path + '\n')

folder_path = '/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/yolo_train/val'  # 替换为你的文件夹路径
all_files = glob.glob(os.path.join(folder_path, '*.jpg'))  # 假设文件夹中只有jpg文件
txt_path = '/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/yolo_train/val.txt'  # 替换为你要保存的txt文件路径


save_to_txt(all_files, txt_path)
