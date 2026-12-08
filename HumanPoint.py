import cv2
from ultralytics import YOLO
import time
import os
import warnings
warnings.filterwarnings("ignore")

# model = YOLO('yolov8n-pose.pt', task='pose')
# Fastest model with least accuarcy
model = YOLO('yolov8x-pose.pt', task='pose')
# Slowest model but highest accuracy

# cap = cv2.VideoCapture(1)
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    results = model(frame)

    annotated_frame = results[0].plot()
    cv2.imshow("YOLOv8 Inference", annotated_frame)
    
    t = time.localtime()
    timestamp = str(t.tm_year) + "-" + str(t.tm_mon) + "-" + str(t.tm_mday) + "-" + str(t.tm_hour) + "-" + str(t.tm_min) + "-" + str(t.tm_sec)

    # 每帧只取一次按键，否则一次循环消费两个键，响应会变得时灵时不灵
    key = cv2.waitKey(1) & 0xFF
    if key == 27:          # ESC 退出
        break
    elif key == 13:        # Enter 截图
        filename = "HumanPoint_" + timestamp + ".jpg"
        output_pth = os.path.join("./Cap/", filename)
        cv2.imwrite(output_pth, annotated_frame)

cap.release()
cv2.destroyAllWindows()
