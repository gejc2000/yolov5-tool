# import cv2

# # 打开摄像头，0表示使用默认的摄像头
# cap = cv2.VideoCapture("rtsp://admin:admin123456@192.168.1.232:554")

# # 设置视频编码格式为MP4的H.264编码
# fourcc = cv2.VideoWriter_fourcc(*'mp4v')

# # 创建一个视频写入对象，用于保存视频
# out = cv2.VideoWriter('output.mp4', fourcc, 25, (640, 480))
# # 检查视频编码器是否成功创建
# if not out.isOpened():
#     print("无法创建视频编码器")
#     exit()

# # 检查摄像头是否成功打开
# if not cap.isOpened():
#     print("无法打开摄像头")
#     exit()

# # 循环读取摄像头中的画面
# while True:
#     # 读取一帧画面
#     ret, frame = cap.read()

#     # 如果读取成功，将画面写入视频文件
#     if ret:
#         out.write(frame)

#         # 显示画面
#         cv2.imshow('frame', frame)

#         # 按'q'键退出循环
#         if cv2.waitKey(1) == ord('q'):
#             break
#     else:
#         print("无法读取摄像头画面")
#         break

# # 释放摄像头资源
# cap.release()

# # 释放视频写入对象资源
# out.release()

# # 关闭所有窗口
# cv2.destroyAllWindows()


import cv2
import time
# 0代表的是电脑上的默认摄像头

# cap = cv2.VideoCapture("/home/chaosin/视频/深度距离估计.mp4")
# cap = cv2.VideoCapture("/media/chaosin/b151222f-8949-447d-ac59-672f3ce3103c/data/Video/yatai/2号浇筑井/00010005289000000.mp4")
cap = cv2.VideoCapture("rtsp://admin:@192.168.1.160:554")
# cap = cv2.VideoCapture("rtsp://admin:hk123456@192.168.18.44:554")
fps = cap.get(5)
# 创建VideoWriter对象，第二个参数是帧率，第三个参数是视频的宽度和高度，第四个参数是输出视频的格式
# out = cv2.VideoWriter(f'output_{int(time.time())}.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 25, (1920, 1080))
out = cv2.VideoWriter(f'/home/ubuntu/liuting/output_data/tmp', cv2.VideoWriter_fourcc(*'mp4v'), 25, (1920, 1080))
image_id = 0
while(cap.isOpened()):
    image_id += 1
    ret, frame = cap.read()  # ret是一个布尔值，表示是否成功读取一帧。frame是读取的帧
    if not int(image_id) % 1 == 0: continue
    if ret == True:
        print("婷婷正在录制中。。。")
        frame = cv2.resize(frame, (1920, 1080))
        out.write(frame)  # 将帧写入输出视频文件
        cv2.imshow('frame', frame)  # 显示帧
        # 如果按下'q'键，就退出循环
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break
cap.release()  # 释放摄像头资源
out.release()  # 释放VideoWriter对象资源
cv2.destroyAllWindows()  # 关闭所有OpenCV窗口






