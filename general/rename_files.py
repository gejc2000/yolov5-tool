"""
author: 李青云
date: 2024-09-13
description: 重命名文件夹下的所有文件，添加前缀和后缀
"""
import os
import argparse
from tqdm import tqdm


def rename_files(args):
    # 遍历文件夹下的所有文件
    for root, dirs, files in tqdm(os.walk(args.folder_path)):
        files.sort()
        for file in files:
            file_path = os.path.join(root, file) # 获取文件的完整路径
            file_name = os.path.splitext(file)[0] # 获取文件的文件名
            file_ext = os.path.splitext(file)[1] # 获取文件的扩展后缀
            new_file_name = f"{args.prefix}_{file_name}_{args.postfix}{file_ext}" # 生成新的文件名
            new_file_path = os.path.join(root, new_file_name) # 生成新的文件路径
            if os.path.exists(new_file_path): # 判断新的文件路径是否已经存在
                print(f"File {new_file_path} already exists, skipping...") # 如果新的文件路径已经存在，则跳过该文件
            else:
                os.rename(file_path, new_file_path) # 重命名文件
                print(f"Renamed {file_path} to {new_file_path}") # 打印重命名信息


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--folder_path', type=str, default=None, help="待处理文件的文件夹路径")
    parser.add_argument('--prefix', type=str, default=None, help="文件名前缀")
    parser.add_argument('--postfix', type=str, default=None, help="文件名后缀")
    args = parser.parse_args()
    return args

if __name__ == '__main__':
    args = parse_args()
    args.folder_path = "sftp://192.168.1.166/home/ubuntu/liuting/data/Detection/renbao_empty/img"  # 文件夹路径
    args.prefix = "prefix"  # 前缀
    args.postfix = "postfix"  # 后缀
    rename_files(args)