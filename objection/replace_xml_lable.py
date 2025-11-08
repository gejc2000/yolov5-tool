from lxml import etree
import os
from tqdm import tqdm
import xml.etree.ElementTree as ET
import shutil
import argparse

def replcae_tags(xml_path):
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()

        # 删除指定类别所有标签
        objects = root.findall('object')
        for object in objects:
            if object.find('name').text == args.ori_tag:
                object.find('name').text = args.new_tag

        # 保存修改后的.xml文件
        ET.ElementTree(root).write(xml_path, encoding='utf-8', xml_declaration=True)
    except:
        print("error:",xml_path)
        if args.remove_error:
            os.remove(xml_path)


def main(args):
    for filename in tqdm(os.listdir(args.xml_folder)):
        xml_path = os.path.join(args.xml_folder, filename)
        replcae_tags(xml_path)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--xml_folder', type=str, default=None, help="xml文件夹路径")
    parser.add_argument('--ori_tag', type=str, default=None, help="原始标签")
    parser.add_argument('--new_tag', type=str, default=None, help="新标签")
    parser.add_argument('--remove_error', type=bool, default=None, help="是否删除错误文件")
    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    args.xml_folder = '/media/chaosin/b151222f-8949-447d-ac59-672f3ce3103c/data/tmp/Cigarette/Annotations/open_new'  # 请替换为你的.xml文件路径
    args.ori_tag = 'smoke'  # 请替换为你要删除的标签
    args.new_tag = 'tmp'  # 请替换为你要添加的标签
    main(args)












