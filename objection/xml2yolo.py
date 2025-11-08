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
    if os.path.isdir(args.txt_folder):
        print(f"Output directory {args.txt_folder} already exists. Deleting the directory...")
        shutil.rmtree(args.txt_folder)
    os.mkdir(args.txt_folder)
    print(f"Output directory {args.txt_folder} created successfully!")


    files = glob.glob(os.path.join(args.xml_folder, '*.xml')) 
    for file in tqdm(files):
        try:  
            basename = os.path.basename(file)  
            filename = os.path.splitext(basename)[0]  

            if not os.path.exists(os.path.join(args.image_folder, f"{filename}.jpg")):  
                print(f"{filename}.jpg image does not exist!")
                os.remove(file)
                continue

            result = []

            # parse the content of the xml file
            tree = ET.parse(file)
            root = tree.getroot()
            width = int(root.find("size").find("width").text)  # get the width of the image
            height = int(root.find("size").find("height").text)  # get the height of the image

            for obj in root.findall('object'):  # all objects must be found
                label = obj.find("name").text
                # check for new classes and append to list
                if label not in args.classes:  # record all the classes
                    args.classes.append(label)
                index = args.classes.index(label)  # give the class a number

                bbox = obj.find('bndbox')
                xmin = int(float(bbox.find('xmin').text))
                ymin = int(float(bbox.find('ymin').text))
                xmax = int(float(bbox.find('xmax').text))
                ymax = int(float(bbox.find('ymax').text))
                pil_bbox = [xmin, ymin, xmax, ymax]
            

                yolo_bbox = xml_to_yolo_bbox(pil_bbox, width, height)
                # convert data to string
                bbox_string = " ".join([str(x) for x in yolo_bbox])
                result.append(f"{index} {bbox_string}")
            with open(os.path.join(args.txt_folder, f"{filename}.txt"), "w", encoding="utf-8") as f:
                f.write("\n".join(result) + "\n")  # need a new line at the end of the file

        except:
            print(f"文件 {file} 解析失败，已删除")

    # generate the classes file as reference
    with open(args.class_file, 'w', encoding='utf8') as f:
        for k, v in enumerate(args.classes):
            f.write(f"{k}: {v}\n")
    print(f"Total {len(args.classes)} classes found and saved in classes.txt!")


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--xml_folder', type=str, default=None, help="xml文件夹路径")
    parser.add_argument('--image_folder', type=str, default=None, help="图片文件夹路径")
    parser.add_argument('--txt_folder', type=str, default=None, help="txt文件夹路径")
    parser.add_argument('--class_file', type=str, default=None, help="class.txt文件路径")
    parser.add_argument('--classes', type=list, default=None, help="类别列表")
    args = parser.parse_args()
    return args


if __name__ == "__main__":
    args = parse_args()
    args.xml_folder = "/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/Annotations/xmls"
    args.image_folder = "/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/JPEGImages"
    args.txt_folder = "/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/Annotations/txts"
    args.class_file = "/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/Annotations/classes.txt"
    args.classes = ['headshoulder']
    main(args)



