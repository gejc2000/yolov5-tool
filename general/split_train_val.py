import os
import cv2
import glob
import random
import shutil
from tqdm import tqdm
import argparse

def main(args):
    
    train_dir = os.path.join(args.save_dir, "train")
    val_dir = os.path.join(args.save_dir, "val")
    if not os.path.exists(train_dir):
        os.makedirs(train_dir)
    if not os.path.exists(val_dir):
        os.makedirs(val_dir)
    if args.extension == "xml":
        os.makedirs(os.path.join(train_dir, "image"))
        os.makedirs(os.path.join(train_dir, "label"))
        os.makedirs(os.path.join(val_dir, "image"))
        os.makedirs(os.path.join(val_dir, "label"))
    elif args.extension == "txt":
        pass
    elif args.extension == "jpg":
        pass
    else:
        raise ValueError("Invalid label type. Must be 'xml' or 'txt'.")

    image_paths = glob.glob(args.image_dir + "/*.jpg")
    image_paths.extend(glob.glob(args.image_dir + "/*.png"))
    random.shuffle(image_paths)

    # 计算训练集和验证集的数量
    num_train = int(len(image_paths) * args.ratio)

    # 将数据复制到训练集和验证集目录
    for i, image_path in tqdm(enumerate(image_paths), total=len(image_paths)):
        if args.extension == "xml":
            label_name = os.path.splitext(os.path.basename(image_path))[0] + ".xml"
        elif args.extension == "txt":
            label_name = os.path.splitext(os.path.basename(image_path))[0] + ".txt"
        elif args.extension == "jpg":
            pass
        else:
            raise ValueError("Invalid label type. Must be 'xml' or 'txt'.")
        
        if i < num_train:
            if args.extension == "xml":
                shutil.copy(image_path, os.path.join(train_dir + "/image"))
                shutil.copy(os.path.join(args.label_file, label_name),  os.path.join(train_dir + "/label"))
            elif args.extension == "txt":
                shutil.copy(image_path, train_dir)
                shutil.copy(os.path.join(args.label_file, label_name),  train_dir)
            else:
                shutil.copy(image_path, train_dir)
        else:
            if args.extension == "xml":
                shutil.copy(image_path, os.path.join(train_dir + "/image"))
                shutil.copy(os.path.join(args.label_file, label_name),  os.path.join(train_dir + "/label"))
            elif args.extension == "txt":
                shutil.copy(image_path, val_dir)
                shutil.copy(os.path.join(args.label_file, label_name),  val_dir)
            else:
                shutil.copy(image_path, val_dir)


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--image_dir', type=str, default=None, help="图片文件夹路径")
    parser.add_argument('--label_file', type=str, default=None, help="标签文件夹路径")
    parser.add_argument('--extension', type=str, default='txt', help="文件后缀名，例如 'txt','jpg'")
    parser.add_argument('--save_dir', type=str, default=None, help="保存路径")
    parser.add_argument('--ratio', type=int, default=None, help="请输入比例，例如0.8")
    args = parser.parse_args()
    return args


if __name__ == "__main__":
    args = parse_args()
    args.image_dir = "/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/negative/images"
    args.label_file = "/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/negative/labels"
    args.extension = 'txt'
    args.ratio = 0.8
    args.save_dir = "/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/yolo_train"

    main(args)
    

