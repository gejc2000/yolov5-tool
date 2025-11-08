from lxml import etree
import os
from tqdm import tqdm
import xml.etree.ElementTree as ET
import shutil
import argparse

def remove_tags(xml_path, tag_name):
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()

        # 删除指定类别所有标签
        objects = root.findall('object')
        for object in objects:
            object_name = object.find('name').text
            if object_name == tag_name:
                root.remove(object)

        # 保存修改后的.xml文件
        ET.ElementTree(root).write(xml_path, encoding='utf-8', xml_declaration=True)
    except:
        print("error:",xml_path)
        if args.remove_error:
            os.remove(xml_path)


def main(args,tag_name):
    for filename in tqdm(os.listdir(args.xml_folder)):
        xml_path = os.path.join(args.xml_folder, filename)
        remove_tags(xml_path,tag_name)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--xml_folder', type=str, default=None, help="xml文件夹路径")
    parser.add_argument('--tag_name_list', type=list, default=None, help="标签名列表")
    parser.add_argument('--remove_error', type=bool, default=None, help="是否删除错误文件")
    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    args.xml_folder = '/media/chaosin/b151222f-8949-447d-ac59-672f3ce3103c/data/tmp/xmls'  # 请替换为你的.xml文件路径
    args.tag_name_list = ['fire']  # 请替换为你要删除的标签名
   
    for tag_name in args.tag_name_list:
        main(args, tag_name)












