#将标注信息从文本文件（txt）转换为XML格式

from xml.dom.minidom import Document
import os
import cv2
from tqdm import tqdm
import argparse

def makexml(txtPath, xmlPath, picPath, dict):  # 读取txt路径，xml保存路径，数据集图片所在路径
    if not os.path.exists(xmlPath):
        os.makedirs(xmlPath)

    files = os.listdir(txtPath)
    for i, name in tqdm(enumerate(files), total=len(files)):
    
        xmlBuilder = Document()
        annotation = xmlBuilder.createElement("annotation")  # 创建annotation标签
        xmlBuilder.appendChild(annotation)
        txtFile=open(txtPath+name)
        txtList = txtFile.readlines()
        try:
            img = cv2.imread(picPath+name[0:-4]+".jpg")
        except:
            # os.remove(picPath+name[0:-4]+".jpg")
            continue
        Pwidth, Pheight, Pdepth=img.shape
        flag = 0
        for i in txtList:
            flag += 1
            oneline = i.strip().split(" ")
            folder = xmlBuilder.createElement("folder")  # folder标签
            folderContent = xmlBuilder.createTextNode("VOC2007")
            folder.appendChild(folderContent)
            annotation.appendChild(folder)
            if flag == 1:
                filename = xmlBuilder.createElement("filename")  # filename标签
                filenameContent = xmlBuilder.createTextNode(name[0:-4]+".jpg")
                filename.appendChild(filenameContent)
                annotation.appendChild(filename)
                
                size = xmlBuilder.createElement("size")  # size标签
                width = xmlBuilder.createElement("width")  # size子标签width
                widthContent = xmlBuilder.createTextNode(str(Pwidth))
                width.appendChild(widthContent)
                size.appendChild(width)
                height = xmlBuilder.createElement("height")  # size子标签height
                heightContent = xmlBuilder.createTextNode(str(Pheight))
                height.appendChild(heightContent)
                size.appendChild(height)
                depth = xmlBuilder.createElement("depth")  # size子标签depth
                depthContent = xmlBuilder.createTextNode(str(Pdepth))
                depth.appendChild(depthContent)
                size.appendChild(depth)
                annotation.appendChild(size)

            object = xmlBuilder.createElement("object")
            picname = xmlBuilder.createElement("name")
            nameContent = xmlBuilder.createTextNode(dict[oneline[0]])
            picname.appendChild(nameContent)
            object.appendChild(picname)
            pose = xmlBuilder.createElement("pose")
            poseContent = xmlBuilder.createTextNode("Unspecified")
            pose.appendChild(poseContent)
            object.appendChild(pose)
            truncated = xmlBuilder.createElement("truncated")
            truncatedContent = xmlBuilder.createTextNode("0")
            truncated.appendChild(truncatedContent)
            object.appendChild(truncated)
            difficult = xmlBuilder.createElement("difficult")
            difficultContent = xmlBuilder.createTextNode("0")
            difficult.appendChild(difficultContent)
            object.appendChild(difficult)
            bndbox = xmlBuilder.createElement("bndbox")
            xmin = xmlBuilder.createElement("xmin")
            mathData=int(((float(oneline[1]))*Pwidth+1)-(float(oneline[3]))*0.5*Pwidth)
            xminContent = xmlBuilder.createTextNode(str(mathData))
            xmin.appendChild(xminContent)
            bndbox.appendChild(xmin)
            ymin = xmlBuilder.createElement("ymin")
            mathData = int(((float(oneline[2]))*Pheight+1)-(float(oneline[4]))*0.5*Pheight)
            yminContent = xmlBuilder.createTextNode(str(mathData))
            ymin.appendChild(yminContent)
            bndbox.appendChild(ymin)
            xmax = xmlBuilder.createElement("xmax")
            mathData = int(((float(oneline[1]))*Pwidth+1)+(float(oneline[3]))*0.5*Pwidth)
            xmaxContent = xmlBuilder.createTextNode(str(mathData))
            xmax.appendChild(xmaxContent)
            bndbox.appendChild(xmax)
            ymax = xmlBuilder.createElement("ymax")
            mathData = int(((float(oneline[2]))*Pheight+1)+(float(oneline[4]))*0.5*Pheight)
            ymaxContent = xmlBuilder.createTextNode(str(mathData))
            ymax.appendChild(ymaxContent)
            bndbox.appendChild(ymax)
            object.appendChild(bndbox)

            annotation.appendChild(object)

            xml_path = xmlPath+name[0:-4]+".xml"
            
            f = open(xml_path, 'w')
            xmlBuilder.writexml(f, indent='\t', newl='\n', addindent='\t', encoding='utf-8')
            f.close()

# def parse_opt():
#     parser = argparse.ArgumentParser()
#     parser.add_argument('--txtPath', default='')
#     parser.add_argument('--xmlPath', default='')
#     parser.add_argument('--picPath', default='')
#     return parser.parse_args()

# args = parse_opt()
# makexml(txtPath=args.txtPath, xmlPath=args.xmlPath, picPath=args.picPath)
if __name__ == '__main__':
    makexml("/media/chaosin/b151222f-8949-447d-ac59-672f3ce3103c/data/Detection/Vehicle/Annotations/txts/",
            "/media/chaosin/b151222f-8949-447d-ac59-672f3ce3103c/data/Detection/Vehicle/Annotations/xmls/",
            "/media/chaosin/b151222f-8949-447d-ac59-672f3ce3103c/data/Detection/Vehicle/JPEGImages/",{'0': "vehicle",'1':"others"})
