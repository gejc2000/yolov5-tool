import os
import xml.etree.ElementTree as ET
from tqdm import tqdm
from lxml import etree
import shutil
import argparse


def main(args):
    for filename in tqdm(os.listdir(args.xml_folder)):
        xml_path = os.path.join(args.xml_folder, filename)
        try:
            tree = ET.parse(xml_path)
            ET.indent(tree, '  ')
            root = tree.getroot()
            size = root.find('size')
            img_width = int(size.find('width').text)
            img_height = int(size.find('height').text)
            large_size = max(img_width, img_height)
            ratio = large_size / args.standard_size
            remove_size = args.remove_size * ratio

            objects = root.findall('object')
            for object in objects:
                box = object.findall('bndbox')[0]
                # 计算标签框的面积
                xmin = int(float(box.find('xmin').text))
                ymin = int(float(box.find('ymin').text))
                xmax = int(float(box.find('xmax').text))
                ymax = int(float(box.find('ymax').text))
                width = xmax - xmin
                height = ymax - ymin

                if width <= remove_size or height <= remove_size:
                    
                    print("删除标签", object.find('name').text)
                    print(xml_path)
                    root.remove(object)

            ET.ElementTree(root).write(xml_path, encoding='utf-8', xml_declaration=True)

        except:
            print("解析xml文件出错")
            print(xml_path)
            os.remove(xml_path)
    

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--xml_folder', type=str, default=None, help="xml文件夹路径")
    parser.add_argument('--remove_size', type=int, default=None, help="删除小于该尺寸的标签")
    parser.add_argument('--standard_size', type=int, default=None, help="标准尺寸")
    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    args.xml_folder = '/home/ubuntu/liuting/data/Detection/Headshoulder/Input/quarter_view/Annotations/xmls'
    args.remove_size = 8
    args.standard_size = 640
    main(args)