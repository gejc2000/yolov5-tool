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
from utils.augmentations import letterbox
from utils.datasets import IMG_FORMATS, VID_FORMATS, LoadImages, LoadStreams
from utils.general import (LOGGER, check_file, check_img_size, check_imshow, check_requirements, colorstr,
                           increment_path, non_max_suppression, print_args, scale_coords, strip_optimizer, xyxy2xywh)
from utils.plots import Annotator, colors, save_one_box
from utils.torch_utils import select_device, time_sync
import numpy as np


@torch.inference_mode()
@torch.no_grad()
class Detection:
    def __init__(self, weights, data, device="0", batch_size=1, imgsz=(640, 640), classes=None, agnostic_nms=False, conf_thres=0.25, iou_thres=0.45, works=4, max_det=1000, pad=0.5, half=True, dnn=False, rect=True, visualize=False, augment=False):
        self.weights = weights
        self.data = data
        self.imgsz = imgsz
        self.agnostic_nms = agnostic_nms
        self.classes = classes
        self.device = select_device(device)
        self.device = select_device(device=device)
        self.conf_thres = conf_thres
        self.iou_thres = iou_thres
        self.works = works
        self.max_det = max_det
        self.visualize = visualize
        self.pad = pad
        self.half = half
        self.dnn = dnn
        self.augment = augment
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


if __name__ == '__main__':
    from tqdm import tqdm
    weights = '/home/ubuntu/liuting/code/yolov5-6.1/runs/train/exp50/weights/best.pt'
    data = "/home/ubuntu/liuting/code/yolov5-6.1/chaosin_yaml/chaosin_data_yaml/goggles.yaml"
    device = '0'
    carton_detection = Detection(weights, data, device)
    video_file = "/home/ubuntu/liuting/data/video/renbao/renbao1.mp4"
    cap = cv2.VideoCapture(video_file)
    if not cap.isOpened():
        print("Error: Could not open video.")
        sys.exit()

    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    print(f"Video: {video_file}, Frames: {frame_count}, Width: {width}, Height: {height}, FPS: {fps}")

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    output_video = cv2.VideoWriter('output_video.mp4', fourcc, fps, (width, height))

    print("测试开始")
    start = time.time()
    image_id = 0
    for _ in tqdm(range(frame_count)):
        ret, frame = cap.read()
        if not ret:
            break
        image_id += 1
        pred, ratios, dw, dh = carton_detection.detect(frame)
    
        ratio = ratios[0]
        dets = pred[0].to("cpu").numpy()
        for i in range(len(dets)):
            det = dets[i]
            x1y1 = [int((det[0] - dw) / ratio), int((det[1] - dh) / ratio)]
            x2y2 = [int((det[2] - dw) / ratio), int((det[3] - dh) / ratio)]
            frame = cv2.rectangle(frame, x1y1, x2y2, (0, 255, 0), 2)
            frame = cv2.putText(frame, f"inflammable {float(det[4])}", (x1y1[0], x1y1[1] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    
        output_video.write(frame)

    end = time.time() - start_time
    fps = image_id / end
    one_image_time = end / image_id
    print(f"测试结束,该代码的fps为:{fps},单张图耗时为:{one_image_time}")

    cap.release()
    output_video.release()
    cv2.destroyAllWindows()
