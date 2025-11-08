

# 烟头检测
CUDA_VISIBLE_DEVICES=0 python train.py --img-size 320 --batch 16 --epochs 300 --project /home/ubuntu/lqy/lqy/code/yolov5-6.1/runs/cigarette640 --data /home/ubuntu/lqy/lqy/code/yolov5-6.1/chaosin_yaml/chaosin_data_yaml/cigarette/cigarette.yaml --cfg /home/ubuntu/lqy/lqy/code/yolov5-6.1/chaosin_yaml/chaosin_model_yaml/cigarette/cigarette.yaml --weights /home/ubuntu/lqy/lqy/code/yolov5-6.1/weights/yolov5s.pt
