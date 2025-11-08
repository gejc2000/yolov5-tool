import os
import shutil
from tqdm import tqdm
import argparse
from glob import glob


def main(args):
    files_list = []
    for i in range(args.level):
        level = '/*' * (i+1)
        files_list.append(glob(f'{args.folder_path}{level}{args.extension}', recursive=True))
    files = [item for sublist in files_list for item in sublist]
    files.sort()


    if len(files) == 0:
        print("没有找到文件，请检查文件夹路径和文件后缀名是否正确")
    else:
        print(f"共找到 {len(files)} 个文件")
    
    
    if os.path.exists(args.obj_path):
        print(f"目标文件夹 {args.obj_path} 已存在")
    else:
        os.makedirs(args.obj_path)
        print(f"目标文件夹 {args.obj_path} 创建成功")
        

    for file in tqdm(files):
        try:
            if args.pattern == 'copy':
                shutil.copy(os.path.join(args.folder_path, file), args.obj_path)
            elif args.pattern == 'move':
                shutil.move(os.path.join(args.folder_path, file), args.obj_path)
            else:
                print("请在复制copy和移动move中选择一个")
        except Exception as e:
            print(f"Error: 存在重复文件名，自动跳过 {os.path.join(args.folder_path, file)}")


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('--folder_path', type=str, default=None, help="文件夹路径")
    parser.add_argument('--obj_path', type=str, default=None, help="目标文件夹路径")
    parser.add_argument('--extension', type=str, default='.xml', help="文件后缀名，例如 '.txt'")
    parser.add_argument('--pattern', type=str, default=None, help="请在复制copy和移动move中选择一个")
    parser.add_argument('--level', type=int, default=None, help="文件夹层级")
    args = parser.parse_args()
    return args


if __name__ == '__main__':
    args = parse_args()
    args.folder_path = '/home/liuting/lqy/data/on/mycoal/Annotations'
    args.obj_path = '/home/liuting/lqy/data/on/mycoal/test'
    args.extension = '.xml'
    args.pattern = 'copy'
    args.level = 5
    main(args)