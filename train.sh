# CUDA_VISIBLE_DEVICES=0 python train.py --img-size 640 --batch 4 --epochs 120 --data chaosin_yaml/chaosin_data_yaml/fireextinguisher.yaml --cfg chaosin_yaml/chaosin_model_yaml/fireextinguisher.yaml --weights /home/chaosin/chaosin/core/yolov5-6.1/weights/yolov5s.pt
# CUDA_VISIBLE_DEVICES=0 python detect.py --weights "/home/chaosin/chaosin/data/Model/待整理/person/PersonOD_Yolov5s_145K_Map48_240425.pt" --data "/home/chaosin/chaosin/data/Model/待整理/person/person.yaml" --source "/home/ubuntu/liuting/data/Detection/Tire/JPEGImages" --project "runs" --conf-thres 0.5
# CUDA_VISIBLE_DEVICES=0 python detect.py --weights "/media/chaosin/b151222f-8949-447d-ac59-672f3ce3103c/model/Detection/plug/pt权重/plug.pt" --data "/home/ubuntu/liuting/code/yolov5-6.1/chaosin_yaml/chaosin_data_yaml/tire.yaml" --source "/media/chaosin/b151222f-8949-447d-ac59-672f3ce3103c/data/视频备份/亚太深井铸造/浇筑过程/完整铸造流程已剪辑版/vdedio" --project "runs" --conf-thres 0.5
# CUDA_VISIBLE_DEVICES=0 python detect.py --weights "/home/ubuntu/liuting/code/yolov5-6.1/runs/train/0911/weights/best.pt" --data "/home/ubuntu/liuting/code/yolov5-6.1/chaosin_yaml/chaosin_data_yaml/tire.yaml" --source "/home/ubuntu/liuting/data/Detection/Reflectiveclothes/JPEGImages" --project "runs" --conf-thres 0.5

# python export.py --weights /home/chaosin/chaosin/workspace_lqy/tank.pt --include onnx
# CUDA_VISIBLE_DEVICES=0 python val.py --weights 'runs/VehicleOD_Yolov5s_28K_230827.pt' --data 'chaosin_yaml/chaosin_data_yaml/tmp.yaml'


CUDA_VISIBLE_DEVICES=0 python train.py --img-size 640 --batch 16 --epochs 120 --data /home/ubuntu/liuting/code/yolov5-6.1/chaosin_yaml/chaosin_data_yaml/helmet_data.yaml --cfg /home/ubuntu/liuting/code/yolov5-6.1/chaosin_yaml/chaosin_model_yaml/helmet_model.yaml --weights /home/ubuntu/liuting/code/yolov5-6.1/weights/yolov5s.pt
CUDA_VISIBLE_DEVICES=0 python train.py --img-size 640 --batch 16 --epochs 120 --data /home/ubuntu/liuting/code/yolov5-6.1/chaosin_yaml/chaosin_data_yaml/person_data.yaml --cfg /home/ubuntu/liuting/code/yolov5-6.1/chaosin_yaml/chaosin_model_yaml/person_model.yaml --weights /home/ubuntu/liuting/code/yolov5-6.1/weights/yolov5s.pt
CUDA_VISIBLE_DEVICES=0 python train.py --img-size 640 --batch 4 --epochs 120 --data /home/ubuntu/liuting/code/yolov5-6.1/chaosin_yaml/chaosin_data_yaml/goggles.yaml --cfg /home/ubuntu/liuting/code/yolov5-6.1/chaosin_yaml/chaosin_model_yaml/goggles.yaml --weights /home/ubuntu/liuting/code/yolov5-6.1/weights/yolov5s.pt


