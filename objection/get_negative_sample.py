#这段代码的主要功能是从指定文件夹中查找没有对应XML文件标记的图片，并将这些图片移动到另一个文件夹中，作为负样本。
import xml.etree.ElementTree as ET
import glob
import os
import shutil
from tqdm import tqdm
import argparse


def xml_to_yolo_bbox(bbox, w, h):
    x_center = ((bbox[2] + bbox[0]) / 2) / w
    y_center = ((bbox[3] + bbox[1]) / 2) / h
    width = (bbox[2] - bbox[0]) / w
    height = (bbox[3] - bbox[1]) / h
    return [x_center, y_center, width, height]

def main(args):
    if not os.path.exists(args.negative_sample_folder):
        os.mkdir(args.negative_sample_folder)
        print(f"Output directory {args.xml_folder} created successfully!")


    files = glob.glob(os.path.join(args.image_folder, '*.jpg')) 
    for file in tqdm(files):
        try:  
            basename = os.path.basename(file)  
            filename = os.path.splitext(basename)[0]  

            if not os.path.isfile(os.path.join(args.xml_folder, f"{filename}.xml")):  
                print(f"{filename}.jpg image does not xml!")
                shutil.move(file, args.negative_sample_folder)
        except:
            print(f"文件 {file} 解析失败，已删除")
            os.remove(file)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--xml_folder', type=str, default=None, help="xml文件夹路径")
    parser.add_argument('--image_folder', type=str, default=None, help="图片文件夹路径")
    parser.add_argument('--negative_sample_folder', type=str, default=None, help="负样本文件夹路径")
    args = parser.parse_args()
    return args


if __name__ == "__main__":
    args = parse_args()
    args.xml_folder = "/home/ubuntu/liuting/data/Detection/helmet_all/Annotations/xmls"
    args.image_folder = "/home/ubuntu/liuting/data/Detection/helmet_all/img"
    args.negative_sample_folder = "/home/ubuntu/liuting/data/Detection/helmet_all/negative"
    main(args)



