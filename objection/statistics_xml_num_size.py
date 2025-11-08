import os
import xml.etree.ElementTree as ET
from tqdm import tqdm
from lxml import etree
import shutil
import argparse

# def count_labels(xml_folder_path, threshold_small, threshold_large, threshold_remove, size_threshold):
def count_labels(args):
    # 存储类别名称和对应的标签数量
    class_count = {}
    # 存储各类别小中大标签的数量
    class_label_count = {}
    k = 0
    # 遍历xml文件夹中的所有xml文件
    for filename in tqdm(os.listdir(args.xml_folder)):
        xml_path = os.path.join(args.xml_folder, filename)
        try:
            xml_tree = ET.parse(xml_path)
            root = xml_tree.getroot()
            size = root.find('size')
            img_width = int(size.find('width').text)
            img_height = int(size.find('height').text)
            large_size = max(img_width, img_height)
            ratio = large_size / args.standard_size
            small_size, large_size = (args.small_size * ratio)**2, (args.large_size * ratio)**2

            objects = root.findall('object')

            for object in objects:
                class_name = object.find('name').text
                if class_name not in class_label_count:
                    class_label_count[class_name] = [0, 0, 0]
                # 更新类别名称数量
                if class_name in class_count:
                    class_count[class_name] += 1
                else:
                    class_count[class_name] = 1

                # 获取所有标签框
                box = object.findall('bndbox')[0]
                    
                # 计算标签框的面积
                xmin = int(float(box.find('xmin').text))
                ymin = int(float(box.find('ymin').text))
                xmax = int(float(box.find('xmax').text))
                ymax = int(float(box.find('ymax').text))
                width = xmax - xmin
                height = ymax - ymin
                area = width * height

                # 根据面积划分小中大标签
                if area <= small_size:
                    if class_name in class_label_count:
                        class_label_count[class_name][0] += 1
                    else:
                        class_label_count[class_name][0] = 1
                    
                elif small_size < area < large_size:
                    if class_name in class_label_count:
                        class_label_count[class_name][1] += 1
                    else:
                        class_label_count[class_name][1] = 1
                else:
                    if class_name in class_label_count:
                        class_label_count[class_name][2] += 1
                    else:
                        class_label_count[class_name][2] = 1
            
        except:
            print("解析xml文件出错")
            if args.remove:
                os.remove(xml_path)

    return class_count, class_label_count

def main(args):
    # 统计类别名称数量和各类别标签数量
    class_count, class_label_count = count_labels(args)

    # 打印结果
    print("类别名称及其标签数量:")
    print(class_count)
    print("各类别标签大小分布，按小中大呈现:")
    print(class_label_count)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--xml_folder', type=str, default=None, help="xml文件夹路径")
    parser.add_argument('--small_size', type=int, default=32, help="小尺寸")
    parser.add_argument('--large_size', type=int, default=96, help="大尺寸")
    parser.add_argument('--remove', type=bool, default=False, help="移除错误xml")
    parser.add_argument('--standard_size', type=int, default=640, help="标准尺寸")
    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    args.xml_folder = '/home/ubuntu/liuting/data/Detection/Work_clothes/Annotations/xmls'
    main(args)
