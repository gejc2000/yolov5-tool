import xml.etree.ElementTree as ET
import glob
import os
import shutil
from tqdm import tqdm
import argparse




def main(args):
    if os.path.isdir(args.txt_folder):
        print(f"Output directory {args.txt_folder} already exists. Deleting the directory...")
        shutil.rmtree(args.txt_folder)
    os.mkdir(args.txt_folder)
    print(f"Output directory {args.txt_folder} created successfully!")


    files = glob.glob(os.path.join(args.image_folder, '*.jpg')) 
    for file in tqdm(files):
        try:  
            basename = os.path.basename(file)  
            filename = os.path.splitext(basename)[0]  



            with open(os.path.join(args.txt_folder, f"{filename}.txt"), "w", encoding="utf-8") as f:
                f.write("")  # need a new line at the end of the file

        except:
            print(f"文件 {file} 解析失败，已删除")


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--image_folder', type=str, default=None, help="图片文件夹路径")
    parser.add_argument('--txt_folder', type=str, default=None, help="txt文件夹路径")
    args = parser.parse_args()
    return args


if __name__ == "__main__":
    args = parse_args()
    args.image_folder = "/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/negative/images"
    args.txt_folder = "/home/ubuntu/liuting/data/Detection/Headshoulder/Output/quarter_view/negative/labels"
    main(args)



