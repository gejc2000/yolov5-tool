import os
import cv2
import xml.etree.ElementTree as ET
from tqdm import tqdm
import argparse
from lxml import etree



def save_image(image, save_path):
    cv2.imwrite(save_path, image)

def main(args):
    for root, dirs, files in os.walk(args.xml_folder):
        files.sort()
        for xml_name in tqdm(files):
            xml_path = os.path.join(args.xml_folder, xml_name)
            try:
                tree = ET.parse(xml_path)
                ET.indent(tree, '  ')
                root = tree.getroot()
                ET.ElementTree(root).write(xml_path, encoding='utf-8', xml_declaration=True)
            except:
                print("error:",xml_path)
                if args.remove_error:
                    os.remove(xml_path)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--xml_folder', type=str, default=None, help="xml文件夹路径")
    parser.add_argument('--remove_error', type=bool, default=None, help="是否删除错误文件")
    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    args.xml_folder = '/home/ubuntu/liuting/data/Detection/Headshoulder/Input/quarter_view/Annotations/xmls'
    main(args)








