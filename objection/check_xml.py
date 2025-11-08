# import os
# import cv2
# import xml.etree.ElementTree as ET
# from tqdm import tqdm
# import argparse
# from lxml import etree



# def save_image(image, save_path):
#     cv2.imwrite(save_path, image)

# def main(args):
#     for root, dirs, files in os.walk(args.xml_folder):
#         files.sort()
#         for xml_name in tqdm(files):
#             image_name = xml_name.replace('.xml', '.jpg')
#             xml_path = os.path.join(args.xml_folder, xml_name)
#             image_path = os.path.join(args.image_folder, image_name)
#             image = cv2.imread(image_path)
#             height = image.shape[0]
#             width = image.shape[1]
#             try:
#                 tree = ET.parse(xml_path)
#                 ET.indent(tree, '  ')
#                 root = tree.getroot()
#                 sizes = root.findall('size')
#                 for size in sizes:
#                     size.find('height').text = str(height)
#                     size.find('width').text = str(width)
#                 ET.ElementTree(root).write(xml_path, encoding='utf-8', xml_declaration=True)
#             except:
#                 print("error:",xml_path)
#                 if args.remove_error:
#                     os.remove(xml_path)


# def parse_args():
#     parser = argparse.ArgumentParser()
#     parser.add_argument('--xml_folder', type=str, default=None, help="xml文件夹路径")
#     parser.add_argument('--image_folder', type=str, default=None, help="图片文件夹路径")
#     parser.add_argument('--remove_error', type=bool, default=None, help="是否删除错误文件")
#     args = parser.parse_args()
#     return args


# if __name__ == '__main__':
#     args = parse_args()
#     args.xml_folder = '/media/chaosin/b151222f-8949-447d-ac59-672f3ce3103c/data/Detection/Headshoulder/Input/quarter_view/Annotations/xmls'
#     args.image_folder = '/media/chaosin/b151222f-8949-447d-ac59-672f3ce3103c/data/Detection/Headshoulder/Input/quarter_view/JPEGImages'
#     main(args)




import os
import cv2
import xml.etree.ElementTree as ET
from tqdm import tqdm
import argparse
from lxml import etree
import shutil



def save_image(image, save_path):
    cv2.imwrite(save_path, image)

def main(args):
    for root, dirs, files in os.walk(args.xml_folder):
        files.sort()
        for xml_name in tqdm(files):
            image_name = xml_name.replace('.xml', '.jpg')
            xml_path = os.path.join(args.xml_folder, xml_name)
            image_path = os.path.join(args.image_folder, image_name)
            image = cv2.imread(image_path)
            image_height = int(image.shape[0])
            image_width = int(image.shape[1])
            try:
                tree = ET.parse(xml_path)
                ET.indent(tree, '  ')
                root = tree.getroot()
                sizes = root.findall('size')
                for size in sizes:
                    label_height = int(size.find('height').text)
                    label_width = int(size.find('width').text)
                    if label_height != image_height or label_width != image_width:
                        print("标签尺寸不符")
                        if label_height == image_width and label_width == image_height:
                            print("标签尺寸为宽高互换")
                            size.find('height').text = str(label_width)
                            size.find('width').text = str(label_height)
                            
                        elif round(float(label_width) / float(label_height) ,2) == round(float(image_width) / float(image_height),2):
                            print("标签尺寸为宽高比例相同")
                            image = cv2.resize(image, (label_width, label_height))
                            cv2.imwrite(image_path, image)
                        else:
                            print("未知错误")
                            print(image_path)
                            os.remove(image_path)
                            break
                        
                ET.ElementTree(root).write(xml_path, encoding='utf-8', xml_declaration=True)
            except:
                print("error:",xml_path)
                if args.remove_error:
                    os.remove(xml_path)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--xml_folder', type=str, default=None, help="xml文件夹路径")
    parser.add_argument('--image_folder', type=str, default=None, help="图片文件夹路径")
    parser.add_argument('--remove_error', type=bool, default=None, help="是否删除错误文件")
    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    args.xml_folder = '/home/ubuntu/liuting/data/badge/Annotations/xmls'
    args.image_folder = '/home/ubuntu/liuting/data/badge/badg_imge'
    main(args)












