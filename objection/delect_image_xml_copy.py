"""
代码功能：删除指定images文件夹和xml文件夹下多余的文件，确保images和xml文件夹中的文件一一对应。
人员：李青云
"""

import os
import glob
import xml.etree.ElementTree as ET
from tqdm import tqdm
import shutil
import argparse


def convert_path_to_filename(file_paths):
    """
    将文件路径转换为文件名
    :param file_paths: 文件路径列表
    :return: 文件名列表
    """
    file_names = []
    for path in file_paths:
        # 获取文件名
        file_name = os.path.basename(path)
        file_name = os.path.splitext(file_name)[0]  # 去除文件扩展名
        file_names.append(file_name)
    return file_names

def find_unique_files(list1, list2):
    # 创建一个字典来存储每个文件名的出现次数
    file_count = {}

    # 统计每个文件名的出现次数
    for file_path in list1 + list2:
        file_name = file_path.split('/')[-1][:-4]  # 获取文件名
        if file_name in file_count:
            file_count[file_name] += 1
        else:
            file_count[file_name] = 1

    # 找出只出现一次的文件名
    unique_files = [file_name for file_name, count in file_count.items() if count == 1]

    return unique_files


def main(args):
    """
    功能：删除指定images文件夹和xml文件夹下多余的文件，确保images和xml文件夹中的文件一一对应。
    输入：
        images_path：图片文件夹路径
        labels_path：xml标签文件夹路径
    输出：
        无
    """    

    label_path_list = glob.glob(os.path.join(args.labels_path, '*.xml'))
    image_path_list = glob.glob(os.path.join(args.images_path, '*.jpg'))
    unique_files = find_unique_files(label_path_list, image_path_list)
    if len(unique_files) == 0:
        print("没有多余的文件")
    else:
        print(f"找到 {len(unique_files)} 个多余的文件")

    # 删除多余的xml文件和jpg文件
    for file_name in tqdm(unique_files):
        if os.path.join(args.images_path, file_name + '.jpg') in image_path_list:
            os.remove(os.path.join(args.images_path, file_name + '.jpg'))
            print(f'删除文件: {os.path.join(args.images_path, file_name + ".jpg")}')
        else:
            os.remove(os.path.join(args.labels_path, file_name + '.xml'))
            print(f'删除文件: {os.path.join(args.labels_path, file_name + ".xml")}')


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--images_path', type=str, default=None, help="图片文件夹路径")
    parser.add_argument('--labels_path', type=str, default=None, help="标签文件夹路径")
    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    args.labels_path = '/home/ubuntu/liuting/data/Detection/Work_clothes/Annotations/xmls'
    args.images_path = '/home/ubuntu/liuting/data/Detection/Work_clothes/JPEGImages'
    main(args)
