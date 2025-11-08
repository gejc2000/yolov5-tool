# YOLOv5 🚀 by Ultralytics, GPL-3.0 license
"""
Run inference on images, videos, directories, streams, etc.

Usage - sources:
    $ python path/to/detect.py --weights yolov5s.pt --source 0              # webcam
                                                             img.jpg        # image
                                                             vid.mp4        # video
                                                             path/          # directory
                                                             path/*.jpg     # glob
                                                             'https://youtu.be/Zgi9g1ksQHc'  # YouTube
                                                             'rtsp://example.com/media.mp4'  # RTSP, RTMP, HTTP stream

Usage - formats:
    $ python path/to/detect.py --weights yolov5s.pt                 # PyTorch
                                         yolov5s.torchscript        # TorchScript
                                         yolov5s.onnx               # ONNX Runtime or OpenCV DNN with --dnn
                                         yolov5s.xml                # OpenVINO
                                         yolov5s.engine             # TensorRT
                                         yolov5s.mlmodel            # CoreML (MacOS-only)
                                         yolov5s_saved_model        # TensorFlow SavedModel
                                         yolov5s.pb                 # TensorFlow GraphDef
                                         yolov5s.tflite             # TensorFlow Lite
                                         yolov5s_edgetpu.tflite     # TensorFlow Edge TPU
"""

import argparse
import os
import sys
from pathlib import Path

import cv2
import torch
import torch.backends.cudnn as cudnn
import time

start_time = time.time()
FILE = Path(__file__).resolve()
ROOT = FILE.parents[0]  # YOLOv5 root directory
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))  # add ROOT to PATH
ROOT = Path(os.path.relpath(ROOT, Path.cwd()))  # relative

sys.path.append('/home/ubuntu/liuting/code/yolov5-6.1')
from utils.datasets import create_dataloader
from models.common import DetectMultiBackend
from utils.augmentations import  letterbox
from utils.datasets import IMG_FORMATS, VID_FORMATS, LoadImages, LoadStreams
from utils.general import (LOGGER, check_file, check_img_size, check_imshow, check_requirements, colorstr,
                           increment_path, non_max_suppression, print_args, scale_coords, strip_optimizer, xyxy2xywh)
from utils.plots import Annotator, colors, save_one_box
from utils.torch_utils import select_device, time_sync
import numpy as np


@torch.inference_mode()
@torch.no_grad()
class Detection:
    def __init__(self,weights,data,device="0",batch_size=1,imgsz=(640, 640),classes=None,agnostic_nms=False,conf_thres=0.45,iou_thres=0.45,works=4,max_det=1000,pad=0.5,half=True,dnn=False,rect=True,visualize=False,augment=False):
        self.weights = weights
        self.data = data
        self.imgsz = imgsz
        self.agnostic_nms=agnostic_nms
        self.classes=classes
        self.device = select_device(device)
        self.device = select_device(device=device)
        self.conf_thres = conf_thres
        self.iou_thres = iou_thres
        self.works = works
        self.max_det = max_det
        self.visualize=visualize
        self.pad = pad
        self.half = half
        self.dnn = dnn
        self.augment=augment
        self.rect = rect
        self.model = DetectMultiBackend(weights=self.weights, device=self.device, dnn=self.dnn, data=self.data)
        self.stride, self.names, self.pt, self.jit, self.onnx, self.engine = self.model.stride, self.model.names, self.model.pt, self.model.jit, self.model.onnx, self.model.engine
        self.imgsz = check_img_size(self.imgsz, s=self.stride)
        if self.pt or self.jit:
            self.model.model.half() if self.half else self.model.model.float()
        self.model.warmup(imgsz=(batch_size, 3, self.imgsz[0], self.imgsz[1]), half=half)
        self.model.eval()


    def detect(self, image):
        image, ratio, (dw, dh) = letterbox(image, new_shape=self.imgsz, stride=self.stride, auto=self.pt)
        # Convert
        image = image.transpose((2, 0, 1))[::-1]  # HWC to CHW, BGR to RGB
        image = np.ascontiguousarray(image)
        image = torch.from_numpy(image).to(self.device)
        image = image.half() if self.half else image.float()
        image /= 255
        if len(image.shape) == 3:
            image = image[None]  # expand for batch dim
        pred = self.model(image, augment=self.augment, visualize=self.visualize)

        # NMS
        pred = non_max_suppression(pred, self.conf_thres, self.iou_thres, self.classes, self.agnostic_nms, max_det=self.max_det)
        
        return pred, ratio, (dw, dh)[0], (dw, dh)[1]

def get_mp4_files(path):
    mp4_files = []
    for root, dirs, files in os.walk(path):
        for file in files:
            if file.endswith('.mp4'):
                mp4_files.append(os.path.join(root, file))
    return mp4_files



if __name__ == '__main__':
    from tqdm import tqdm
    from datetime import datetime
    weights = '/home/ubuntu/liuting/code/yolov5-6.1/weights/person.pt'
    data = "/home/ubuntu/liuting/code/yolov5-6.1/data/tmp.yaml"
    device = '0'
    carton_detection = Detection(weights,data,device)
    vedios_path = get_mp4_files("/home/ubuntu/liuting/data/video/badge2")

    for i in range(len(vedios_path)):
        print(f"当前是第{i+1}个视频，共{len(vedios_path)}个视频")
        vedio_path = vedios_path[i]




        cap = cv2.VideoCapture(vedio_path)
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        file_name = os.path.basename(vedio_path)[:-4]
        nowtime = datetime.now().strftime('%Y%m%d%H%M%S')
        save_path = "/home/ubuntu/liuting/data/badge_big_img"
        save_small_path = '/home/ubuntu/liuting/data/badge_small_img'


        for j in tqdm(range(frame_count)):
            try:
                success, image = cap.read()
                if j % 25 == 0: 
                    image = cv2.resize(image, (1920,1080))
                    pred, ratios, dw, dh = carton_detection.detect(image)
                    ratio = ratios[0]
                    dets = pred[0].to("cpu").numpy()
                    # bboxs = []
                    for i in range(len(dets)):
                        image_new = image.copy()
                        det = dets[i]
                        x1y1 = [int((det[0] - dw) / ratio), int((det[1] - dh) / ratio)]
                        x2y2 = [int((det[2] - dw) / ratio), int((det[3] - dh) / ratio)]
                        roi = [x1y1, x2y2]
                        y_min, y_max = roi[0][1], roi[1][1]
                        x_min, x_max = roi[0][0], roi[1][0]
                        # y_min = int(0.9*y_min)
                        # y_max = int(1.1*y_max)
                        # x_min = int(0.9*x_min)
                        # x_max = int(1.1*x_max)
                        image_infer = image_new[y_min:y_max, x_min:x_max]
                        # image_infer = cv2.resize(image_infer, (128, 256))


                        # bboxs.append([x1y1,x2y2])            
                        # image = cv2.rectangle(image, x1y1, x2y2, (0, 255, 0), 2)
                        # cv2.putText(image, f"inflammable {float(det[4])}", (x1y1[0], x1y1[1] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                
                        if not os.path.exists(f'{save_path}/{file_name}'):
                            os.makedirs(f'{save_path}/{file_name}')
                        cv2.imwrite(f'{save_path}/{file_name}/{file_name}_{nowtime}_{j}_{i}.jpg', image)
                        if not os.path.exists(f'{save_small_path}/{file_name}'):
                            os.makedirs(f'{save_small_path}/{file_name}')
                        cv2.imwrite(f'{save_small_path}/{file_name}/{file_name}_{nowtime}_crop_{j}_{i}.jpg', image_infer)


            except:
                pass


    




