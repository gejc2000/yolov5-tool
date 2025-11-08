from lxml import etree
import os
from tqdm import tqdm
import xml.etree.ElementTree as ET
import shutil
import argparse

def empty_xml(file_path):
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()
        if not root.findall('object'):
            return None
    except:
        print(f'删除错误文件: {file_path}')
        return True


def main(args):
    for filename in tqdm(os.listdir(args.xml_folder)):
        xml_path = os.path.join(args.xml_folder, filename)
        if empty_xml(xml_path):
            if args.remove_move:
                if not os.path.exists(os.path.join(args.xml_folder, 'error')):
                    os.makedirs(os.path.join(args.xml_folder, 'error'))
                shutil.move(xml_path, os.path.join(args.remove_move, 'error', filename))
            else:
                os.remove(xml_path)
            

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--xml_folder', type=str, default=None, help="xml文件夹路径")
    parser.add_argument('--move', type=bool, default=True, help="删除或移动文件")
    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    args.xml_folder = '/home/ubuntu/liuting/data/Detection/helmet_all/Annotations/xmls'  # 请替换为你的.xml文件路径
    args.move = True 
    main(args)












